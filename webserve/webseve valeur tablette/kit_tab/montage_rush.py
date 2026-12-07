"""Instant du montage -> morceau et instant du rush (pour aller lire le profil / le spectre au bon endroit).
   python3 kit_tab/montage_rush.py videos/v04_… 43.37 49.33"""
import sys, json
e = json.load(open(f"{sys.argv[1].rstrip('/')}/edl.json"))
for t in map(float, sys.argv[2:]):
    m = 0
    for i, s in enumerate(e["segments"]):
        d = s["frames"] / 30
        if m <= t < m + d or i == len(e["segments"]) - 1:
            print(f"montage {t:7.2f} -> morceau {i} ({s['in']:.2f}-{s['in'] + d:.2f}, montage {m:.2f}-{m + d:.2f})  rush {s['in'] + t - m:.3f}"); break
        m += d
