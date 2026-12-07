#!/usr/bin/env python3
"""Aide au dérush : pour une prise approximative (rush, début, fin), mesure les blocs de parole réels
et re-transcrit la prise seule pour vérifier le texte.
   usage: takes.py <rush_num> <a> <b> [<rush_num> <a> <b> ...]"""
import sys, subprocess, glob, numpy as np
sys.path.insert(0, "work")
from vad import load, blocks
import mlx_whisper
args = sys.argv[1:]
for k in range(0, len(args), 3):
    n, a, b = args[k], float(args[k + 1]), float(args[k + 2])
    x, sr = load(f"work/audio/{n}.wav")
    bl, ref = blocks(x, sr, a, b, thr_rel=-32, min_sil=0.12)
    bl = [z for z in bl if z[2] > -14]                    # on ignore souffles et bruits (> 14 dB sous la voix)
    if not bl: print(f"== {n} [{a}-{b}]  aucune parole au niveau de Rayan (voix de l'équipe ou silence)"); continue
    s0, s1 = bl[0][0], bl[-1][1]; pk = max(z[2] for z in bl)
    tmp = "work/blk/tmp.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s0 - 0.05), "-t", str(s1 - s0 + 0.15), "-i", f"work/audio/{n}.wav", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="work/models/medium-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, verbose=None)
    gaps = [round(bl[i + 1][0] - bl[i][1], 2) for i in range(len(bl) - 1)]
    alerte = "   ⚠ VOIX FAIBLE : sans doute l'équipe qui souffle — vérifier à l'image que les lèvres de Rayan bougent" if pk < -8 else ""
    print(f"== {n} [{a}-{b}]  parole {s0:.2f} -> {s1:.2f} ({s1 - s0:.2f}s)  niveau {pk:+.1f} dB  pauses internes: {gaps}{alerte}")
    print("   «", r["text"].strip(), "»", flush=True)
