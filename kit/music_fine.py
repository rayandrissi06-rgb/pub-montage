"""Zoom sur un passage d'un morceau, par pas de 50 ms (énergie totale et basses) : sert à trouver à 0,05 s près l'instant où
   la rythmique entre (les basses passent de -30 à 0 dB).   usage: music_fine.py <fichier> <début_s> <fin_s>"""
import sys, subprocess, numpy as np
SR = 22050
p, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
n = int(0.05 * SR); m = len(x) // n
X = np.abs(np.fft.rfft(x[:m * n].reshape(m, n) * np.hanning(n), axis=1)); f = np.fft.rfftfreq(n, 1 / SR)
tot = 20 * np.log10(np.sqrt((X ** 2).sum(1)) + 1e-9); low = 20 * np.log10(np.sqrt((X[:, f < 180] ** 2).sum(1)) + 1e-9)
tot -= tot.max(); low -= low.max()
print(p.split("/")[-1], f"{t0}-{t1}")
for i in range(0, m, 10):
    print(f"{t0 + i * 0.05:7.2f} tot " + " ".join(f"{v:4.0f}" for v in tot[i:i + 10]) + "  | basses " + " ".join(f"{v:4.0f}" for v in low[i:i + 10]))
