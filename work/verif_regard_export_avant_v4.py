#!/usr/bin/env python3
"""CONTRÔLE FINAL DU REGARD sur le FICHIER EXPORTÉ (19/11, Signé) : mesure MediaPipe de l'export (work/outils/regard, 10 i/s), puis liste
   chaque image où Rayan est net (ni sous un voile flou, ni sous une carte) et ne regarde pas l'objectif (mêmes seuils que
   regards_detail.py, calés sur le regard habituel de la pub). Rien ne doit rester.
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/verif_regard_export.py" <pub> <export.mp4>"""
import json, os, re, statistics, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A, E = sys.argv[1].rstrip("/"), sys.argv[2]
out = f"{A}/regard_export.json"
subprocess.run([f"{ROOT}/work/outils/regard/venv/bin/python", f"{ROOT}/work/outils/regard/regard_mp.py", E, "--fps", "10", "--json", out],
               capture_output=True)
R = json.load(open(out)); base = [r for r in json.load(open(f"{A}/regard_mp.json")) if "droite" in r]
med = {k: statistics.median(r[k] for r in base) for k in ("droite", "gauche", "bas")}
SD, SG, SB = max(0.28, med["droite"] + 0.15), max(0.28, med["gauche"] + 0.15), max(0.40, med["bas"] + 0.25)
h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
C = [(c0[k], c1[k]) for k in c0 if k in c1]
v_in = [float(x) for x in re.findall(r'tl\.to\("#flou",\{filter:"blur\(\d+px\)[^}]*\},([\d.]+)\);', h)]
v_out = [float(x) for x in re.findall(r'tl\.to\("#flou",\{filter:"blur\(0px\)[^}]*\},([\d.]+)\);', h)]
V = list(zip(v_in, v_out))
cache = lambda t: any(a - 0.02 <= t <= b + 0.12 for a, b in C) or any(a + 0.08 <= t <= b + 0.1 for a, b in V)
mauvais = [r for r in R if "droite" in r and not cache(r["t"]) and (r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45))]
print(f"== {os.path.basename(E)} : {len(R)} images, {len(V)} voiles, {len(C)} cartes ; images nettes hors caméra : {len(mauvais)}")
for r in mauvais: print(f"   {r['t']:6.2f} s  à droite {r['droite']:.2f}  à gauche {r['gauche']:.2f}  en bas {r['bas']:.2f}")
