"""Écoute isolée par lot (un seul chargement du modèle) : chaque ligne du fichier = « rush début fin [gain_dB] [note] » ;
   transcrit l'extrait seul (grand modèle, consigne « avec les répétitions »), remonté de gain_dB si le passage est dit bas.
   ../work/.venv/bin/python kit_tab/ecoute_lot.py liste.txt"""
import sys, subprocess, os
import mlx_whisper
tmp = f"travail/blk/lot_{os.getpid()}.wav"
for line in open(sys.argv[1]):
    p = line.split()
    if not p or line.startswith("#"): continue
    n, a, b = p[0], float(p[1]), float(p[2]); g = float(p[3]) if len(p) > 3 else 0.0; note = " ".join(p[4:])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"travail/audio/{n}.wav",
                    "-af", f"volume={g}dB,adelay=300|300,apad=pad_dur=0.6", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, initial_prompt="Mot à mot, avec les répétitions.", verbose=None)
    print(f"{n} {a:7.2f}-{b:7.2f} (+{g:.0f} dB) {note:28s} : {r['text'].strip()}", flush=True)
os.remove(tmp)
