#!/usr/bin/env python3
"""Planches légendées de la sélection photo du site (scripts/media.sources.mjs) -> analyse/photos/index.json + planches.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /outils/planche_photos.py" """
import re, os, json, cv2, numpy as np
D = "client Rayan/diag renov "
SITE = "../Diagonal renovation site web /site/scripts/media.sources.mjs"
src = open(SITE).read()
consts = dict(re.findall(r'const (\w+) = "([^"]*)";', src))
A3 = f"{D}/Diagonale Rénovation Assets 3/"
out = {}
for k, v in re.findall(r'"([a-z0-9-]+)":\s*([^,\n]+),', src):
    v = v.strip()
    m = re.match(r'`\$\{(\w+)\}([^`]*)`', v)
    p = consts[m.group(1)] + m.group(2) if m else v.strip('"')
    if p.startswith("zip:"): path = f"{D}/travail/augustins_zip/" + p[4:]
    else: path = A3 + p
    if not os.path.exists(path): print("absent :", k, path); continue
    out[k] = path
os.makedirs(f"{D}/analyse/photos", exist_ok=True)
json.dump(out, open(f"{D}/analyse/photos/index.json", "w"), ensure_ascii=False, indent=1)
keys = list(out); tiles = []
for k in keys:
    img = cv2.imread(out[k]); h, w = img.shape[:2]
    t = cv2.resize(img, (300, int(300 * h / w)) if w >= h else (int(300 * w / h), 300))
    c = np.full((330, 300, 3), 40, np.uint8); y0 = (300 - t.shape[0]) // 2; x0 = (300 - t.shape[1]) // 2
    c[y0:y0 + t.shape[0], x0:x0 + t.shape[1]] = t
    cv2.putText(c, f"{k[:26]}", (4, 322), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.putText(c, f"{w}x{h}", (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1, cv2.LINE_AA)
    tiles.append(c)
cols, rows = 8, 5
for p in range(0, len(tiles), cols * rows):
    ch = tiles[p:p + cols * rows]
    while len(ch) % cols: ch.append(np.zeros((330, 300, 3), np.uint8))
    g = np.vstack([np.hstack(ch[r:r + cols]) for r in range(0, len(ch), cols)])
    cv2.imwrite(f"{D}/analyse/photos/planche_{p // (cols * rows) + 1}.jpg", g, [cv2.IMWRITE_JPEG_QUALITY, 82])
print(len(out), "photos")
