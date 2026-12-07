"""Réécoute ciblée : transcrit seul (Whisper large-v3) un extrait de la voix montée d'une vidéo, ou du micro brut, et affiche le
   profil de niveau — pour trancher un mot douteux ou une alerte de reprise. Prend le verrou des étapes lourdes de kit_jordan/chaine.py.
   usage (racine) : work/.venv/bin/python "client jordan webserve/outils/reentendre.py" <dossier vidéo | micro> t0-t1 [t0-t1 …]
   « micro » = temps de la transcription de la session (micro brut)."""
import fcntl, os, subprocess, sys
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = f"{D}/travail/audio/combo1.wav" if sys.argv[1] == "micro" else f"{sys.argv[1].rstrip('/')}/assets/voice.wav"
lock = open(f"{D}/travail/.etape_lourde.lock", "w"); fcntl.flock(lock, fcntl.LOCK_EX)
import mlx_whisper
for spec in sys.argv[2:]:
    a, b = map(float, spec.split("-"))
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", src, "-ac", "1", "-ar", "16000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    r = mlx_whisper.transcribe(x, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, word_timestamps=True)
    print(f"{spec} : " + " ".join(f"{w['word'].strip()}@{a + w['start']:.2f}" for s in r["segments"] for w in s["words"]), flush=True)
