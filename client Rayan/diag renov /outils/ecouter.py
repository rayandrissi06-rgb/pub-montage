#!/usr/bin/env python3
"""Transcrit des extraits isolés d'un fichier audio, mot à mot avec les temps (pour vérifier un passage douteux).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /outils/ecouter.py" <audio> t0 t1 [t0 t1 …]"""
import os, subprocess, sys
import mlx_whisper
src = sys.argv[1]; sp = list(map(float, sys.argv[2:]))
for k in range(0, len(sp), 2):
    a, b = sp[k], sp[k + 1]; clip = f"/tmp/ec_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", src, "-ac", "1", "-ar", "16000",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, initial_prompt="Mot à mot, avec les répétitions et les hésitations.")
    ws = [f"{w['word'].strip()}@{a + w['start'] - 0.3:.2f}" for s in r["segments"] for w in s.get("words", [])]
    print(f"== {a:.2f}-{b:.2f} : {r['text'].strip()}\n   {' '.join(ws)}")
