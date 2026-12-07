#!/usr/bin/env python3
"""Rafales de parole d'une plage de rush, d'après le niveau seul (aucune transcription) — pour voir ce que Whisper cache dans un mot
   « étiré » (reprise, faux départ, aparté) : seuil adaptatif = à mi-chemin entre le fond (10e centile de la plage) et la voix
   (95e centile), creux de moins de MIN_GAP fusionnés. Affiche aussi une ligne de profil (1 signe = 50 ms : ' ' fond, '.' faible,
   ':' moyen, '|' voix) avec un repère chaque seconde.
   usage (racine) : python3 webserve/kit_ws/rafales.py 0044 63 82 [0044 a b …]   (MIN_GAP=0.12 par défaut)"""
import os, sys, wave
import numpy as np
MIN_GAP = float(os.environ.get("MIN_GAP", "0.12"))
_c = {}


def env(n):
    if n not in _c:
        w = wave.open(f"webserve/travail/audio/{n}.wav"); sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        hop = sr // 100; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
        _c[n] = e
    return _c[n]


a_ = sys.argv[1:]
for k in range(0, len(a_), 3):
    n, a, b = a_[k], float(a_[k + 1]), float(a_[k + 2]); e = env(n)
    seg = e[int(a * 100):int(b * 100)]
    fl, vo = np.percentile(seg, 10), np.percentile(seg, 95); thr = fl + 0.5 * (vo - fl)
    on = seg > thr; bursts = []; s = None
    for i, o in enumerate(on):
        if o and s is None: s = i
        if not o and s is not None: bursts.append([s, i]); s = None
    if s is not None: bursts.append([s, len(on)])
    m = []
    for x in bursts:
        if m and (x[0] - m[-1][1]) / 100 < MIN_GAP: m[-1][1] = x[1]
        else: m.append(x)
    print(f"== {n} [{a}-{b}] fond {fl:.0f} dB, voix {vo:.0f} dB, seuil {thr:.0f}")
    print("   " + "  ".join(f"{a + x / 100:.2f}-{a + y / 100:.2f}" for x, y in m if y - x >= 6))
    prof = seg[:len(seg) // 5 * 5].reshape(-1, 5).max(1)
    ch = "".join(" " if v < fl + 4 else "." if v < thr else ":" if v < vo - 6 else "|" for v in prof)
    for j in range(0, len(ch), 100):
        print(f"   {a + j * 0.05:7.1f} " + "".join(ch[j + i:j + i + 20] + "'" for i in range(0, 100, 20)))
