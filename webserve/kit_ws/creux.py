#!/usr/bin/env python3
"""Creux de niveau d'une plage de rush (≥ 30 ms à plus de 12 dB sous le 95e centile de la plage), pour couper entre deux mots.
   Attention : relatif à la voix la plus forte de la plage — une voix faible (téléphone) peut passer pour un creux ; le vérifier
   à l'écoute isolée (kit_ws/ecoute.py).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/creux.py 0011 t0 t1 [t0 t1 …]"""
import subprocess, sys, numpy as np
n = sys.argv[1]; a_ = list(map(float, sys.argv[2:])); SR = 16000
for k in range(0, len(a_), 2):
    t0, t1 = a_[k], a_[k + 1]
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", f"webserve/travail/audio/{n}.wav",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(np.float64)
    hop = int(0.01 * SR); m = len(y) // hop
    L = np.array([20 * np.log10(np.sqrt((y[i * hop:(i + 1) * hop] ** 2).mean()) + 1e-9) for i in range(m)])
    ref = np.percentile(L, 95); low = L - ref < -12
    out = []; s = None
    for i, b in enumerate(list(low) + [False]):
        if b and s is None: s = i
        if not b and s is not None:
            if i - s >= 3: out.append(f"{t0 + s * 0.01:.2f}-{t0 + i * 0.01:.2f}({L[s:i].min() - ref:.0f})")
            s = None
    print(f"== {n} {t0}-{t1}: " + " ".join(out))
