"""Écoute de passages de la VOIX MONTÉE (assets/voice.wav) : pour chaque instant t (secondes du montage), transcrit [t-a, t+b] avec la
   consigne « avec les répétitions » et sans consigne. Pour vérifier les alertes de controle_coupes (mots étirés, parole sans mot).
   ../work/.venv/bin/python kit_tab/ecoute_montage.py videos/v07_… 40.6 125.7 143.05 [a=1.5 b=2.0]"""
import sys, subprocess, os
import mlx_whisper
vid = sys.argv[1].rstrip("/"); ts = [float(v) for v in sys.argv[2:] if "=" not in v]
a = next((float(v[2:]) for v in sys.argv[2:] if v.startswith("a=")), 1.5); b = next((float(v[2:]) for v in sys.argv[2:] if v.startswith("b=")), 2.0)
tmp = f"travail/blk/em_{os.getpid()}.wav"
for t in ts:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t - a):.3f}", "-to", f"{t + b:.3f}", "-i", f"{vid}/assets/voice.wav",
                    "-ac", "1", "-ar", "16000", "-af", "adelay=300|300,apad=pad_dur=0.6", tmp], check=True)
    out = []
    for p in ("Mot à mot, avec les répétitions et les hésitations.", None):
        r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                   temperature=0.0, initial_prompt=p, verbose=None)
        out.append(r["text"].strip())
    print(f"{t:7.2f} : [consigne] {out[0]}\n          [sans]     {out[1]}", flush=True)
os.remove(tmp)
