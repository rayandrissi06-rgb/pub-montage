"""Écoute isolée : transcrit (grand modèle) l'extrait rush[a -> b] pour plusieurs fins b, pour voir où un mot est entier.
   ../work/.venv/bin/python kit_tab/ecoute.py 0007 101.5 103.14 103.3 103.45   (début négatif = -a : faire varier le DÉBUT jusqu'à b fixe)"""
import sys, subprocess, os
import mlx_whisper
n, a = sys.argv[1], float(sys.argv[2]); ends = [float(v) for v in sys.argv[3:]]
tmp = f"travail/blk/ecoute_{os.getpid()}.wav"
for b in ends:
    s, e = (a, b) if a >= 0 else (b, -a)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-i", f"travail/audio/{n}.wav",
                    "-af", "adelay=300|300,apad=pad_dur=0.6", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, initial_prompt="Mot à mot, avec les répétitions.", verbose=None)
    print(f"{s:7.2f} -> {e:7.2f} : {r['text'].strip()}", flush=True)
os.remove(tmp)
