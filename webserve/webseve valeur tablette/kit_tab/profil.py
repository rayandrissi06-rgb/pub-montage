"""Profil de niveau (dB sous la voix, pas de 20 ms) d'une plage d'un rush : repérer les mots et les creux.  python3 kit_tab/profil.py 0007 84.0 85.5"""
import sys, wave, numpy as np
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
w = wave.open(f"travail/audio/{n}.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(2 * hop) / (2 * hop), "same")[::hop]) + 1e-9)
ref = np.percentile(e, 99.5)
row = []
for j in range(int(a * 100), int(b * 100), 2):
    v = e[j] - ref; bar = "#" * max(0, int((v + 45) / 3))
    row.append(f"{j / 100:7.2f} {v:+4.0f} {bar}")
print("\n".join(row))
