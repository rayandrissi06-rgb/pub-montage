#!/usr/bin/env python3
"""FINS DE MOTS AVALÉES DANS LA PRISE — TOUS LES PROJETS (16/11/2026, PRO&TOIT p04 : « Une tuile qui a glissé » livré avec le « é »
   AVALÉ — l'utilisateur : « à 5 s on n'entend pas la fin du mot glissé, comprends pourquoi et ne refais plus jamais ce type de faute »).
   Ce n'était PAS une coupe : la prise elle-même avalait la dernière syllabe. Les contrôles l'avaient vu (relecture « en suspens »,
   texte_attendu « agglise », masquage « agglise » sur les 4 mixages) mais l'alerte a été écartée en retranscrivant le RUSH seul :
   Whisper COMPLÈTE le mot (« …qui a glissé. ») -> une transcription ne prouve jamais qu'une fin de mot est dite.
   Ce contrôle mesure, sur la VOIX MONTÉE (assets/voice.wav), chaque DERNIER MOT DE PHRASE (et chaque mot donné en option) par CHOIX
   FORCÉ : phrase entière avec le mot complet contre la même phrase avec le mot TRONQUÉ (dernière voyelle retirée : glissé -> gliss),
   a priori du modèle retiré (même paire mesurée sur un bruit rose sans voix). Δ − a priori < SEUIL = la fin du mot n'est pas dite :
   changer de prise / raccorder une autre prise / faire réenregistrer — jamais écarter.
   usage (racine) : work/.venv/bin/python kit/fins_avalees.py <dossier vidéo> [...] [--seuil -2] [--mots i,j,...]
   -> code 1 s'il y a une fin avalée probable.
   ⚠ C'EST UN CRIBLE : le score dépend du contexte (± 4 ; même prise « gratuitement » +0,1 dans une pub, -4,4 dans une autre) et de
   certains mots (« gratuitement » -1,7 à -2,0 dans TOUTES les prises ; « chercher » -4,3 / -4,6 dans les deux prises). Chaque AVALÉ?
   se confirme par un TÉMOIN : le même texte mesuré dans les AUTRES PRISES du rush (morceaux de la même phrase) ou d'autres occurrences
   du mot. Défaut réel = la prise montée nettement sous ses sœurs (16/11 « glissé » : 174 -4,2 contre 176 +4,8) ; même score partout =
   manière de dire / biais du test (rien à changer, profil de la syllabe à regarder)."""
import json, os, re, subprocess, sys, tempfile
os.environ["HF_HUB_OFFLINE"] = "1"
import numpy as np
import mlx.core as mx
from mlx_whisper.load_models import load_model
from mlx_whisper.audio import log_mel_spectrogram, pad_or_trim, N_FRAMES
from mlx_whisper.tokenizer import get_tokenizer

args = sys.argv[1:]
SEUIL = float(args[args.index("--seuil") + 1]) if "--seuil" in args else -2.0
EXTRA = [int(x) for x in args[args.index("--mots") + 1].split(",")] if "--mots" in args else []
dossiers = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--seuil", "--mots"))]

m = load_model("mlx-community/whisper-large-v3-mlx")
tk = get_tokenizer(m.is_multilingual, num_languages=m.num_languages, language="fr", task="transcribe")
SOT = list(tk.sot_sequence_including_notimestamps)


def feat_of(y):
    y = mx.array(np.asarray(y, np.float32))
    return m.embed_audio(pad_or_trim(log_mel_spectrogram(y, n_mels=m.dims.n_mels), N_FRAMES, axis=-2)[None].astype(mx.float16))


def score(f, txt):
    seq = SOT + tk.encode(" " + txt.strip()) + [tk.eot]
    lg = m.logits(mx.array([seq[:-1]]), f)[0].astype(mx.float32); lp = lg - mx.logsumexp(lg, axis=-1, keepdims=True)
    return float(sum(lp[i, seq[i + 1]].item() for i in range(len(SOT) - 1, len(seq) - 1)))


def lire(src, a=None, b=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{a:.3f}", "-to", f"{b:.3f}"] if a is not None else []) + ["-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


rng = np.random.default_rng(0)
f_bruit = feat_of(np.convolve(rng.standard_normal(16000 * 3), np.ones(8) / 8, mode="same") * 0.003)   # bruit doux sans voix

VOY = re.compile(r"[aeiouyéèêëàâîïôûùœ]+$", re.I)
CONS = re.compile(r"[^aeiouyéèêëàâîïôûùœ]+$", re.I)
def tronque(w):
    """le mot SANS sa dernière syllabe écrite (glissé -> gliss, rénovation -> rénovat, toiture -> toit, dessous -> dess) :
       on mesure si la dernière syllabe est DITE ; None si le mot est trop court pour ça"""
    p = re.match(r"^(.*?)([,.;:!?»…]*)$", w); mot, ponct = p.group(1), p.group(2)
    if len(mot) < 4 or not mot.isalpha() and not re.fullmatch(r"[\w'’-]+", mot): return None
    t = mot
    if re.search(r"[^é]e[s]?$", t, re.I): t = re.sub(r"e[s]?$", "", t, flags=re.I)          # e muet
    t = CONS.sub("", t); t = VOY.sub("", t)
    if len(t) < 3 or t == mot: return None
    return t + ponct

pb = 0
for V in [d.rstrip("/") for d in dossiers]:
    W = json.load(open(f"{V}/words.json")); voix = f"{V}/assets/voice.wav"
    phrases = []; deb = 0
    for i, w in enumerate(W):
        if w.get("end") or re.search(r"[.?!:]»?$", w["w"]) or i == len(W) - 1:
            phrases.append((deb, i)); deb = i + 1
    # fins de phrase ET fins de proposition (mot suivi d'une virgule / d'un point-virgule)
    cibles = {j for _, j in phrases} | {i for i, w in enumerate(W) if re.search(r"[,;]»?$", w["w"])} | set(EXTRA)
    print(f"== {V} : {len(cibles)} fins de phrase / mots contrôlés", flush=True)
    for i0, i1 in phrases:
        for j in sorted(k for k in cibles if i0 <= k <= i1):
            tr = tronque(W[j]["w"])
            if tr is None: continue
            k0 = max(i0, j - 6)                                    # la fin de phrase avec ~6 mots de contexte
            a, b = max(0.0, W[k0]["s"] - 0.08), W[min(i1, len(W) - 1)]["e"] + 0.25
            txt = " ".join(W[k]["w"] for k in range(k0, i1 + 1))
            txt_tr = " ".join((tr if k == j else W[k]["w"]) for k in range(k0, i1 + 1))
            f = feat_of(lire(voix, a, b))
            d = score(f, txt) - score(f, txt_tr); p = score(f_bruit, txt) - score(f_bruit, txt_tr)
            ok = d - p >= SEUIL
            if not ok: pb += 1
            print(f"  {'OK    ' if ok else 'AVALÉ?'} {W[j]['s']:6.2f} s  « {W[j]['w']} » contre « {tr} » : Δ {d:+6.2f}  a priori {p:+6.2f}  "
                  f"-> {d - p:+6.2f}   [{txt}]", flush=True)
print(f"-> {pb} fin(s) de mot probablement avalée(s) dans la prise" + (" : changer de prise / raccorder / réenregistrer — jamais écarter" if pb else ""))
sys.exit(1 if pb else 0)
