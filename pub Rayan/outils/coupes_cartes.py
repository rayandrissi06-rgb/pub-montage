#!/usr/bin/env python3
"""Règle « coupes calées sur les animations » (tous projets) : aucun changement de plan 0-0,6 s AVANT l'arrivée d'une carte plein écran
   ni 0-0,6 s APRÈS son départ (la coupe doit se cacher sous la carte ou tomber pile sur son entrée / sa sortie, à 0,07 s près).
   Lit edl.json (plans posés par plans.py) et index.html (plan.py). usage : coupes_cartes.py <pub>"""
import json, re, sys
A = sys.argv[1].rstrip("/")
e = json.load(open(f"{A}/edl.json")); h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
cuts = sorted({s["f"][0] / 30 for s in e["shots"] if s["f"][0] > 0})
bad = 0
for k in c0:
    a, b = c0[k], c1.get(k, 1e9)
    for t in cuts:
        if a - 0.6 < t < a - 0.07: print(f"  {k} : coupe à {t:.2f}, {a - t:.2f} s AVANT l'entrée ({a:.2f})"); bad += 1
        if b + 0.07 < t < b + 0.6: print(f"  {k} : coupe à {t:.2f}, {t - b:.2f} s APRÈS la sortie ({b:.2f})"); bad += 1
print(f"== {A} : {len(c0)} cartes, {len(cuts)} coupes, {bad} coupe(s) mal calée(s)")
