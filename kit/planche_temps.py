#!/usr/bin/env python3
"""Planche d'images horodatées d'une vidéo (TOUS LES PROJETS, 08/11) : pour REGARDER un passage image par image — moments où le
   présentateur lit son texte (yeux qui partent, il se penche vers la caméra), hauteur des yeux, têtes coupées.
   Ligne du haut de chaque vignette : temps de la vidéo ; ligne rouge = premier tiers de la zone recadrée (les yeux doivent être dessus).
   usage (racine) : work/.venv/bin/python kit/planche_temps.py <vidéo> <t0> <t1> <pas_s> <sortie.jpg> [--crop x y w h] [--cols 6] [--larg 270]
   (bande webserve : --crop 0 555 1080 810)"""
import sys, subprocess
import cv2, numpy as np
a = sys.argv[1:]
def opt(name, n, default):
    if name in a:
        i = a.index(name); v = a[i + 1:i + 1 + n]; del a[i:i + 1 + n]; return v
    return default
crop = opt("--crop", 4, None); cols = int(opt("--cols", 1, ["6"])[0]); larg = int(opt("--larg", 1, ["270"])[0])
src, t0, t1, pas, out = a[0], float(a[1]), float(a[2]), float(a[3]), a[4]
vf = (f"crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}," if crop else "") + f"scale={larg}:-2"
tiles, t = [], t0
while t <= t1 + 1e-6:
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf", vf, "-f", "image2pipe", "-vcodec", "bmp", "-"],
                       capture_output=True, stdin=subprocess.DEVNULL)
    im = cv2.imdecode(np.frombuffer(p.stdout, np.uint8), cv2.IMREAD_COLOR)
    if im is None: break
    h = im.shape[0]; cv2.line(im, (0, h // 3), (im.shape[1], h // 3), (0, 0, 255), 1)
    cv2.rectangle(im, (0, 0), (78, 20), (0, 0, 0), -1); cv2.putText(im, f"{t:6.2f}", (2, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
    tiles.append(im); t += pas
if not tiles: sys.exit("aucune image")
h, w = tiles[0].shape[:2]
while len(tiles) % cols: tiles.append(np.zeros((h, w, 3), np.uint8))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out, len(rows), "lignes")
