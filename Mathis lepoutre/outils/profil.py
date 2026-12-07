"""Profil de niveau du micro brut (pas de 10 ms) sur une plage, pour poser une coupe dans le vrai creux entre deux mots.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/profil.py" t0-t1 [t0-t1 …]
   Affiche une barre par pas de 20 ms et, pour chaque plage, les creux (≤ -30 dB sous la crête locale) d'au moins 30 ms."""
import os, sys, wave
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
w = wave.open(f"{D}/travail/audio/micro16k.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; m = len(x) // hop
L = 20 * np.log10(np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9)
for spec in sys.argv[1:]:
    a, b = map(float, spec.split("-")); i0, i1 = int(a * 100), int(b * 100); s = L[i0:i1]; pk = s.max()
    print(f"== {spec}  crête {pk:.1f} dB")
    for k in range(0, len(s), 2):
        v = s[k:k + 2].max(); n = int(max(0, v + 75) / 1.5)
        print(f"  {a + k / 100:8.2f} {v:6.1f} {'█' * n}")
    low = s < pk - 30; k = 0
    while k < len(low):
        if low[k]:
            j = k
            while j < len(low) and low[j]: j += 1
            if j - k >= 3: print(f"  creux {a + k / 100:.2f}-{a + j / 100:.2f} ({(j - k) * 10} ms, min {s[k:j].min():.1f} dB)")
            k = j
        else: k += 1
