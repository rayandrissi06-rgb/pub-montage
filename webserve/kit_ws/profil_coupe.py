#!/usr/bin/env python3
"""Profil de niveau autour d'un point de coupe (±0,25 s, 10 ms par signe) : ' ' fond, '.' fond+3..8 dB, ':' au-dessus mais sous
   -20 dB, '|' voix ; ^ = la coupe. Pour placer une coupe dans un VRAI silence (règle du 2026-10-20).
   usage (racine) : python3 webserve/kit_ws/profil_coupe.py 0011 t [t …]  (ou 0011:t pour mélanger les rushes)"""
import sys, wave, numpy as np
_c = {}
def env(n):
    if n not in _c:
        w = wave.open(f"webserve/travail/audio/{n}.wav"); sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        hop = sr // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
        _c[n] = (e, np.percentile(e, 99.5))
    return _c[n]
n0 = sys.argv[1]
for arg in sys.argv[2:]:
    n, t = (arg.split(":") if ":" in arg else (n0, arg)); t = float(t); e, ref = env(n)
    i = int(round(t * 100)); v = e[i - 25:i + 26] - ref; fl = np.percentile(e[max(0, i - 300):i + 300], 10) - ref
    s = "".join(" " if x < fl + 3 else "." if x < fl + 8 else ":" if x < -20 else "|" for x in v)
    print(f"{n} {t:8.2f} fond {fl:+.0f}  [{s[:25]}^{s[25:]}]")
