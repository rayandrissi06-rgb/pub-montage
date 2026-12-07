#!/usr/bin/env python3
"""Dérush fin : pour chaque plage d'un rush, les blocs de parole réels (seuil KIT_VAD_DB) et chaque mot avec son temps
   (Whisper large-v3, plage transcrite seule, sans a priori) — pour couper au mot près à l'intérieur d'une prise.
   usage (depuis la racine) : KIT_WORK=webserve/travail work/.venv/bin/python webserve/kit_ws/mots_prise.py 0002 315.3 325.0 [0002 a b …]"""
import os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work"))
import paths as P
from vad import load, blocks
import mlx_whisper
M = os.environ.get("KIT_WHISPER", "mlx-community/whisper-large-v3-mlx")
a_ = sys.argv[1:]
for k in range(0, len(a_), 3):
    n, a, b = a_[k], float(a_[k + 1]), float(a_[k + 2])
    x, sr = load(P.audio(n)); bl, _ = blocks(x, sr, a, b, min_sil=0.08)
    tmp = f"{P.WORK}/blk/mp.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", P.audio(n), tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo=M, language="fr", condition_on_previous_text=False, temperature=0.0,
                               word_timestamps=True, verbose=None)
    print(f"== {n} [{a}-{b}]  blocs : " + " ".join(f"{s:.2f}-{e:.2f}({p:+.0f})" for s, e, p in bl))
    print("   " + " ".join(f"{w['word'].strip()}@{w['start'] + a:.2f}-{w['end'] + a:.2f}" for s in r["segments"] for w in s["words"]), flush=True)
