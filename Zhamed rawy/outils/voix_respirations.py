#!/usr/bin/env python3
"""Règle les respirations d'une voix off générée, sans toucher aux mots, et la relit (brief_voix.md, contrôles 2 et 3) :
   - la voix est coupée en MORCEAUX aux vrais silences (≥ 0,2 s, trouvés au niveau sonore) ; chaque morceau est transcrit SEUL
     (Whisper large-v3, sans initial_prompt) puis aligné sur le script -> on sait quel mot du script finit chaque morceau
     (les horodatages de Whisper débordent sur les blancs : inutilisables pour ça) ; mots manquants / en trop signalés ;
   - entre deux phrases : 0,45 à 0,6 s (pause naturelle gardée si elle est dans la fourchette) ;
     avant « This is not for everyone » : 0,85 s ; avant « Apply below » : 0,6 s ;
     ailleurs (virgule, tiret, souffle) : on raccourcit seulement ce qui dépasse 0,45 s, jamais allongé ;
   - 0,15 s de blanc en tête, 0,4 s en queue ; niveau ramené à -16 LUFS (limiteur à -1,5 dBFS si besoin).
   Un silence raccourci garde son début et sa fin (fondus de 8 ms) ; un silence allongé est prolongé avec son propre fond.
   usage (racine) : work/.venv/bin/python "Zhamed rawy/outils/voix_respirations.py" <voix.mp3> <texte.txt> <sortie.wav>
   -> sortie.wav + sortie.relecture.txt"""
import difflib, os, re, subprocess, sys, tempfile
import numpy as np
import mlx_whisper

src, texte, dst = sys.argv[1:4]
SR = 44100
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32).copy()
HOP = int(0.01 * SR)
db = np.array([20 * np.log10(np.sqrt((y[i:i + 2 * HOP] ** 2).mean()) + 1e-9) for i in range(0, len(y), HOP)])
sil = db < np.percentile(db, 95) - 40
runs, s = [], None
for k, v in enumerate(sil):
    if v and s is None: s = k
    if not v and s is not None:
        if k - s >= 20: runs.append((s * HOP, k * HOP))
        s = None
voix = np.where(~sil)[0]; deb, fin = voix[0] * HOP, (voix[-1] + 2) * HOP
runs = [(a, b) for a, b in runs if a > deb and b < fin]
bornes = [deb] + [x for r in runs for x in r] + [fin]
morceaux = list(zip(bornes[::2], bornes[1::2]))
# micro-clics isolés dans un blanc (< 0,1 s, 25 dB sous la voix ; Whisper y entend « Thank you ») : rendus au silence
haut = np.percentile(db, 95)
clics = [(a, b) for a, b in morceaux if b - a < 0.1 * SR and db[a // HOP:b // HOP + 1].max() < haut - 25]
for a, b in clics: y[a:b] = 0
morceaux = [m for m in morceaux if m not in clics]

# --- transcription de chaque morceau seul
norm = lambda x: re.sub(r"[^a-z0-9' ]", " ", x.lower().replace("’", "'").replace("-", " ")).split()
NUM = {"20": "twenty", "3": "three"}
tmp = tempfile.mkdtemp()
entendu = []                                   # (mot, n° du morceau)
textes = []
for m, (a, b) in enumerate(morceaux):
    clip = f"{tmp}/m.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ar", "16000",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", clip], input=y[max(0, a - HOP * 3):b + HOP * 3].tobytes(), check=True)
    t = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="en",
                               condition_on_previous_text=False)["text"].strip()
    textes.append(t); entendu += [(NUM.get(w, w), m) for w in norm(t)]

# --- alignement sur le script
brut = open(texte).read().split()
A = [(w, i) for i, t in enumerate(brut) for w in norm(t)]
fin_morceau, ecarts = {}, []
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [w for w, _ in A], [w for w, _ in entendu], autojunk=False).get_opcodes():
    if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
        for k in range(a1 - a0):
            m = entendu[b0 + k][1]; fin_morceau[m] = max(fin_morceau.get(m, -1), A[a0 + k][1])
    if op != "equal":
        ecarts.append(f"{op:8s} script « {' '.join(w for w, _ in A[a0:a1])} »  entendu « {' '.join(w for w, _ in entendu[b0:b1])} »"
                      + (f"  (morceau {entendu[b0][1] + 1})" if b1 > b0 else ""))

