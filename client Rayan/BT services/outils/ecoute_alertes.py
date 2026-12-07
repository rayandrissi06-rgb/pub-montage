#!/usr/bin/env python3
"""Écoute isolée de chaque morceau signalé par kit/reprises_fines.py (« N mots entendus pour M attendus ») : le mot du milieu du
   morceau est passé à kit_motion/outils/ecoute_mots.py (passage entier / 1re moitié seule / 2de moitié seule ; une reprise collée
   réapparaît dans une moitié). -> <pub>/build/ecoute_alertes.txt (verdicts à reporter dans <pub>/reprises_verifiees.json).
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/outils/ecoute_alertes.py" <pub> …"""
import json, re, subprocess, sys
for pub in sys.argv[1:]:
    pub = pub.rstrip("/"); W = json.load(open(f"{pub}/words.json")); idx = []
    for l in open(f"{pub}/build/reprises_fines.txt"):
        m = re.match(r"\s*([\d.]+)-\s*([\d.]+) \[m\d+\]", l)
        if not m: continue
        a, b = float(m.group(1)), float(m.group(2))
        ws = [i for i, w in enumerate(W) if a - 0.05 <= w["s"] < b]
        if ws: idx.append(ws[len(ws) // 2])
    r = subprocess.run([sys.executable, "client Rayan/kit_motion/outils/ecoute_mots.py", pub] + [str(i) for i in idx],
                       capture_output=True, text=True)
    out = "\n".join(l for l in r.stdout.splitlines() if "Fetching" not in l)
    open(f"{pub}/build/ecoute_alertes.txt", "w").write(out + "\n"); print(f"== {pub} ({len(idx)} morceaux)\n{out}", flush=True)
