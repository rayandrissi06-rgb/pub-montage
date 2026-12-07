#!/usr/bin/env python3
"""Monte la voix off d'une pub Diagonales à partir de l'enregistrement brut et de sa liste de morceaux (outils/morceaux_brut.py).

   <pub>/voix.json :
     {"src": "client Rayan/diag renov /voix off /Pub4you 7.m4a", "morceaux": "client Rayan/diag renov /travail/voix/m7.json", "tempo": 1.07,
      "keep": [[0, "Si vous avez un projet …", {}], [2, "le pilotage.", {"gap": 0.42}], [25, "…", {"b": 73.95, "gain": 3}], …]}
     - un morceau gardé = la DERNIÈRE bonne prise (les faux départs ne sont pas listés) ; le texte est celui qui sera affiché
       (orthographe du script, mots réellement dits) ;
     - options : "a"/"b" = bornes brutes forcées (couper dans un morceau, au creux trouvé par outils/creux.py), "gap" = silence
       AVANT ce morceau (secondes du montage final), "gain" = dB en plus du réglage automatique.
   Espacements par défaut (montage final) : après « . ? ! » 0,28 s ; après « : » 0,22 s ; après « , » 0,14 s ; sinon 0,10 s ;
   jamais plus que le silence d'origine accéléré. Chaque morceau : bornes élargies tant que le niveau dépasse le fond (attaques et
   fins douces gardées), passe-haut, débruitage léger, accélération (atempo, timbre inchangé), niveau égalisé (±5 dB),
   fondus de 8 ms. Entre les morceaux : silence numérique (aucune respiration).
   Sorties : <pub>/assets/voice.wav (48 kHz mono, -16 LUFS), <pub>/build/voix_segments.json (temps de chaque morceau dans le
   montage) ; puis RELECTURE : chaque morceau monté est retranscrit seul et comparé à son texte -> <pub>/build/relecture_voix.txt
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /kit_diag/voix.py" <pub> [--no-check]"""
import difflib, json, os, re, subprocess, sys
import numpy as np

SR = 48000
pub = sys.argv[1].rstrip("/"); CHECK = "--no-check" not in sys.argv
cfg = json.load(open(f"{pub}/voix.json"))
M = json.load(open(cfg["morceaux"])); TEMPO = cfg.get("tempo", 1.07)
os.makedirs(f"{pub}/assets", exist_ok=True); os.makedirs(f"{pub}/build", exist_ok=True)

raw = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", cfg["src"], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                   capture_output=True).stdout, np.float32).astype(np.float64)
# 17/11 (TGC JF Toiture, réverb de la pièce) : option « son » = même rush traité (work/outils/dereverb/sans_reverb.py : même durée,
# décalage 0 vérifié) ; il ne sert QU'AU son monté — bornes, niveaux et contrôles restent mesurés sur « src ». Sans la clé : inchangé.
snd = raw
if cfg.get("son"):
    snd = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", cfg["son"], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                       capture_output=True).stdout, np.float32).astype(np.float64)
    if abs(len(snd) - len(raw)) > SR // 100: sys.exit(f"« son » ({len(snd) / SR:.2f} s) n'a pas la durée de « src » ({len(raw) / SR:.2f} s)")
hop = int(0.01 * SR)
lev = 20 * np.log10(np.sqrt(np.convolve(raw ** 2, np.ones(hop) / hop, mode="same")[::hop]) + 1e-9)    # niveau toutes les 10 ms
floor = np.percentile(lev, 10)


def L(t): return lev[min(max(int(t * 100), 0), len(lev) - 1)]


def bounds(k, opt):
    a, b = M[k]["a"], M[k]["b"]
    lo = M[k - 1]["b"] + 0.03 if k > 0 else 0.0                   # jamais dans le morceau voisin (même un faux départ écarté)
    hi = M[k + 1]["a"] - 0.03 if k + 1 < len(M) else len(raw) / SR
    if "a" in opt: a = opt["a"]
    else:
        a0 = a
        while a > max(lo, a0 - 0.15) and L(a - 0.01) > floor + 8: a -= 0.01
        a = max(lo, a - 0.03)
    if "b" in opt: b = opt["b"]
    else:
        b0 = b
        while b < min(hi, b0 + 0.25) and L(b + 0.01) > floor + 6: b += 0.01
        b = min(hi, b + 0.05)
    return a, b


def process(a, b):
    """extrait brut -> traité (passe-haut, débruitage, accélération) -> tableau float.
       07/11 (kit/garde_coupes.py, TOUS LES PROJETS) : le morceau est découpé dans `raw`, le décodage ENTIER sur lequel les bornes sont
       mesurées (ici, outils/bornes_fines.py, fins_morceaux.py). Avant, « -ss a -i <voix>.m4a » tombait ~40 ms PLUS TARD sur un .m4a
       de téléphone (start_time 0,044 s) : chaque début était 40 ms plus serré contre l'attaque que mesuré (un début calé 30 ms avant
       l'attaque l'entamait) et chaque fin 40 ms plus loin."""
    seg = snd[max(0, int(round(a * SR))):int(round(b * SR))].astype(np.float32)
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        f"highpass=f=70,afftdn=nr=8:nf=-52,atempo={TEMPO}", "-ar", str(SR), "-f", "f32le", "-"],
                       input=seg.tobytes(), capture_output=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)


