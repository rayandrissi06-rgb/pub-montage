"""Transcrit des extraits d'un rush, chacun SEUL (grand modèle, sans contexte) : vérifier le premier et le dernier mot d'une coupe.
   usage : work/.venv/bin/python webserve/travail/derush/extraits.py 0014 a b [a b …]"""
import sys, subprocess, mlx_whisper
n = sys.argv[1]; a_ = list(map(float, sys.argv[2:]))
for k in range(0, len(a_), 2):
    a, b = a_[k], a_[k + 1]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", f"webserve/travail/audio/{n}.wav",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", "/tmp/extrait_v14.wav"], check=True)
    r = mlx_whisper.transcribe("/tmp/extrait_v14.wav", path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                               condition_on_previous_text=False, temperature=0.0)
    print(f"{a:7.2f}-{b:7.2f}  {r['text'].strip()}", flush=True)