def cible(m, gap):
    """pause voulue après le morceau m"""
    j = fin_morceau.get(m)
    if j is None: return min(gap, 0.45), "?"
    p = brut[j]; suiv = brut[j + 1] if j + 1 < len(brut) else ""
    if suiv == "—": p += " —"; suiv = brut[j + 2] if j + 2 < len(brut) else ""
    lab = f"{p} | {suiv}"
    if p.endswith(".") and suiv == "This": return 0.85, lab
    if p.endswith("…"): return 0.6, lab
    if re.search(r"[.!?]$", p): return min(max(gap, 0.45), 0.6), lab
    return min(gap, 0.45), lab

def fondu(x, n=int(0.008 * SR)):
    x = x.copy(); n = min(n, len(x) // 2)
    if n: x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x

out, rapport, phrases_vues = [np.zeros(int(0.15 * SR), np.float32)], [], set()
for m, (a, b) in enumerate(morceaux):
    out.append(y[a:b])
    if m + 1 == len(morceaux): break
    g = y[b:morceaux[m + 1][0]]; t, lab = cible(m, len(g) / SR); n = int(t * SR)
    if n < len(g):
        h = n // 2; out += [fondu(g[:h]), fondu(g[len(g) - (n - h):])]
    else:
        fond = g[int(len(g) * 0.25):int(len(g) * 0.75)]; reste = n - len(g); bouts = [g[:len(g) // 2]]
        while reste > 0:
            k = min(reste, len(fond)); bouts.append(fondu(fond[:k])); reste -= k
        bouts.append(g[len(g) // 2:]); out += bouts
    if fin_morceau.get(m) is not None: phrases_vues.add(fin_morceau[m])
    rapport.append(f"{lab:34s} {len(g) / SR:5.2f} s -> {n / SR:4.2f} s")
queue = int(0.4 * SR); out.append(np.zeros(queue, np.float32))
z = np.concatenate(out); f50 = int(0.05 * SR)
z[-queue - f50:-queue] *= np.linspace(1, 0, f50)

# --- niveau
t1 = f"{tmp}/z.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s24le", t1],
               input=z.tobytes(), check=True)
def mesure(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]), float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1])
lufs, peak = mesure(t1); gain = -16 - lufs
filt = f"volume={gain:.2f}dB" + (",alimiter=limit=0.84:level=false" if peak + gain > -1.5 else "")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", t1, "-af", filt, "-c:a", "pcm_s24le", dst], check=True)
lufs2, peak2 = mesure(dst)

manque = [t for j, t in enumerate(brut[:-1]) if re.search(r"[.…]$", t) and j not in phrases_vues]
L = [f"{os.path.basename(dst)} : {len(y) / SR:.1f} s -> {len(z) / SR:.1f} s ; {lufs2:.1f} LUFS, crête {peak2:.1f} dBFS"
     f"{' (limiteur)' if peak + gain > -1.5 else ''} ; {len(morceaux)} morceaux"
     + (f" ; micro-clics effacés à {', '.join(f'{a / SR:.2f} s' for a, _ in clics)}" if clics else ""),
     "écarts au script (morceaux transcrits seuls) : " + ("aucun" if not ecarts else ""), *["  " + e for e in ecarts],
     "fins de phrase sans respiration : " + (", ".join(manque) if manque else "aucune"),
     "respirations :", *["  " + r for r in rapport],
     "morceaux entendus :", *[f"  {i + 1:2d}. {t}" for i, t in enumerate(textes)]]
open(re.sub(r"\.wav$", ".relecture.txt", dst), "w").write("\n".join(L) + "\n")
print("\n".join(L[:3 + len(ecarts) + 1]))