def speech_rms(x):
    w = int(0.03 * SR); m = len(x) // w
    if m < 3: return np.sqrt((x ** 2).mean() + 1e-12)
    e = np.sqrt((x[:m * w].reshape(m, w) ** 2).mean(1)); e = np.sort(e)[m // 2:]   # moitié la plus forte = la parole
    return np.sqrt((e ** 2).mean() + 1e-12)


pieces = []
for item in cfg["keep"]:
    k, text = item[0], item[1]; opt = item[2] if len(item) > 2 else {}
    a, b = bounds(k, opt)
    x = process(a, b)
    pieces.append(dict(k=k, text=text, opt=opt, a=a, b=b, x=x, rms=speech_rms(x)))
ref = np.median([p["rms"] for p in pieces])
out = []; t = 0.0; segs = []
for n, p in enumerate(pieces):
    g = float(np.clip(20 * np.log10(ref / p["rms"]), -5, 5)) + p["opt"].get("gain", 0.0)
    x = p["x"] * 10 ** (g / 20)
    f = int(0.008 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    if n == 0: gap = p["opt"].get("gap", 0.25)
    else:
        prev = pieces[n - 1]["text"].rstrip()
        d = 0.28 if prev[-1:] in ".?!" else 0.22 if prev.endswith(":") else 0.14 if prev.endswith(",") else 0.10
        natural = (p["a"] - pieces[n - 1]["b"]) / TEMPO
        gap = min(d, max(natural, 0.06))
        if prev[-1:] in ".?!": gap = max(gap, 0.18)              # deux phrases ne se collent jamais
        elif prev.endswith(":"): gap = max(gap, 0.12)
        gap = p["opt"].get("gap", gap)
    out.append(np.zeros(int(round(gap * SR)))); t += gap
    segs.append(dict(k=p["k"], text=p["text"], t0=round(t, 3), t1=round(t + len(x) / SR, 3), raw=[round(p["a"], 3), round(p["b"], 3)],
                     gain=round(g, 1), gap=round(gap, 3)))
    out.append(x); t += len(x) / SR
out.append(np.zeros(int(0.35 * SR)))
y = np.concatenate(out)
tmp = f"{pub}/build/voice_pre.f32"; y.astype(np.float32).tofile(tmp)
pre = ["-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp]
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *pre, "-af", "deesser=i=0.2:m=0.5:f=0.5,ebur128", "-f", "null", "-"], capture_output=True, text=True)
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])
subprocess.run(["ffmpeg", "-v", "error", "-y", *pre, "-af", f"deesser=i=0.2:m=0.5:f=0.5,volume={-16 - I:.2f}dB,alimiter=limit=0.89:level=disabled",
                "-c:a", "pcm_s16le", "-ar", str(SR), f"{pub}/assets/voice.wav"], check=True)
os.remove(tmp)
json.dump(dict(dur=round(len(y) / SR, 3), decoupe="exacte", segments=segs), open(f"{pub}/build/voix_segments.json", "w"), ensure_ascii=False, indent=1)
print(f"voix : {pub}/assets/voice.wav  {len(y) / SR:.2f} s, {len(segs)} morceaux (brut : {len(raw) / SR:.1f} s)")

if CHECK:
    import mlx_whisper
    norm = lambda s: re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9' ]", " ", s.lower().replace("’", "'").replace("ᵉ", "e")).split()
    lines = []; bad = 0
    for s in segs:
        clip = f"/tmp/rv_{os.getpid()}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, s['t0'] - 0.02):.3f}", "-to", f"{s['t1'] + 0.02:.3f}", "-i",
                        f"{pub}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
        heard = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                       initial_prompt="Mot à mot, avec les répétitions et les hésitations.")["text"].strip()
        a, h = norm(s["text"]), norm(heard)
        sim = difflib.SequenceMatcher(None, " ".join(a), " ".join(h)).ratio()
        flag = []
        if sim < 0.80: flag.append(f"texte différent ({sim:.2f})")
        if a and h and difflib.SequenceMatcher(None, a[0], h[0]).ratio() < 0.6: flag.append(f"début ? « {a[0]} » / entendu « {h[0]} »")
        if a and h and difflib.SequenceMatcher(None, a[-1], h[-1]).ratio() < 0.6: flag.append(f"fin ? « {a[-1]} » / entendu « {h[-1]} »")
        if heard.endswith("...") or heard.endswith("…"): flag.append("en suspens")
        bad += bool(flag)
        lines.append(f"{s['t0']:6.2f}-{s['t1']:6.2f} [m{s['k']}] {s['text']}\n               entendu : {heard}" + "".join(f"\n               >>> {f}" for f in flag))
        print(lines[-1], flush=True)
    open(f"{pub}/build/relecture_voix.txt", "w").write("\n".join(lines) + f"\n\n{bad} morceau(x) signalé(s) — chacun vérifié à part (outils/ecouter.py) avant le rendu.\n")
    print(f"-> {pub}/build/relecture_voix.txt ({bad} signalés)")
