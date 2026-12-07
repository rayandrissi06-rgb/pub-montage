#!/usr/bin/env python3
"""Écrit ads/adNN/edl.json à partir d'une liste compacte de prises (début et fin RÉELS de la parole, mesurés avec takes.py) :
   marges ajoutées ici (0,08 s avant, 0,10 s après ; « +x » après la fin pour rallonger une prise dont la pose est tenue).
   usage (dans un script Python) :  from mkedl import mkedl ; mkedl("ads/ad09", [("0093", 15.02, 18.18, "texte"), ("0096", 70.21, 73.72, "texte", 0.4)])
   Les étalonnages par décor sont posés automatiquement ; les plans (un par prise) sont provisoires : les affiner après make_words."""
import json, os, glob
G_PORCHE = "curves=all='0/0 0.17/0.02 0.33/0.23 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.50,colorbalance=rs=0.04:bs=-0.05:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.4"
G_COULOIR = "curves=all='0/0 0.15/0.03 0.33/0.27 0.50/0.56 0.74/0.84 0.93/0.98 1/1',eq=saturation=1.18,colorbalance=rs=0.02:gs=-0.01:bs=-0.02:rm=0.01:gm=-0.03:bm=0.02:rh=-0.01:gh=-0.02:bh=0.01,vignette=PI/5.4"
G_DEHORS = "curves=all='0/0 0.10/0.07 0.28/0.33 0.50/0.62 0.75/0.87 0.92/0.96 1/1',eq=saturation=1.38:contrast=1.05,colorbalance=rs=0.04:gs=0.005:bs=-0.05:rm=0.035:bm=-0.04:rh=0.015:bh=-0.035,vignette=PI/6.4"
G_GRIS = "curves=all='0/0 0.15/0.06 0.35/0.27 0.55/0.53 0.78/0.80 0.93/0.95 1/1',eq=saturation=1.35:contrast=1.06,colorbalance=rs=0.03:bs=-0.04:rm=0.02:bm=-0.03:bh=-0.02,vignette=PI/5.6"
GRADES = {"0078": G_GRIS, "0079": G_GRIS, "0080": G_GRIS, "0087": G_DEHORS, "0088": G_DEHORS, "0090": G_DEHORS, "0091": G_DEHORS, "0082": G_PORCHE, "0081": G_PORCHE, "0084": G_COULOIR, "0085": G_COULOIR, "0093": G_DEHORS, "0095": G_DEHORS, "0096": G_DEHORS, "0097": G_DEHORS}

def mkedl(ad, takes, grades=None, lead=0.08, tail=0.10):
    os.makedirs(f"{ad}/assets", exist_ok=True); os.makedirs(f"{ad}/renders", exist_ok=True)
    e = {"fps": 30, "segments": [], "grade": G_PORCHE, "grades": dict(GRADES, **(grades or {})), "shots": []}; f = 0
    for i, tk in enumerate(takes):
        n, a, b, txt = tk[:4]; extra = tk[4] if len(tk) > 4 else 0.0
        src = glob.glob(f"Rush/*_{n}_D.MP4")[0]; tin = round(a - lead, 2); fr = round((b + tail + extra - tin) * 30)
        e["segments"].append({"id": f"S{i + 1}", "src": src, "in": tin, "frames": fr, "text": txt})
        e["shots"].append({"f": [f, f + fr], "type": "cam", "zoom": 1.0}); f += fr
    json.dump(e, open(f"{ad}/edl.json", "w"), ensure_ascii=False, indent=1)
    b = [0]
    for s in e["segments"]: b.append(b[-1] + s["frames"])
    print(f"{ad} : {f} images = {f / 30:.2f} s ; bornes des prises :", b)
    return e
