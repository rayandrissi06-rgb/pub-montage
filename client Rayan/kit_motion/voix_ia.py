#!/usr/bin/env python3
"""Voix off GÉNÉRÉE (Epidemic Voices, français) -> voix montée d'une pub + mots du script calés sur la voix + relecture.
   Méthode (reprise de Rawi voix_respirations / mots_script et de Diagonales voix.py, adaptée au français) :
   - la voix est coupée en MORCEAUX aux vrais silences (≥ 0,10 s sous voix − 40 dB : les traînes des mots restent dans le morceau) ;
     micro-clics isolés dans un blanc effacés (Whisper y entend « Merci ») ;
   - chaque morceau est transcrit SEUL (Whisper large-v3, français, sans consigne) avec ses mots horodatés ;
   - le texte AFFICHÉ (<pub>.affiche.txt : orthographe du script, chiffres, « T&T ») est aligné sur ces mots -> words.json ;
     tout écart (mot non entendu, mot en plus = reprise / doublon) est écrit dans la relecture ;
   - respirations réglées comme Diagonales (« pas de blanc entre les phrases ») : on ne fait que RACCOURCIR les silences d'origine —
     virgule 0,14 s, deux-points 0,22 s, fin de phrase 0,28 s, fin de partie (saut de ligne du texte) 0,42 s, avant « Chez … » (le
     logo) 0,50 s ; souffle sans ponctuation 0,10 s ; un silence raccourci garde son début et sa fin (fondus de 8 ms) ;
   - accélération facultative (--tempo 1.04 : atempo, timbre inchangé), passe-haut, dé-esseur léger, -16 LUFS, crête ≤ -1,5 dBFS.
   Sorties : <pub>/assets/voice.wav (48 kHz mono 16 bits), <pub>/words.json, <pub>/build/voix_segments.json (dur + morceaux, lu par
   compose.py et kit/reprises_fines.py --pub), <pub>/build/relecture_voix.txt, <pub>/build/mots.txt (« indice:mot@temps »).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/voix_ia.py" <pub> <voix.mp3> <affiche.txt> [--tempo 1.0]"""
import difflib, json, os, re, subprocess, sys, tempfile, unicodedata
import numpy as np
import mlx_whisper

pub, src, affiche = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]
TEMPO = float(sys.argv[sys.argv.index("--tempo") + 1]) if "--tempo" in sys.argv else 1.0
SR = 48000; HOP = int(0.01 * SR); LEAD, TAIL = 0.12, 0.8
os.makedirs(f"{pub}/assets", exist_ok=True); os.makedirs(f"{pub}/build", exist_ok=True)

# ---------- texte affiché : jetons (la ponctuation isolée « ? », « : », « ; » colle au mot d'avant, espace fine) ----------
# découpe aux SEULES espaces ordinaires : « 600 000 € » (espaces fines insécables) reste UN mot affiché (webserve v07 : « 100 » puis
# « 000 » en deux sous-titres -> « plus de 000 euros »)
paras = [[t for t in p.split(" ") if t] for p in open(affiche).read().strip().split("\n") if p.strip()]
script, fin_partie = [], set()
for p in paras:
    for t in p:
        if script and not re.search(r"[\w€%]", t): script[-1] += "\u202f" + t
        else: script.append(t)
    fin_partie.add(len(script) - 1)

NUM = {"un": "1", "deux": "2", "trois": "3", "quatre": "4", "sept": "7", "dix": "10", "quinze": "15", "quarante": "40",
       "dix-huit": "18", "quarante-huit": "48", "deux mille vingt-cinq": "2025", "six cent mille": "600000"}
ALIAS = {"aiguilles": "eguilles", "eguille": "eguilles", "aiguille": "eguilles", "r.g.e.": "rge", "erge": "rge", "tnt": "t et t", "tt": "t et t"}


