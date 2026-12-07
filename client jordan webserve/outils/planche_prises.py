"""Planche de contrôle des prises : pour chaque passage demandé, 4 images de la caméra 1 (début, 1/3, 2/3, fin de la parole) avec
   l'orientation de la tête mesurée (yaw : ~0 = face caméra ; < -0,15 ou > 0,15 = tête tournée, il lit son ordinateur).
   usage : work/.venv/bin/python "client jordan webserve/outils/planche_prises.py" <sortie.jpg> g1 g2 …   (numéros de passages)
           ou  …planche_prises.py <sortie.jpg> --plage t0-t1 t0-t1 …"""
import json, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit_jordan"))
import sources as S
from bake import frame, det

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]
if sys.argv[2] == "--plage":
    spans = [(f"{a}", float(a), float(b)) for a, b in (x.split("-") for x in sys.argv[3:])]
else:
    G = {r["g"]: r for r in json.load(open(f"{D}/travail/tr/session_large.json"))}
    spans = []
    for g in map(int, sys.argv[2:]):
        ws = G[g]["words"]; spans.append((str(g), ws[0]["s"], ws[-1]["e"]))


def yaw(im):
    _, f = det.detect(im)
    if f is None: return None
    lm = f[0][4:14].reshape(5, 2); eye = (lm[0] + lm[1]) / 2; d = np.linalg.norm(lm[1] - lm[0])
    return (lm[2][0] - eye[0]) / d


rows = []
for name, a, b in spans:
    tiles = []
    for t in (a + 0.15, a + (b - a) / 3, a + 2 * (b - a) / 3, b - 0.15):
        im = frame(1, t)
        if im is None: im = np.zeros((960, 540, 3), np.uint8)
        y = yaw(im); im = cv2.resize(im[60:780, :], (240, 320))
        col = (0, 255, 0) if y is not None and abs(y) < 0.15 else (0, 0, 255)
        cv2.putText(im, f"{name} {t:.1f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
        cv2.putText(im, f"yaw {y:+.2f}" if y is not None else "pas de visage", (4, 312), cv2.FONT_HERSHEY_SIMPLEX, 0.5, col, 1)
        tiles.append(im)
    rows.append(np.hstack(tiles))
cols = 2; blank = np.zeros_like(rows[0]); rows += [blank] * (-len(rows) % cols)
sheet = np.vstack([np.hstack(rows[k:k + cols]) for k in range(0, len(rows), cols)])
cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 80]); print("->", out)
