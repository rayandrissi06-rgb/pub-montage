#!/usr/bin/env python3
"""Logos des clients sans fond, à partir des fichiers fournis (jamais redessinés) -> <client>/img/logo_*.png
   - Maisons de Demain : JPEG 639×202 sur fond blanc (losange jaune bordé de noir + « L », nom en écriture noire). Agrandi ×3
     (Lanczos) puis chaque pixel « démélangé » du blanc vers la couleur de marque la plus proche (noir ou jaune) comme les logos
     Diagonales : bords nets, aucun liseré blanc. Variante claire (sur image ou fond sombre) : le noir devient blanc, le jaune reste.
     logo_full_* = tout le logo ; logo_mark_* = le losange seul.
   - T&T Construction : PNG détouré fourni (bloc noir + « T&T » orange + CONSTRUCTION) : recadré serré ; il porte son propre fond
     noir, donc une seule variante (claire = sombre).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/outils/logos_clients.py" """
import os, cv2, numpy as np
R = "client Rayan"
# ---------- Maisons de Demain ----------
D = f"{R}/Maison de demain "; os.makedirs(f"{D}/img", exist_ok=True)
img = cv2.imread(f"{D}/Les Maisons De Demain Assets/logo-les-maisons-de-demain.jpg")
img = cv2.resize(img, None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4).astype(np.float64)[:, :, ::-1].clip(0, 255)
W = np.array([255.0, 255, 255])
ink = np.median(img[img.sum(2) < 120], 0)
y = img[(img[:, :, 0] > 200) & (img[:, :, 1] > 150) & (img[:, :, 2] < 90)]; jaune = np.median(y, 0)
print("noir", ink.round(), "jaune", jaune.round())
def proj(F):
    v = F - W; t = np.clip(((img - W) @ v) / (v @ v), 0, 1)
    return t, np.linalg.norm(img - (W + t[..., None] * v), axis=2)
tn, rn = proj(ink); tj, rj = proj(jaune); use_j = rj < rn
a = np.clip((np.where(use_j, tj, tn) - 0.05) / 0.9, 0, 1)
ys, xs = np.where(a > 0.05)
def save(name, x0, x1):
    sub = a[:, x0:x1]; yy, xx = np.where(sub > 0.05); m = 10
    ya, yb = max(0, yy.min() - m), min(a.shape[0], yy.max() + m + 1); xa, xb = max(0, xx.min() - m), min(sub.shape[1], xx.max() + m + 1)
    for variant, cn in (("dark", ink), ("light", W)):
        col = np.where(use_j[..., None], jaune, cn)[:, x0:x1]
        rgba = np.dstack([col, sub * 255])[ya:yb, xa:xb]
        cv2.imwrite(f"{D}/img/logo_{name}_{variant}.png", rgba[:, :, [2, 1, 0, 3]].round().astype(np.uint8))
    print(" ->", f"{D}/img/logo_{name}_*.png", (xb - xa, yb - ya))
save("full", xs.min(), xs.max() + 1)
# le losange seul : la première colonne vide (alpha nul) après le losange
col = (a > 0.05).any(0); x = xs.min()
while x < a.shape[1] and col[x]: x += 1
save("mark", xs.min(), x)
# ---------- T&T ----------
T = f"{R}/T&T"; os.makedirs(f"{T}/img", exist_ok=True)
im = cv2.imread(f"{T}/T&T Assets/PHOTO T&T/T&T logo courrier et mail.png", cv2.IMREAD_UNCHANGED)
yy, xx = np.where(im[:, :, 3] > 10); im = im[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
im = cv2.resize(im, (int(im.shape[1] * 900 / im.shape[0]), 900), interpolation=cv2.INTER_AREA)
for n in ("full", "mark"):
    for v in ("dark", "light"): cv2.imwrite(f"{T}/img/logo_{n}_{v}.png", im)
print(" ->", f"{T}/img/logo_*.png", im.shape[1::-1])