def norm(t):
    """un jeton (affiché ou entendu) -> sous-jetons comparables : minuscules, sans accents, chiffres groupés, nombres en chiffres"""
    t = t.lower().replace("’", "'").replace("&", " et ").replace("€", " euros ").replace("\u202f", " ").replace("\u00a0", " ")
    t = ALIAS.get(t.strip(" .,;:?!«»…"), t)
    t = re.sub(r"(\d)[\s.](?=\d{3})", r"\1", t)
    t = unicodedata.normalize("NFD", t); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    for k in sorted(NUM, key=len, reverse=True): t = re.sub(rf"\b{k}\b", NUM[k], t) if k not in ("un",) else t
    return [w for w in re.split(r"[^a-z0-9]+", t.replace("'", " ")) if w]


# ---------- voix d'origine, niveaux, morceaux ----------
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32).copy()
db = np.array([20 * np.log10(np.sqrt((y[i:i + 2 * HOP] ** 2).mean()) + 1e-9) for i in range(0, len(y), HOP)])
haut = np.percentile(db, 95); sil = db < haut - 40
runs, s = [], None
for k, v in enumerate(list(sil) + [False]):
    if v and s is None: s = k
    if not v and s is not None:
        if k - s >= 10: runs.append((s * HOP, k * HOP))
        s = None
