#!/usr/bin/env python3
"""Dérush fin d'une plage longue ou difficile (appel au haut-parleur, vlog) : la plage est découpée en BLOCS de parole (séparés par
   ≥ GAP s sous le seuil KIT_VAD_DB), chaque bloc est transcrit SEUL (grand modèle, mots horodatés) — Whisper ne peut plus sauter
   un passage ni inventer (« On parle de la vie » sur 20 s d'appel), et une reprise apparaît comme deux blocs qui commencent pareil.
   usage (racine) : KIT_WORK=webserve/travail KIT_VAD_DB=-24 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0011 224 270 [0011 a b …]
   variable GAP (défaut 0,25 s)"""
import os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work"))
import paths as P
from vad import load, blocks
import mlx_whisper
M = os.environ.get("KIT_WHISPER", "mlx-community/whisper-large-v3-mlx")
GAP = float(os.environ.get("GAP", "0.25"))
a_ = sys.argv[1:]
for k in range(0, len(a_), 3):
    n, a, b = a_[k], float(a_[k + 1]), float(a_[k + 2])
    x, sr = load(P.audio(n)); bl, _ = blocks(x, sr, a, b, min_sil=0.08)
    grp = []
    for s, e, p in bl:
        if grp and s - grp[-1][1] < GAP: grp[-1][1] = e; grp[-1][2] = max(grp[-1][2], p)
        else: grp.append([s, e, p])
    print(f"== {n} [{a}-{b}]", flush=True)
    for s, e, p in grp:
        if e - s < 0.12: continue
        tmp = f"{P.WORK}/blk/bp_{os.getpid()}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s - 0.05:.3f}", "-to", f"{e + 0.08:.3f}", "-i", P.audio(n),
                        "-af", "adelay=300|300,apad=pad_dur=0.5", tmp], check=True)
        r = mlx_whisper.transcribe(tmp, path_or_hf_repo=M, language="fr", condition_on_previous_text=False, temperature=0.0,
                                   word_timestamps=True, initial_prompt="Mot à mot, avec les répétitions.", verbose=None)
        ws = [w for sg in r["segments"] for w in sg["words"]]
        off = s - 0.05 - 0.3
        txt = " ".join(f"{w['word'].strip()}@{w['start'] + off:.2f}" for w in ws)
        print(f"  {s:7.2f}-{e:7.2f} ({p:+.0f} dB)  {txt}", flush=True)
