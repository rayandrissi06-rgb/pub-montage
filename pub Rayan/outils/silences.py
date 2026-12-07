#!/usr/bin/env python3
"""Silences (≥ 60 ms sous seuil) et mots (transcription large) dans des plages de rush. usage : silences.py 0011 116 122 [0011 60 65 …]"""
import sys, json
sys.path.insert(0, "work")
from vad import load, env_db
import numpy as np
a = sys.argv[1:]
for k in range(0, len(a), 3):
    n, t0, t1 = a[k], float(a[k + 1]), float(a[k + 2])
    x, sr = load(f"work/audio/{n}.wav"); e, w = env_db(x, sr); ref = np.percentile(e, 99.5)
    seg = e[int(t0 / w):int(t1 / w)] - ref; fond = np.percentile(e - ref, 10); low = seg < fond + 6; out = []; j = 0
    while j < len(low):
        if low[j]:
            i = j
            while j < len(low) and low[j]: j += 1
            if (j - i) * w >= 0.06: out.append(f"{t0 + i * w:.2f}-{t0 + j * w:.2f}({seg[i:j].min():.0f})")
        else: j += 1
    tr = json.load(open(f"work/tr_mlx/{n}.json"))
    mots = [f"{x['word'].strip()}@{x['start']:.2f}" for s in tr["segments"] for x in s.get("words", []) if t0 - 0.3 <= x["start"] <= t1]
    print(f"== {n} {t0}-{t1}\n   silences: {' '.join(out)}\n   mots: {' '.join(mots)}")
