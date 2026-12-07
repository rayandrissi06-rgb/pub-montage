#!/usr/bin/env python3
"""Logo TGC (fourni : asset/bruno/file_00000000f78c71f4aa1690a29741ee8a.png, écusson 1024² sur fond blanc) détouré, jamais redessiné
   -> img/logo_full_*.png (tout l'écusson) et img/logo_mark_*.png (le haut : toit + « TGC » + bandeau rouge, sans le téléphone).
   Fond = blanc relié aux bords ; liseré : alpha et couleur « démélangés » du blanc (aucun halo). L'écusson porte son propre fond noir :
   variantes claire et sombre identiques.
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/outils/logo_tgc.py" """
import os, sys, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
# 06/11 soir : source et échelle en option -> écusson RÉNOVATION (outils/logo_renov.py : img/source_logo_renovation.png, 2048², échelle 1)
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, "asset/bruno/file_00000000f78c71f4aa1690a29741ee8a.png")
FX = float(sys.argv[2]) if len(sys.argv) > 2 else 2
img = cv2.imread(SRC if os.path.isabs(SRC) else os.path.join(D, SRC), cv2.IMREAD_COLOR)
if FX != 1: img = cv2.resize(img, None, fx=FX, fy=FX, interpolation=cv2.INTER_LANCZOS4)
f = img.astype(np.float64)
blanc = (f.min(2) > 236).astype(np.uint8)
n, lab = cv2.connectedComponents(blanc, connectivity=4)
bords = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fond = np.isin(lab, list(bords))
# alpha : 0 dans le fond, 1 dans l'écusson ; sur le liseré (3 px autour du fond), démélange du blanc
pres = cv2.dilate(fond.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool) & ~fond
a = np.where(fond, 0.0, 1.0)
w = (255 - f.min(2)) / (255 - 120)          # 120 = le gris le plus clair du bord de l'écusson
a[pres] = np.clip(w[pres], 0, 1)
a = cv2.GaussianBlur(a, (3, 3), 0.6)
a[fond & (cv2.erode(fond.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool))] = 0
col = np.where(a[..., None] > 0.02, (f - (1 - a[..., None]) * 255) / np.maximum(a[..., None], 0.02), 0).clip(0, 255)
rgba = np.dstack([col, a * 255]).round().astype(np.uint8)
ys, xs = np.where(a > 0.05)
def save(name, y0, y1):
    sub = rgba[y0:y1]; yy, xx = np.where(sub[..., 3] > 12); m = 6
    sub = sub[max(0, yy.min() - m):yy.max() + m + 1, max(0, xx.min() - m):xx.max() + m + 1]
    for v in ("dark", "light"): cv2.imwrite(os.path.join(D, "img", f"logo_{name}_{v}.png"), sub)
    print(name, sub.shape[1], "x", sub.shape[0])
save("full", ys.min(), ys.max() + 1)
# le haut : jusqu'au bas du bandeau rouge (dernière ligne à majorité rouge sous « TGC »)
r = (f[..., 2] > 160) & (f[..., 1] < 70) & (f[..., 0] < 70)
rows = np.where(r.sum(1) > 0.45 * (xs.max() - xs.min()))[0]
save("mark", ys.min(), rows.max() + 8)
# couleurs de marque mesurées
for nom, m in (("rouge", r), ("bleu", (f[..., 0] > 150) & (f[..., 2] < 80) & (f[..., 1] < 120)), ("jaune", (f[..., 2] > 200) & (f[..., 1] > 190) & (f[..., 0] < 90)),
               ("noir", (f.max(2) < 45) & ~fond)):
    c = np.median(f[m], 0)[::-1]; print(nom, "#%02x%02x%02x" % tuple(int(x) for x in c), int(m.sum()))
