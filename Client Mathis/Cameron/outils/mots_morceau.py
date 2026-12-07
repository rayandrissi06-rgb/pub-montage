#!/usr/bin/env python3
"""Temps de chaque mot d'un passage de la voix (Whisper large-v3, word_timestamps) + profil du rush DÉBRUITÉ autour d'un mot :
   sert à placer une coupe DANS un morceau au vrai silence (règle « coupes au vrai silence » : ≤ -30 dB sous la voix, mesuré sur le
   rush débruité ; les temps Whisper sont faux de 0,1 à 0,4 s -> ils ne servent qu'à trouver la zone, le profil tranche).
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/outils/mots_morceau.py" <audio> t0 t1 [<audio débruité>]"""
import os, subprocess, sys, tempfile
import numpy as np
os.environ["HF_HUB_OFFLINE"] = "1"
import mlx_whisper

src, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); den = sys.argv[4] if len(sys.argv) > 4 else src
with tempfile.TemporaryDirectory() as d:
    w = f"{d}/m.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", src, "-ac", "1", "-ar", "16000", w], check=True)
    r = mlx_whisper.transcribe(w, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False)
for s in r["segments"]:
    for x in s.get("words", []):
        print(f"  {t0 + x['start']:8.2f}-{t0 + x['end']:8.2f}  {x['word'].strip()}")
# profil du rush (débruité si donné), 10 ms, lissé sur 30 ms
SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", den, "-ac", "1", "-ar", str(SR),
                                  "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
n = int(0.01 * SR); m = len(y) // n
L = 20 * np.log10(np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9); Ls = np.convolve(L, np.ones(3) / 3, mode="same")
pk = np.percentile(Ls, 95)
print(f"voix ≈ {pk:.0f} dB ; silences ≥ 60 ms sous {pk - 30:.0f} dB (voix − 30) :")
on = Ls < pk - 30; i = 0
while i < m:
    if on[i]:
        j = i
        while j < m and on[j]: j += 1
        if j - i >= 6: print(f"  {t0 + i * 0.01:8.2f}-{t0 + j * 0.01:8.2f}  ({(j - i) * 10} ms, min {Ls[i:j].min():.0f} dB)")
        i = j
    else: i += 1
