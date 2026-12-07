#!/usr/bin/env python3
"""Transcription mot à mot (Whisper large-v3, sans a priori) des rushes du 06/11 -> work/tr_mlx/<n>.json + work/derush/<n>_mots.txt
   (une ligne par segment : début-fin, texte, puis les mots avec leur temps). usage : tr_mots.py 0010 0011 …"""
import sys, json, os
sys.path.insert(0, "kit"); sys.path.insert(0, "work")
import mlx_whisper
import paths as P
for n in sys.argv[1:]:
    r = mlx_whisper.transcribe(P.audio(n), path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0, verbose=None)
    json.dump(r, open(f"{P.WORK}/tr_mlx/{n}.json", "w"), ensure_ascii=False)
    with open(f"{P.WORK}/derush/{n}_mots.txt", "w") as out:
        for s in r["segments"]:
            out.write(f"{s['start']:7.2f}-{s['end']:7.2f}  {s['text'].strip()}\n")
            out.write("      " + " ".join(f"{w['word'].strip()}@{w['start']:.2f}" for w in s.get("words", [])) + "\n")
    print("->", n, flush=True)
