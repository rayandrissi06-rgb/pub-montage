#!/usr/bin/env python3
"""Logos Diagonales sans fond, à partir des JPEG fournis (fond blanc) : chaque pixel est « démélangé » du blanc vers la couleur de
   marque la plus proche (bleu nuit ou or), alpha = part de cette couleur -> bords nets, aucun liseré blanc. Le dessin n'est jamais
   retouché. Version claire (fond sombre) : même alpha, le bleu nuit devient blanc, l'or reste or.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /outils/logos.py" """
import cv2, numpy as np
D = "client Rayan/diag renov "
SRC = {"full": f"{D}/logo/WhatsApp Image 2026-10-19 at 08.51.00.jpeg",          # D + Diagonales + Rénovation intérieure (bleu nuit)
       "d": f"{D}/logo/WhatsApp Image 2026-10-19 at 08.51.01 (2).jpeg"}        # le D seul (bleu nuit)
for name, p in SRC.items():
    img = cv2.imread(p).astype(np.float64)[:, :, ::-1]                         # RVB
    W = np.array([255.0, 255, 255])
    ink = img[(img.sum(2) < 200)]; navy = np.median(ink, 0) if len(ink) else np.array([27, 35, 64])
    g = img[(img[:, :, 0] > 150) & (img[:, :, 2] < 130) & (img[:, :, 0] - img[:, :, 2] > 60)]; gold = np.median(g, 0)
    print(name, "bleu", navy.round(), "or", gold.round())
    out = {}
    d_n = np.linalg.norm(img - navy, axis=2); d_g = np.linalg.norm(img - gold, axis=2)
    # couleur de premier plan : celle dont la droite blanc->couleur passe le plus près du pixel
    def proj(F):
        v = F - W; t = ((img - W) @ v) / (v @ v); t = np.clip(t, 0, 1)
        res = np.linalg.norm(img - (W + t[..., None] * v), axis=2); return t, res
    tn, rn = proj(navy); tg, rg = proj(gold)
    use_g = rg < rn
    a = np.where(use_g, tg, tn); a = np.clip((a - 0.04) / 0.92, 0, 1)
    # recadrage serré
    ys, xs = np.where(a > 0.05); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    m = 12; y0, x0 = max(0, y0 - m), max(0, x0 - m); y1, x1 = min(a.shape[0], y1 + m), min(a.shape[1], x1 + m)
    for variant, cn in (("navy", navy), ("light", np.array([255.0, 255, 255]))):
        col = np.where(use_g[..., None], gold, cn)
        rgba = np.dstack([col, a * 255])[y0:y1, x0:x1]
        cv2.imwrite(f"{D}/kit_diag/img/logo_{name}_{variant}.png", rgba[:, :, [2, 1, 0, 3]].round().astype(np.uint8))
    print(" ->", f"logo_{name}_*.png", (x1 - x0, y1 - y0))
