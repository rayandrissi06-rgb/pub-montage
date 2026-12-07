"""Profil de niveau (dB, fenêtres de 20 ms) d'un rush autour de points de coupe : trouver les vrais creux entre deux mots.
   usage : work/.venv/bin/python webserve/travail/derush/enveloppe.py 0014 t0 t1 [t0 t1 …]"""
import sys, numpy as np, wave
n = sys.argv[1]; w = wave.open(f"webserve/travail/audio/{n}.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
ref = np.percentile(np.sqrt(np.convolve(x[:sr * 600] ** 2, np.ones(320) / 320, "valid")[::320]), 99)
a_ = list(map(float, sys.argv[2:]))
for k in range(0, len(a_), 2):
    t0, t1 = a_[k], a_[k + 1]; row = []
    for t in np.arange(t0, t1, 0.02):
        s = x[int(t * sr):int((t + 0.02) * sr)]; d = 20 * np.log10(np.sqrt((s ** 2).mean()) / ref + 1e-9)
        row.append(f"{t:.2f}:{d:+.0f}")
    print(" ".join(row)); print()
