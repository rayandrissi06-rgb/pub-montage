#!/usr/bin/env python3
"""Fin tenue (règle « pas de fondu sonore moche » : ≈ 1,1 s d'image après le dernier mot). fins_de_mots --appliquer réduit la fin à
   ~0,4 s (il la prend pour un blanc) : on rallonge le dernier morceau de `d` s dans le rush (silence de la pièce) ; avec --gel, ces
   images seront la dernière vraie image figée (bake_video, clé « gel » posée par plans.py) — pour un rush où Rayan quitte la caméra
   des yeux juste après. Ensuite : bake_voice, plans.py, bake_video (--only dernier plan), plan.py. usage : fin_tenue.py <pub> <d> [--gel]"""
import json, subprocess, sys
A, d = sys.argv[1], float(sys.argv[2])
e = json.load(open(f"{A}/edl.json")); end = sum(s["frames"] for s in e["segments"]) / e["fps"]
subprocess.run([sys.executable, "webserve/kit_ws/retoucher.py", A, "--allonger", f"{end - 0.02:.3f}", f"{d:.3f}"], check=True)
e = json.load(open(f"{A}/edl.json"))
if "--gel" in sys.argv: e["gel_fin"] = round(d * e["fps"])
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(A, "fin rallongée de", d, "s", "(image figée)" if "--gel" in sys.argv else "")