voix = np.where(~sil)[0]; deb, fin = voix[0] * HOP, min(len(y), (voix[-1] + 3) * HOP)
runs = [(a, b) for a, b in runs if a > deb and b < fin]
bornes = [deb] + [x for r in runs for x in r] + [fin]
morceaux = list(zip(bornes[::2], bornes[1::2]))
clics = [(a, b) for a, b in morceaux if b - a < 0.1 * SR and db[a // HOP:b // HOP + 1].max() < haut - 25]
for a, b in clics: y[a:b] = 0
morceaux = [m for m in morceaux if m not in clics]
# respirations (inspirations de la voix générée, 35 à 45 dB sous la voix, 0,2-0,4 s ; Whisper les écrit « Merci. ») : effacées comme
# sur Diagonales (« aucune respiration entre les morceaux ») — vérifié à l'écoute isolée sur la pub 01 Maisons de Demain (15,2 / 67,4 / 76,5 s)
moy = lambda a, b: 10 * np.log10(np.mean(10 ** (db[a // HOP:max(a // HOP + 1, b // HOP)] / 10)))
souffles = [(a, b) for a, b in morceaux if b - a < 0.8 * SR and moy(a, b) < haut - 24]
for a, b in souffles: y[a:b] = 0
morceaux = [m for m in morceaux if m not in souffles]

# ---------- chaque morceau transcrit seul ----------
tmp = tempfile.mkdtemp(); PAD = 0.3
heard, textes = [], []                       # heard : (mot, s, e) en secondes DANS la voix d'origine
for m, (a, b) in enumerate(morceaux):
    a0 = max(0, a - 3 * HOP)
    clip = f"{tmp}/m.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000",
                    "-af", f"adelay={int(PAD * 1000)}|{int(PAD * 1000)},apad=pad_dur=0.5", clip], input=y[a0:b + 3 * HOP].tobytes(), check=True)
    r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                               condition_on_previous_text=False, word_timestamps=True)
    textes.append(r["text"].strip())
    for sg in r["segments"]:
        for w in sg.get("words", []):
            s0 = a0 / SR + max(0.0, w["start"] - PAD); e0 = a0 / SR + max(0.0, w["end"] - PAD)
            heard.append((w["word"].strip(), round(min(max(s0, a / SR), b / SR), 3), round(min(max(e0, a / SR), b / SR), 3), m))

# ---------- alignement texte affiché <-> mots entendus (sous-jetons) ----------
A = [(n, i) for i, t in enumerate(script) for n in norm(t)]
B = [(n, j) for j, (w, *_r) in enumerate(heard) for n in norm(w)]
temps = [None] * len(script); ecarts = []
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [x for x, _ in A], [x for x, _ in B], autojunk=False).get_opcodes():
    if op == "equal" or (op == "replace" and b1 > b0):
        js = sorted({B[k][1] for k in range(b0, b1)}); iz = sorted({A[k][1] for k in range(a0, a1)})
        if op == "equal":
            for k in range(a1 - a0):
                i, j = A[a0 + k][1], B[b0 + k][1]; s0, e0 = heard[j][1], heard[j][2]
                temps[i] = (s0, e0) if temps[i] is None else (min(temps[i][0], s0), max(temps[i][1], e0))
        else:                                # plage entendue répartie sur les jetons affichés, au prorata des lettres
            s0, e0 = heard[js[0]][1], heard[js[-1]][2]; L = [len(script[i]) + 1 for i in iz]; acc = 0
            for k, i in enumerate(iz):
                temps[i] = (round(s0 + (e0 - s0) * acc / sum(L), 3), round(s0 + (e0 - s0) * (acc + L[k]) / sum(L), 3)); acc += L[k]
            ecarts.append(f"~ script « {' '.join(script[i] for i in iz)} »  entendu « {' '.join(heard[j][0] for j in js)} »")
    elif op == "delete":
        iz = sorted({A[k][1] for k in range(a0, a1)})
        ecarts.append(f"⚠ NON ENTENDU « {' '.join(script[i] for i in iz)} » (à vérifier à l'écoute isolée)")
    elif op == "insert":
        js = sorted({B[k][1] for k in range(b0, b1)})
        ecarts.append(f"⚠ EN PLUS « {' '.join(heard[j][0] for j in js)} » à {heard[js[0]][1]:.2f} s (reprise ? doublon ?)")
for i in range(len(temps)):
    if temps[i] is None:
        p = next((temps[k][1] for k in range(i - 1, -1, -1) if temps[k]), deb / SR)
        n = next((temps[k][0] for k in range(i + 1, len(temps)) if temps[k]), p + 0.3)
        temps[i] = (p, max(n, p + 0.05))

# ---------- respirations ----------
def morceau_de(t):
    for m, (a, b) in enumerate(morceaux):
        if a / SR - 0.02 <= t <= b / SR + 0.02: return m
    return min(range(len(morceaux)), key=lambda m: abs(morceaux[m][1] / SR - t))
dernier = {}                                 # dernier jeton affiché de chaque morceau
for i, (s0, e0) in enumerate(temps): dernier[morceau_de((s0 + e0) / 2)] = i


def cible(m):
    i = dernier.get(m)
    if i is None: return 0.10, "?"
    w = script[i]; suiv = script[i + 1] if i + 1 < len(script) else ""
    lab = f"{w} | {suiv}"
    if i in fin_partie:
        return (0.50 if suiv.lower() == "chez" else 0.42), lab
    if re.search(r"(\.\.\.|…)$", w): return 0.42, lab
    if re.search(r"[.!?]$", w): return 0.28, lab
    if w.endswith(":"): return 0.22, lab
    if re.search(r"[,;]$", w) or w.endswith("»,"): return 0.14, lab
    return 0.10, lab


def fondu(x, n=int(0.008 * SR)):
    x = x.copy(); n = min(n, len(x) // 2)
    if n: x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


out = [np.zeros(int(LEAD * SR), np.float32)]; pos = LEAD; segs = []; rapport = []; decal = []   # decal : (début origine, début sortie)
for m, (a, b) in enumerate(morceaux):
    decal.append((a / SR, pos)); out.append(y[a:b]); t0 = pos; pos += (b - a) / SR
    if m + 1 == len(morceaux): segs.append((m, t0, pos, 0.0)); break
    g = y[b:morceaux[m + 1][0]]; c, lab = cible(m); n = int(min(c, len(g) / SR) * SR)
    h = n // 2; out += [fondu(g[:h]), fondu(g[len(g) - (n - h):])] if n > 16 else [np.zeros(n, np.float32)]
    segs.append((m, t0, pos, n / SR)); pos += n / SR
    rapport.append(f"{lab:40s} {len(g) / SR:5.2f} s -> {n / SR:4.2f} s")
out.append(np.zeros(int(TAIL * SR), np.float32))
z = np.concatenate(out)


def vers_sortie(t):
    m = morceau_de(t); a, p = decal[m]
    return max(p, min(p + (morceaux[m][1] - morceaux[m][0]) / SR, p + (t - a)))


# ---------- niveau, tempo ----------
t1, t2 = f"{tmp}/z.wav", f"{pub}/assets/voice.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_f32le", t1], input=z.tobytes(), check=True)
def mesure(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
base = "highpass=f=50,deesser=i=0.2:m=0.5:f=0.5" + (f",atempo={TEMPO}" if TEMPO != 1.0 else "")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t1, "-af", base, "-c:a", "pcm_f32le", f"{tmp}/y.wav"], check=True)
lufs, peak = mesure(f"{tmp}/y.wav"); gain = -16 - lufs
filt = f"volume={gain:.2f}dB" + (",alimiter=limit=0.84:level=false" if peak + gain > -1.5 else "")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/y.wav", "-af", filt, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", t2], check=True)
lufs2, peak2 = mesure(t2)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", t2], capture_output=True, text=True).stdout)

