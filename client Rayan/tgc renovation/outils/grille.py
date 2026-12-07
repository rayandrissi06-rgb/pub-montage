#!/usr/bin/env python3
"""Grille de photos en grand (repérage) : usage grille.py <sortie.jpg> <cols> <num ou nom>… (numéros de analyse/planche_bruno.txt)."""
import os, sys, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "asset", "bruno")
noms = {int(l.split("\t")[0]): l.split("\t")[1] for l in open(os.path.join(HERE, "..", "analyse", "planche_bruno.txt"))}
out, cols, items = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
W, H = 640, 640; cells = []
for it in items:
    n = int(it) if it.isdigit() else None; f = noms[n] if n else it
    im = cv2.imread(os.path.join(D, f)); cell = np.full((H + 30, W, 3), 25, np.uint8)
    s = min(W / im.shape[1], H / im.shape[0]); im = cv2.resize(im, (int(im.shape[1] * s), int(im.shape[0] * s)), interpolation=cv2.INTER_AREA)
    y, x = (H - im.shape[0]) // 2, (W - im.shape[1]) // 2; cell[y:y + im.shape[0], x:x + im.shape[1]] = im
    cv2.putText(cell, f"{n or ''} {f[:38]}", (6, H + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA); cells.append(cell)
while len(cells) % cols: cells.append(np.full_like(cells[0], 0))
rows = [np.hstack(cells[i:i + cols]) for i in range(0, len(cells), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out)
