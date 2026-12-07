#!/usr/bin/env python3
"""Planche en grand de quelques photos / images de vidéos du client (asset_num/) pour les regarder de près.
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/outils/loupe.py" <sortie.jpg> p021 p042 v203@33.5 … [--w 640] [--cols 3]"""
import os, sys, subprocess, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "asset_num")
args = sys.argv[1:]; out = args.pop(0)
W = int(args[args.index("--w") + 1]) if "--w" in args else 640
COLS = int(args[args.index("--cols") + 1]) if "--cols" in args else 3
items = [a for k, a in enumerate(args) if not a.startswith("--") and (k == 0 or args[k - 1] not in ("--w", "--cols"))]
cells = []
for it in items:
    name, _, t = it.partition("@")
    if name.startswith("v"):
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", t or "1", "-i", os.path.join(D, name + ".mp4"), "-frames:v", "1",
                            "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
    else:
        im = cv2.imread(os.path.join(D, name + ".jpg"), cv2.IMREAD_COLOR)
    s = W / im.shape[1]; im = cv2.resize(im, (W, int(im.shape[0] * s)), interpolation=cv2.INTER_AREA)
    cv2.rectangle(im, (0, 0), (220, 40), (0, 0, 0), -1)
    cv2.putText(im, it, (6, 29), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2, cv2.LINE_AA)
    cells.append(im)
Hm = max(c.shape[0] for c in cells)
cells = [np.vstack([c, np.full((Hm - c.shape[0], W, 3), 25, np.uint8)]) for c in cells]
cells += [np.full((Hm, W, 3), 25, np.uint8)] * ((-len(cells)) % COLS)
rows = [np.hstack(cells[i:i + COLS]) for i in range(0, len(cells), COLS)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out)