# ---------- sorties ----------
words = []
for w, (s0, e0) in zip(script, temps):
    words.append(dict(w=w, s=round(vers_sortie(s0) / TEMPO, 3), e=round(vers_sortie(e0) / TEMPO, 3)))
for p, q in zip(words, words[1:]):
    if p["e"] > q["s"]: p["e"] = q["s"]
json.dump(words, open(f"{pub}/words.json", "w"), ensure_ascii=False, indent=1)
txt_m = {m: " ".join(script[i] for i in range(len(script)) if morceau_de(sum(temps[i]) / 2) == m) for m in range(len(morceaux))}
json.dump(dict(dur=round(dur, 3), tempo=TEMPO, src=src, segments=[dict(k=m, text=txt_m.get(m, ""), t0=round(t0 / TEMPO, 3), t1=round(t1_ / TEMPO, 3),
                                                                        raw=[round(morceaux[m][0] / SR, 3), round(morceaux[m][1] / SR, 3)], gap=round(g / TEMPO, 3))
                                                                   for m, t0, t1_, g in segs]),
          open(f"{pub}/build/voix_segments.json", "w"), ensure_ascii=False, indent=1)
mw = sum(1 for w in words) * 60 / max(1, words[-1]["e"] - words[0]["s"])
L = [f"{os.path.basename(src)} -> assets/voice.wav : {len(y) / SR:.1f} s -> {dur:.1f} s (tempo {TEMPO}) ; {lufs2:.1f} LUFS, crête {peak2:.1f} dBFS ;"
     f" {len(morceaux)} morceaux ; {mw:.0f} mots/min" + (f" ; micro-clics effacés à {', '.join(f'{a / SR:.2f} s' for a, _ in clics)}" if clics else "")
     + (f" ; respirations effacées à {', '.join(f'{a / SR:.2f} s' for a, _ in souffles)}" if souffles else ""),
     "écarts au texte affiché (morceaux transcrits seuls) : " + ("aucun" if not ecarts else ""), *["  " + e for e in ecarts],
     "respirations (silence d'origine -> gardé) :", *["  " + r for r in rapport],
     "morceaux entendus (transcrits seuls) :", *[f"  {m + 1:2d}. [{morceaux[m][0] / SR:6.2f}] {t}" for m, t in enumerate(textes)]]
open(f"{pub}/build/relecture_voix.txt", "w").write("\n".join(L) + "\n")
lines, cur = [], []
for i, w in enumerate(words):
    cur.append(f"{i}:{w['w']}@{w['s']:.2f}")
    if re.search(r"[.?!…»]$", w["w"]) or i in fin_partie: lines.append(" ".join(cur)); cur = []
if cur: lines.append(" ".join(cur))
open(f"{pub}/build/mots.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(L[:2 + len(ecarts)]))
print(f"-> {pub}/words.json ({len(words)} mots), build/mots.txt, build/relecture_voix.txt")
