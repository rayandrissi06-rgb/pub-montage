#!/usr/bin/env python3
"""Transcrit une voix off mot à mot (Whisper large-v3 MLX) -> <sortie>.json (mots + segments) et <sortie>.txt (lisible, avec temps).
   usage (racine du projet) : work/.venv/bin/python "client Rayan/diag renov /outils/transcrire.py" <audio> <sortie sans extension>"""
import json, subprocess, sys, os
import mlx_whisper
src, out = sys.argv[1], sys.argv[2]
wav = out + ".16k.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
r = mlx_whisper.transcribe(wav, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                           condition_on_previous_text=False, temperature=0.0)
words = [dict(w=w["word"].strip(), s=round(w["start"], 3), e=round(w["end"], 3), p=round(w.get("probability", 1), 3))
         for seg in r["segments"] for w in seg.get("words", [])]
json.dump(dict(words=words, segments=[dict(s=s["start"], e=s["end"], t=s["text"]) for s in r["segments"]]), open(out + ".json", "w"),
          ensure_ascii=False, indent=0)
with open(out + ".txt", "w") as f:
    for s in r["segments"]: f.write(f"[{s['start']:7.2f} - {s['end']:7.2f}] {s['text'].strip()}\n")
os.remove(wav)
print(f"{out}.txt : {len(words)} mots")
