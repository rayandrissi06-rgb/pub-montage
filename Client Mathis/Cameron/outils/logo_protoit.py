#!/usr/bin/env python3
"""Logo PRO&TOIT (Cameron, client de Mathis, 14/11) détouré depuis le fichier du client « logo Cameron carré Web_Plan de travail 1.jpg »
   (asset/, copie img/source_logo.jpg) : JPEG 2363×2363, DEUX encres franches (noir + turquoise) sur blanc UNI -> démélange exact
   (chaque pixel = blanc + t·(encre - blanc), encre = noir ou turquoise selon le meilleur résidu ; alpha = t, couleur = l'encre pure :
   aucun liseré blanc, aucune frange). L'intérieur de la maison est du FOND (blanc du fichier) -> transparent ; les 4 carreaux de la
   fenêtre (1 turquoise, 3 noirs) sont du dessin -> gardés. Jamais redessiné.
   Sorties (img/) :
     logo_full_dark.png   tout le logo (maison-marteaux, PRO&TOIT, « Le travail bien fait »), couleurs d'origine : sur fond CLAIR
     logo_full_light.png  idem, noir -> BLANC (turquoise gardé) : sur fond SOMBRE ou photo (comme le logo sur l'utilitaire, inversé)
     logo_mark_dark/light.png   la maison-marteaux seule
     logo_coin_light.png  angle sur les photos : maison + PRO&TOIT (sans le slogan, illisible petit) en blanc + turquoise, ombre douce
   usage (racine) : work/.venv/bin/python -I "Client Mathis/Cameron/outils/logo_protoit.py" """
import os, cv2, numpy as np

D = "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/Client Mathis/Cameron"
img = cv2.imread(f"{D}/img/source_logo.jpg").astype(np.float64)[:, :, ::-1]
W = np.array([255.0, 255, 255])
noir = np.median(img[img.sum(2) < 90], 0)
m = (img[:, :, 1] > img[:, :, 0] + 60) & (img[:, :, 2] > img[:, :, 0] + 50) & (img.sum(2) < 600)
turq = np.median(img[m], 0)
print("noir", noir.round(), "turquoise", turq.round(), "#%02x%02x%02x" % tuple(int(round(c)) for c in turq))


def proj(F):
    v = F - W; t = np.clip(((img - W) @ v) / (v @ v), 0, 1)
    return t, np.linalg.norm(img - (W + t[..., None] * v), axis=2)


tn, rn = proj(noir); tt, rt = proj(turq)
use_t = rt < rn
t = np.where(use_t, tt, tn)
a = np.clip((t - 0.04) / 0.92, 0, 1)            # bruit JPEG du blanc (t ≤ 0,04) -> transparent ; cœur des encres (t ≥ 0,96) -> opaque
a[a < 0.02] = 0
# couleur exacte : l'encre pure (le turquoise reste turquoise même au bord : pas de gris)
ys, xs = np.where(a > 0.05)
print("dessin", xs.min(), xs.max(), ys.min(), ys.max())


def bloc(x0, x1, y0, y1, variante):
    sub = a[y0:y1, x0:x1]; yy, xx = np.where(sub > 0.02); mg = 12
    ya, yb = max(0, yy.min() - mg), yy.max() + mg + 1; xa, xb = max(0, xx.min() - mg), xx.max() + mg + 1
    cn = noir if variante == "dark" else W
    col = np.where(use_t[..., None], turq, cn)[y0:y1, x0:x1]
    return np.dstack([col, sub * 255])[ya:yb, xa:xb]


def ecrire(nom, rgba, larg=None):
    if larg and rgba.shape[1] > larg:
        h = int(round(rgba.shape[0] * larg / rgba.shape[1]))
        # redimension en alpha prémultiplié (sinon halo sombre / clair aux bords)
        pm = rgba.copy(); pm[..., :3] *= pm[..., 3:4] / 255
        pm = cv2.resize(pm, (larg, h), interpolation=cv2.INTER_AREA)
        al = pm[..., 3:4]; pm[..., :3] = np.where(al > 0, pm[..., :3] * 255 / np.maximum(al, 1e-6), 0); rgba = pm
    cv2.imwrite(f"{D}/img/{nom}", rgba[:, :, [2, 1, 0, 3]].clip(0, 255).round().astype(np.uint8))
    print(" ->", nom, rgba.shape[1], "x", rgba.shape[0])


H, Wd = a.shape
# trois parties par FORMES CONNEXES (le slogan passe sous la maison, le marteau turquoise sous « PRO » : pas de coupe en colonnes) :
# slogan = formes qui commencent sous y 1500 ; maison = centre à gauche de x 1100 ; le reste = PRO&TOIT
n, lab, st, cen = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8), connectivity=8)
part = np.zeros(n, int)          # 0 fond, 1 maison, 2 lettres, 3 slogan
for i in range(1, n):
    part[i] = 3 if st[i][1] >= 1500 else (1 if cen[i][0] < 1100 else 2)
P = part[lab]
print("maison", (part == 1).sum(), "formes ; lettres", (part == 2).sum(), "; slogan", (part == 3).sum())
a_tout = a.copy()
def avec(parts):
    a[:] = np.where(np.isin(P, parts), a_tout, 0)
for v in ("dark", "light"):
    avec([1, 2, 3]); ecrire(f"logo_full_{v}.png", bloc(0, Wd, 0, H, v), 1200)
    avec([1]); ecrire(f"logo_mark_{v}.png", bloc(0, Wd, 0, H, v), 700)
avec([1, 2]); coin = bloc(0, Wd, 0, H, "light"); a[:] = a_tout
# ombre douce (noir 55 %, flou 14 px à l'échelle 1200, décalée de 4 px vers le bas) sous le logo blanc
s = 1200 / coin.shape[1]
coin = cv2.resize(coin, (1200, int(round(coin.shape[0] * s))), interpolation=cv2.INTER_AREA)
pad = 40; Hc, Wc = coin.shape[:2]
can = np.zeros((Hc + 2 * pad, Wc + 2 * pad, 4))
sh = np.zeros((Hc + 2 * pad, Wc + 2 * pad)); sh[pad + 6:pad + 6 + Hc, pad:pad + Wc] = coin[..., 3]
sh = cv2.GaussianBlur(sh, (0, 0), 14) * 0.55
ac = np.zeros_like(sh); ac[pad:pad + Hc, pad:pad + Wc] = coin[..., 3] / 255
cc = np.zeros((Hc + 2 * pad, Wc + 2 * pad, 3)); cc[pad:pad + Hc, pad:pad + Wc] = coin[..., :3]
ash = sh / 255
ao = ac + ash * (1 - ac)
can[..., :3] = np.where(ao[..., None] > 0, (cc * ac[..., None]) / np.maximum(ao[..., None], 1e-6), 0)
can[..., 3] = ao * 255
ecrire("logo_coin_light.png", can, 600)
