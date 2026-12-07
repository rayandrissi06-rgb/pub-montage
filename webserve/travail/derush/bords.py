"""Chaque bord de morceau d'une vidéo (edl.json) : niveau du rush au point de coupe et juste au-delà (côté retiré).
   Une coupe propre tombe dans un creux (niveau proche du fond) ; > -12 dB au point de coupe = on coupe dans un mot.
   usage : work/.venv/bin/python webserve/travail/derush/bords.py <dossier vidéo>"""
import sys, json, wave, re, numpy as np
V = sys.argv[1].rstrip("/"); e = json.load(open(f"{V}/edl.json"))
cache = {}
def lv(n, t0, t1):
    if n not in cache:
        w = wave.open(f"webserve/travail/audio/{n}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768
        sr = w.getframerate(); env = np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, "same")[::320])   # 20 ms
        cache[n] = (env, np.percentile(env, 99))
    env, ref = cache[n]; s = env[int(t0 * 50):max(int(t1 * 50), int(t0 * 50) + 1)]
    return 20 * np.log10(s.max() / ref + 1e-9)
for s in e["segments"]:
    n = re.search(r"_(\d{4})_D", s["src"]).group(1); a = s["in"]; b = a + s["frames"] / 30
    A = (lv(n, a - 0.10, a), lv(n, a, a + 0.04)); B = (lv(n, b - 0.04, b), lv(n, b, b + 0.10))
    fa = "  <-- DÉBUT DANS LA PAROLE ?" if max(A) > -12 else ""; fb = "  <-- FIN DANS LA PAROLE ?" if max(B) > -12 else ""
    print(f"{s['id']:>4} {a:7.2f}  avant {A[0]:+4.0f} | coupe {A[1]:+4.0f}{fa}")
    print(f"     {b:7.2f}  coupe {B[0]:+4.0f} | après {B[1]:+4.0f}{fb}   « {s['text'][:60]} »")
