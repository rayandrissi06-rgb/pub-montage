#!/usr/bin/env python3
"""Dérushage complet d'un rush : chaque bloc de parole (séparé par ≥ 0,35 s de silence) est retranscrit SEUL, sans a priori,
   avec son niveau. Un bloc à plus de 8 dB sous Rayan est marqué « équipe ? » (quelqu'un qui souffle le texte ou commente).
   usage: derush.py <rush_num> [...]     -> work/derush/<rush_num>.txt   (lancer avec work/.venv/bin/python)"""
import sys, os, subprocess
sys.path.insert(0, "work")
from vad import load, blocks
import mlx_whisper
import paths as P
os.makedirs(f"{P.WORK}/derush", exist_ok=True); os.makedirs(f"{P.WORK}/blk", exist_ok=True)
for n in sys.argv[1:]:
    x, sr = load(P.audio(n)); bl, ref = blocks(x, sr, 0, len(x) / sr, thr_rel=-32, min_sil=0.35)
    out = open(f"{P.WORK}/derush/{n}.txt", "w")
    for s, e, p in bl:
        if e - s < 0.25: continue
        tmp = f"{P.WORK}/blk/dr_{n}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(max(s - 0.05, 0)), "-t", str(e - s + 0.12), "-i", P.audio(n), tmp], check=True)
        r = mlx_whisper.transcribe(tmp, path_or_hf_repo=P.WHISPER, language="fr", condition_on_previous_text=False,
                                   temperature=0.0, verbose=None)
        line = f"{s:7.2f}-{e:7.2f} ({e - s:4.1f}s {p:+4.0f} dB){' équipe ?' if p < -8 else ''}  « {r['text'].strip()} »"
        out.write(line + "\n"); out.flush()
    out.close(); print("->", f"{P.WORK}/derush/{n}.txt", flush=True)
