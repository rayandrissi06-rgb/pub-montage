#!/usr/bin/env python3
"""Découpe la voix montée en MORCEAUX (séparés par des creux de niveau) sur une plage, et transcrit chaque morceau seul :
   une reprise (« tu… tu passes ») apparaît comme deux morceaux qui commencent pareil. Sert à vérifier un endroit douteux.
   usage : work/.venv/bin/python webserve/kit_ws/morceaux.py <dossier vidéo> t0 t1 [t0 t1 …]   (secondes du montage)"""
import subprocess, sys, os, numpy as np
import mlx_whisper
V = sys.argv[1].rstrip("/"); spans = list(map(float, sys.argv[2:]))
SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
ref = np.sqrt((y ** 2).mean())
lev = lambda a: 20 * np.log10(np.sqrt((y[int(a * SR):int((a + 0.02) * SR)] ** 2).mean()) / ref + 1e-9)
for k in range(0, len(spans), 2):
    t0, t1 = spans[k], spans[k + 1]
    ts = np.arange(t0, t1, 0.02); L = np.array([lev(t) for t in ts])
    on = L > -16; bursts = []; s = None
    for t, o in zip(ts, on):
        if o and s is None: s = t
        if not o and s is not None: bursts.append([s, t]); s = None
    if s is not None: bursts.append([s, t1])
    merged = []
    for b in bursts:                                   # creux de moins de 70 ms : même morceau
        if merged and b[0] - merged[-1][1] < 0.07: merged[-1][1] = b[1]
        else: merged.append(b)
    merged = [b for b in merged if b[1] - b[0] >= 0.06]
    print(f"== {t0:.2f}-{t1:.2f} s ({int(t0 // 60)}:{t0 % 60:05.2f})")
    for a, b in merged:
        clip = f"/tmp/morceau_{os.getpid()}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a - 0.03:.3f}", "-to", f"{b + 0.03:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1",
                        "-ar", "16000", "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
        r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                   initial_prompt="Mot à mot, avec les répétitions.")
        print(f"   {a:7.2f}-{b:6.2f} ({b - a:.2f} s)  {r['text'].strip()}")
