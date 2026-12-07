#!/usr/bin/env python3
"""Profil de niveau (10 ms) d'un passage + les creux les plus profonds : où couper DANS un morceau (entre deux mots).
   usage (racine) : python3 "client Rayan/diag renov /outils/creux.py" <audio> t0 t1"""
import subprocess, sys, numpy as np
src, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
n = int(0.01 * SR); m = len(y) // n
L = 20 * np.log10(np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
Ls = np.convolve(L, np.ones(3) / 3, mode="same")
print(" ".join(f"{t0 + i * 0.01:.2f}:{v:.0f}" for i, v in enumerate(Ls) if i % 2 == 0))
idx = sorted(range(1, m - 1), key=lambda i: Ls[i])[:8]
print("creux :", ", ".join(f"{t0 + i * 0.01:.2f} ({Ls[i]:.0f} dB)" for i in sorted(idx)))
