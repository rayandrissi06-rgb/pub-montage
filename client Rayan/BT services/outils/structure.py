#!/usr/bin/env python3
"""Structure d'un plan.py BT sans rien construire : chaque plan (mot de départ, temps, durée), ses pages de sous-titres (temps, durée
   du dernier mot) — pour régler pages=[…] et les coupes. usage : work/.venv/bin/python outils/structure.py pubs/<pub>/plan.py"""
import runpy, sys
g = runpy.run_path(sys.argv[1], run_name="structure"); P = g["P"]; W = P.words
B = sorted(P.beats, key=lambda b: b["i"])
for k, b in enumerate(B):
    j = B[k + 1]["i"] if k + 1 < len(B) else len(W)
    t0 = P.t(b["i"]); t1 = P.t(j) if j < len(W) else W[-1]["e"]
    print(f"{b['i']:3d} {b['kind']:5} {t0:6.2f} +{t1 - t0:4.2f}  {' '.join(w['w'] for w in W[b['i']:j])}")
    for a, z in b["o"].get("pages", []):
        nx = P.tw(z + 1) if z + 1 < len(W) else W[-1]["e"]
        print(f"        [{a}-{z}] {P.tw(a):6.2f} page {nx - P.tw(a):4.2f} dernier {nx - P.tw(z):4.2f}  {' '.join(w['w'] for w in W[a:z + 1])}")
