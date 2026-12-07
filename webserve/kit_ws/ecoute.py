#!/usr/bin/env python3
"""Écoute isolée : chaque extrait est transcrit SEUL (grand modèle, entouré de silence) — pour vérifier un point de coupe (le mot
   d'avant / d'après est-il entier ? un bout de mot voisin dépasse-t-il ?). Source = un rush (n° « 0011 », piste 16 kHz de
   travail/audio, ou le fichier vidéo avec --rush et un filtre) ou la voix montée d'une vidéo (« voix:<dossier vidéo> »).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/ecoute.py 0011 t0 t1 [0011 t0 t1 …] [--filtre "highpass=f=200,lowpass=f=4000,volume=8dB"]
   Une étape lourde (Whisper large) : ne pas lancer en même temps qu'une bande 4K ou un rendu (mémoire de la machine)."""
import os, subprocess, sys, tempfile
import mlx_whisper
args = sys.argv[1:]; filt = ""
if "--filtre" in args: i = args.index("--filtre"); filt = args[i + 1] + ","; del args[i:i + 2]
tmp = os.path.join(tempfile.gettempdir(), f"ecoute_{os.getpid()}.wav")
for k in range(0, len(args), 3):
    n, t0, t1 = args[k], float(args[k + 1]), float(args[k + 2])
    src = f"{n[5:]}/assets/voice.wav" if n.startswith("voix:") else f"webserve/travail/audio/{n}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", src, "-ac", "1", "-ar", "16000",
                    "-af", f"{filt}adelay=300,apad=pad_dur=0.6", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, initial_prompt="Mot à mot, avec les répétitions.")
    print(f"{n[-14:]} {t0:8.2f}-{t1:8.2f}  « {r['text'].strip()} »", flush=True)
os.path.exists(tmp) and os.remove(tmp)
