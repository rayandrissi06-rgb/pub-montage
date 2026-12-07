#!/usr/bin/env python3
"""Détecteur de REPRISES et de MOTS ROGNÉS dans la voix montée d'une vidéo — à passer sur TOUTE la vidéo avant chaque rendu.
   Pourquoi : Whisper efface les hésitations (« Je vais te donner… Je vais te donner un exemple » devient un seul « Je vais te donner »),
   donc words.json ne montre pas les reprises (retour client du 2026-10-16 : 8 reprises et un mot coupé laissés dans la vidéo 03).
   Méthode : la voix est découpée en MORCEAUX (creux de niveau), chaque morceau est transcrit SEUL (grand modèle) ; on signale
     - REPRISE : un morceau qui commence comme le précédent, ou dont le précédent est le début (« Tu sens que… » / « Tu sens que tu brûles »),
     - COUPÉ   : un morceau qui finit en suspens (« … ») ou dont le texte ne correspond pas aux mots attendus à cet endroit.
   usage (racine) : work/.venv/bin/python webserve/kit_ws/reprises.py <dossier vidéo> [t0 t1]   -> build/reprises.txt"""
import json, os, re, subprocess, sys, difflib, numpy as np
import mlx_whisper
V = sys.argv[1].rstrip("/"); W = json.load(open(f"{V}/words.json"))
SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
dur = len(y) / SR; ref = np.sqrt((y ** 2).mean())
t0, t1 = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (0.0, dur)
ts = np.arange(t0, t1 - 0.02, 0.02)
L = np.array([20 * np.log10(np.sqrt((y[int(t * SR):int((t + 0.02) * SR)] ** 2).mean()) / ref + 1e-9) for t in ts])
# seuil adapté au bruit de fond de la vidéo (dehors, restaurant…) : à mi-chemin entre le fond (10e centile) et la voix (90e)
p10, p90 = np.percentile(L, 10), np.percentile(L, 90); THR = p10 + 0.5 * (p90 - p10)
bursts, s = [], None
for t, l in zip(ts, L):
    if l > THR and s is None: s = t
    if l <= THR and s is not None: bursts.append([s, t]); s = None
if s is not None: bursts.append([s, t1])
M = []
for b in bursts:
    if M and b[0] - M[-1][1] < 0.10: M[-1][1] = b[1]
    else: M.append(b)
M = [b for b in M if b[1] - b[0] >= 0.06]
norm = lambda x: re.sub(r"[^a-zà-ü0-9' ]", " ", x.lower().replace("’", "'")).split()
out = []
prev = None
for a, b in M:
    clip = f"/tmp/rep_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - 0.03):.3f}", "-to", f"{b + 0.03:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1",
                    "-ar", "16000", "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    txt = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                 initial_prompt="Mot à mot, avec les répétitions.")["text"].strip()
    exp = " ".join(w["w"] for w in W if a - 0.05 <= (w["s"] + w["e"]) / 2 < b + 0.05)
    flags = []
    n, p = norm(txt), norm(prev[2]) if prev else []
    if prev and n and p:
        k = min(3, len(p), len(n))
        if k >= 2 and n[:k] == p[:k]: flags.append("REPRISE (commence comme le morceau d'avant)")
        elif len(p) <= len(n) and difflib.SequenceMatcher(None, " ".join(p), " ".join(n[:len(p)])).ratio() > 0.8 and len(p) >= 2:
            flags.append("REPRISE (le morceau d'avant est le début de celui-ci)")
    if txt.endswith("...") or txt.endswith("…"): flags.append("en suspens")
    sim = difflib.SequenceMatcher(None, " ".join(norm(txt)), " ".join(norm(exp))).ratio() if exp else 1.0
    if exp and sim < 0.6: flags.append(f"texte différent des mots attendus ({sim:.2f})")
    line = f"{a:7.2f}-{b:6.2f} ({int(a // 60)}:{a % 60:05.2f})  {txt}" + (f"\n                 attendu : {exp}" if flags else "") + \
           ("".join(f"\n                 >>> {f}" for f in flags))
    out.append(line); print(line, flush=True)
    prev = (a, b, txt)
# ---- raccords : chaque coupe est réécoutée seule (1,5 s avant, 1 s après) ; les 2 derniers mots avant et les 2 premiers après
#      doivent être entendus en entier (« process » rogné était entendu « patience »)
e = json.load(open(f"{V}/edl.json")); Bc = [0]
for sg in e["segments"]: Bc.append(Bc[-1] + sg["frames"])
out.append("== raccords")
for c in [b / 30 for b in Bc[1:-1]]:
    if not (t0 <= c <= t1): continue
    a, b = max(0, c - 1.5), min(dur, c + 1.0)
    clip = f"/tmp/rac_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", "16000",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    heard = norm(mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                        initial_prompt="Mot à mot, avec les répétitions.")["text"])
    if len(heard) < 3 or {"abonner", "chaîne", "vidéos", "sous-titres", "merci"} & set(heard):   # transcription vide ou inventée : sans consigne
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, c - 2.0):.3f}", "-to", f"{min(dur, c + 1.2):.3f}", "-i", f"{V}/assets/voice.wav",
                        "-ac", "1", "-ar", "16000", "-af", "apad=pad_dur=0.4", clip], check=True)
        heard = norm(mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                                            condition_on_previous_text=False)["text"])
    before = [w for w in W if w["s"] < c - 0.02][-2:]; after = [w for w in W if w["s"] >= c - 0.02][:2]
    miss = []
    for w in before + after:
        for tok in norm(w["w"]):
            if len(tok) >= 3 and not any(difflib.SequenceMatcher(None, tok, h).ratio() >= 0.75 for h in heard): miss.append(w["w"])
    line = f"raccord {c:7.2f} ({int(c // 60)}:{c % 60:05.2f})  … {' '.join(w['w'] for w in before)} | {' '.join(w['w'] for w in after)} …  entendu : {' '.join(heard)}"
    if miss: line += f"\n                 >>> MOT ROGNÉ ? pas entendu : {', '.join(miss)}"
    out.append(line); print(line, flush=True)
os.makedirs(f"{V}/build", exist_ok=True)
open(f"{V}/build/reprises.txt", "w").write("\n".join(out) + "\n")
print(f"-> {V}/build/reprises.txt ({len(M)} morceaux, {sum('>>>' in l for l in out)} signalés)")
