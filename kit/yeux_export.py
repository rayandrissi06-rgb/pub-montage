#!/usr/bin/env python3
"""Hauteur des yeux et têtes coupées, plan par plan, sur le fichier EXPORTÉ (TOUS LES PROJETS, 08/11 : « ses yeux doivent être à peu
   près au premier tiers du haut ; là ils sont trop hauts des fois et ça coupe sa tête » ; v12 : plan aux têtes coupées).
   Pour chaque plan de edl["shots"] (ou toutes les N s sans edl), 3 images (25 / 50 / 75 % du plan) : visage le plus grand (YuNet),
   cadre = zone non noire qui contient le visage (bande webserve, bande caméra de l'écran partagé, plein écran…).
   Signale : yeux au-dessus de 27 % du cadre (trop haut) ou sous 45 % (trop bas), haut de la tête (≈ haut du visage − 45 % de sa
   hauteur, cheveux) au-dessus du cadre = TÊTE COUPÉE ; « pas de visage » sur un plan de coupe = à regarder (de dos, ou tête hors cadre).
   usage (racine) : work/.venv/bin/python kit/yeux_export.py <export.mp4> [<dossier vidéo>] [--pas 2] [--cadre 555 1364]
   (--cadre : la bande à position fixe, webserve 555-1364 ; sinon cherchée autour du visage — se trompe si le haut du décor est noir)"""
import json, os, subprocess, sys
import cv2, numpy as np
a = sys.argv[1:]; pas = 2.0; cadre = None
if "--pas" in a: i = a.index("--pas"); pas = float(a[i + 1]); del a[i:i + 2]
if "--cadre" in a: i = a.index("--cadre"); cadre = (int(a[i + 1]), int(a[i + 2])); del a[i:i + 3]   # bande fixe (webserve : 555 1364)
src = a[0]; vid = a[1] if len(a) > 1 else None
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)


def frame(t):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "bmp", "-"],
                       capture_output=True, stdin=subprocess.DEVNULL)
    return cv2.imdecode(np.frombuffer(p.stdout, np.uint8), cv2.IMREAD_COLOR)


def mesure(t):
    im = frame(t)
    if im is None: return None
    H, W = im.shape[:2]; s = 0.5; sm = cv2.resize(im, (int(W * s), int(H * s))); det.setInputSize((sm.shape[1], sm.shape[0]))
    _, f = det.detect(sm)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY); claire = (g > 24).mean(axis=1) > 0.15      # ligne « image » (pas le noir, ni un mot seul)
    if f is None: return {"t": t, "visage": False}
    r = max(f, key=lambda q: q[2] * q[3]) / s
    x, y, w, h = r[:4]; ey = (r[5] + r[7]) / 2; cy = int(min(H - 1, max(0, y + h / 2)))
    if cadre and cadre[0] <= cy <= cadre[1]: top, bot = cadre
    else:
        top = cy
        while top > 0 and claire[top - 1]: top -= 1
        bot = cy
        while bot < H - 1 and claire[bot + 1]: bot += 1
    fh = bot - top + 1
    return {"t": t, "visage": True, "yeux": (ey - top) / fh, "tete": (y - 0.45 * h - top) / fh, "cadre": (top, bot), "larg": w / W}


shots = []
if vid:
    e = json.load(open(f"{vid}/edl.json"))
    for k, sh in enumerate(e.get("shots", [])):
        a0, b0 = sh["f"][0] / 30, sh["f"][1] / 30
        shots.append((k, a0, b0, sh.get("type"), sh.get("src") or ""))
else:
    t = 0.0
    while t < dur: shots.append((len(shots), t, min(dur, t + pas), "?", "")); t += pas
print(f"== {os.path.basename(src)} ({dur:.1f} s)")
nb = 0
for k, a0, b0, typ, s_ in shots:
    if b0 - a0 < 0.3 or a0 > dur: continue
    ms = [mesure(a0 + (b0 - a0) * q) for q in (0.25, 0.5, 0.75)]
    ms = [m for m in ms if m]
    vis = [m for m in ms if m["visage"]]
    alerte = []
    if not vis: alerte.append("pas de visage (de dos ? tête hors cadre ?) — REGARDER")
    else:
        ys = [m["yeux"] for m in vis]; ts = [m["tete"] for m in vis]
        if min(ts) < -0.02: alerte.append(f"TÊTE COUPÉE (haut de tête {min(ts) * 100:+.0f} %)")
        if min(ys) < 0.27: alerte.append(f"yeux TROP HAUT ({min(ys) * 100:.0f} %)")
        if max(ys) > 0.45: alerte.append(f"yeux trop bas ({max(ys) * 100:.0f} %)")
    yy = " ".join(f"{m['yeux'] * 100:3.0f}%" if m["visage"] else "  — " for m in ms)
    flag = ("  <-- " + " ; ".join(alerte)) if alerte else ""
    if alerte: nb += 1
    print(f"plan {k:02d} {a0:6.2f}-{b0:6.2f} {typ:5s} {s_[:14]:14s} yeux {yy}{flag}")
print(f"-> {nb} plan(s) à revoir")
