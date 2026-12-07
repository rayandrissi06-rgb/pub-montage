"""Point de coupe au creux du son : pour chaque instant approximatif, l'instant de plus faible énergie (fenêtre 30 ms) à ±R s,
   avec le niveau (dB sous la voix) et le profil autour.   python3 kit_tab/creux.py 0007 34.6 73.2 … [R=0.15]"""
import sys, wave, numpy as np
n = sys.argv[1]; ts = [float(v) for v in sys.argv[2:] if not v.startswith("R=")]
R = next((float(v[2:]) for v in sys.argv[2:] if v.startswith("R=")), 0.15)
w = wave.open(f"travail/audio/{n}.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(3 * hop) / (3 * hop), "same")[::hop]) + 1e-9)
ref = np.percentile(e, 99.5)
for t in ts:
    i0, i1 = int((t - R) * 100), int((t + R) * 100); k = i0 + int(e[i0:i1].argmin())
    prof = " ".join(f"{e[j] - ref:+.0f}" for j in range(k - 12, k + 13, 3))
    print(f"{t:7.2f} -> creux {k / 100:7.2f} s ({e[k] - ref:+.0f} dB)   profil -0,12..+0,12 s : {prof}")
