#!/usr/bin/env python3
"""Découpe une voix off BRUTE en morceaux séparés par de vrais silences (≥ 0,18 s sous le seuil), transcrit chaque morceau SEUL
   (Whisper large-v3 ; une reprise apparaît comme deux morceaux qui commencent pareil) -> <sortie>.txt et <sortie>.json
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /outils/morceaux_brut.py" <audio> <sortie sans extension>"""
import json, os, subprocess, sys, numpy as np
import mlx_whisper
src, out = sys.argv[1], sys.argv[2]
SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
dur = len(y) / SR; hop = 0.01
ts = np.arange(0, dur - 0.02, hop)
L = np.array([20 * np.log10(np.sqrt((y[int(t * SR):int((t + 0.02) * SR)] ** 2).mean()) + 1e-9) for t in ts])
p10, p90 = np.percentile(L, 10), np.percentile(L, 95); THR = p10 + 0.35 * (p90 - p10)
on = L > THR; B, s = [], None
for t, o in zip(ts, on):
    if o and s is None: s = t
    if not o and s is not None: B.append([s, t]); s = None
if s is not None: B.append([s, dur])
M = []
for b in B:
    if M and b[0] - M[-1][1] < 0.18: M[-1][1] = b[1]
    else: M.append(b)
M = [b for b in M if b[1] - b[0] >= 0.08]
res = []; lines = [f"seuil {THR:.1f} dB (fond {p10:.1f}, voix {p90:.1f})"]
for a, b in M:
    clip = f"/tmp/mb_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - 0.04):.3f}", "-to", f"{b + 0.04:.3f}", "-i", src, "-ac", "1", "-ar", "16000",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    txt = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                 initial_prompt="Mot à mot, avec les répétitions et les hésitations.")["text"].strip()
    pk = float(L[int(a / hop):int(b / hop)].max())
    res.append(dict(a=round(a, 2), b=round(b, 2), t=txt, peak=round(pk, 1)))
    lines.append(f"{a:7.2f}-{b:7.2f} ({b - a:4.2f}s, pic {pk:5.1f})  {txt}")
    print(lines[-1], flush=True)
json.dump(res, open(out + ".json", "w"), ensure_ascii=False, indent=0)
open(out + ".txt", "w").write("\n".join(lines) + "\n")
