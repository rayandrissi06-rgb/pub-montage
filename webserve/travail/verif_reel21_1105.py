"""Le reel 21 dit-il « Pourquoi tu te bats ? » ou « … te branles ? » (Whisper large : « branles ») : 2e avis au modèle moyen, extraits seuls."""
import subprocess, tempfile, os
import mlx_whisper
src = "webserve/travail/react_sources/hamza_pourquoi_tu_te_bats.mp4"
for a, b in ((0.0, 2.0), (5.6, 8.8), (8.4, 11.0)):
    w = os.path.join(tempfile.gettempdir(), "r21.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", src, "-ac", "1", "-ar", "16000", "-af", "adelay=300,apad=pad_dur=0.6", w], check=True)
    for m in ("mlx-community/whisper-medium-mlx", "mlx-community/whisper-large-v3-mlx"):
        r = mlx_whisper.transcribe(w, path_or_hf_repo=m, language="fr", condition_on_previous_text=False, temperature=0.0)
        print(f"{a:5.1f}-{b:5.1f} {m.split('/')[-1][:14]} « {r['text'].strip()} »", flush=True)
