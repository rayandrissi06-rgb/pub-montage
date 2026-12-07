#!/usr/bin/env python3
"""Contrôle du regard : signale les passages d'une pub où Rayan parle la tête tournée (il s'adresse à l'équipe, pas à la caméra).
   Règle de l'utilisateur (2026-10-13) : jamais un moment où le sujet parle sans regarder la caméra.
   usage: gaze.py ads/ad07 [ads/ad08 ...]        ou   gaze.py --rush 0080 28.9 30.7   (une plage d'un rush)
   Mesure : position du nez par rapport au milieu des yeux (détecteur de visage YuNet), en fraction de l'écart entre les yeux.
   Un regard furtif (tête tournée moins d'une seconde pour montrer le chantier) est normal : confirmé par l'utilisateur pour la
   pub 07 (« c'est bien un regard furtif »). Seul un passage d'au moins 1 s tête tournée est signalé.
   ~0 = face caméra ; au-delà de ±0,15 = tête tournée (mesuré : face caméra ±0,05, pub 07 « si vous aussi… » −0,15 à −0,37). Une image toutes les 0,2 s dans chaque plan face caméra."""
import sys, json, glob, subprocess
import cv2, numpy as np
import paths as P

W, H, S = 1728, 3072, 0.5
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (int(W * S), int(H * S)), 0.6, 0.3, 50)
LIM = 0.15


def yaw(src, t):
    w_, h_ = P.dims(src); s_ = S if w_ >= 1500 else 1.0          # copie basse définition (.LRF) : détection en pleine taille
    det.setInputSize((int(w_ * s_), int(h_ * s_)))
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", f"scale={int(w_ * s_)}:{int(h_ * s_)}",
                        "-f", "image2pipe", "-vcodec", "bmp", "-"], capture_output=True, stdin=subprocess.DEVNULL)
    im = cv2.imdecode(np.frombuffer(p.stdout, np.uint8), cv2.IMREAD_COLOR)
    if im is None: return None
    _, f = det.detect(im)
    if f is None: return None
    r = max(f, key=lambda q: q[2] * q[3]); xre, xle, xn = r[4], r[6], r[8]
    d = abs(xle - xre)
    return float((xn - (xre + xle) / 2) / d) if d > 1 else None


def scan(src, a, b, step=0.2):
    return [(round(t, 2), yaw(src, t)) for t in np.arange(a, b, step)]


def runs(vals, lim=LIM, min_len=1.0):
    """-> [(début, fin, pire valeur)] des passages tête tournée d'au moins min_len s"""
    out = []; cur = None
    for t, v in vals:
        bad = v is not None and abs(v) > lim
        if bad and cur is None: cur = [t, t, v]
        elif bad: cur[1] = t; cur[2] = v if abs(v) > abs(cur[2]) else cur[2]
        elif cur is not None: out.append(tuple(cur)); cur = None
    if cur is not None: out.append(tuple(cur))
    return [r for r in out if r[1] - r[0] + 0.2 >= min_len]


if sys.argv[1] == "--rush":
    src = P.rush_file(sys.argv[2])
    for t, v in scan(src, float(sys.argv[3]), float(sys.argv[4])): print(t, None if v is None else round(v, 2))
    sys.exit()

for ad in sys.argv[1:]:
    ad = ad.rstrip("/"); e = json.load(open(f"{ad}/edl.json")); segs = []; f0 = 0
    for s in e["segments"]: segs.append((f0, f0 + s["frames"], s["in"], s.get("src", e.get("source")))); f0 += s["frames"]
    words = json.load(open(f"{ad}/words.json")); bad = []
    for sh in e["shots"]:
        if sh["type"] != "cam": continue
        a, b = sh["f"]
        for s0, s1, tin, src in segs:
            if s0 <= a < s1:
                ra = tin + (a - s0) / 30; rb = tin + (b - s0) / 30
                for x0, x1, v in runs(scan(src, ra, rb)):
                    m0, m1 = x0 - tin + s0 / 30, x1 - tin + s0 / 30
                    said = " ".join(w["w"] for w in words if m0 - 0.1 <= w["s"] <= m1 + 0.1)
                    bad.append(f"  ⚠ {m0:5.2f}-{m1:5.2f} s (rush {P.rush_num(src)} {x0:.1f}-{x1:.1f}) tête tournée ({v:+.2f}) : « {said} »")
                break
    print(f"== {ad} : " + ("Rayan regarde la caméra sur tous les plans face caméra" if not bad else f"{len(bad)} passage(s) à vérifier"))
    for x in bad: print(x)
