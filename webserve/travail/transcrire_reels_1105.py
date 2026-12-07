"""Transcription des reels réagis (16 / 21 / 26) au grand modèle, pour le texte attendu des morceaux « reel »."""
import subprocess, tempfile, os
import mlx_whisper
for n in ("evan_gratitude", "hamza_pourquoi_tu_te_bats", "odoo_fondateur"):
    w = os.path.join(tempfile.gettempdir(), f"reel_{n}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"webserve/travail/react_sources/{n}.mp4", "-ac", "1", "-ar", "16000", w], check=True)
    r = mlx_whisper.transcribe(w, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False)
    print("=== REEL", n, flush=True)
    for s in r["segments"]: print(f"{s['start']:6.2f}-{s['end']:6.2f} {s['text'].strip()}", flush=True)
    os.remove(w)
