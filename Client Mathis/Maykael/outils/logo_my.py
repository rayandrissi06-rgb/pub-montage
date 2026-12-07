#!/usr/bin/env python3
"""Logo M.Y Rénovation, net à toute taille, à partir de la SEULE source disponible : le logo du site du client
   (img/source_logo_site_105px.jpg = artisan-my-renovation.com/wp-content/uploads/2018/07/my-renovation-artisan-78.jpg, 105×125 px).
   Le dessin est fait de formes à bords droits (M noir, Y jaune, filets blancs entre eux) : chaque forme est relevée sur l'original
   agrandi (contours -> polygones), puis tracée en vectoriel. « RÉNOVATION » : la police la plus proche (mesurée lettre à lettre sur
   l'original) calée dans la boîte exacte du texte. Contrôle : le tracé ramené à 105×125 est comparé pixel à pixel à l'original
   (analyse/logo_controle.jpg + écart chiffré).
   Sorties (img/) : logo_full_dark.png (M noir, texte noir : sur fond clair), logo_full_light.png (M blanc, texte blanc : sur fond
   sombre), logo_mark_dark / _light (sans le texte), logo_coin_light.png (marque blanche + jaune, ombre douce : logo d'angle sur vidéo).
   À remplacer par le fichier d'origine si le client l'envoie.
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/outils/logo_my.py\""""
import os, sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(C, "img", "source_logo_site_105px.jpg")
JAUNE = (255, 225, 0)          # #ffe100 : le jaune du site du client (43 occurrences dans sa feuille de style), mesuré ≈ celui du logo
NOIR = (17, 17, 17)
S = 16                         # agrandissement pour relever les contours
K = 24                         # échelle de sortie : 1 px de l'original = 24 px (logo de 2520×3000)

im = cv2.imread(SRC).astype(np.float32)
b, g, r = im[..., 0], im[..., 1], im[..., 2]
H0, W0 = b.shape
print("source", W0, "x", H0, "jaune moyen (RVB) :", [int(v) for v in im[(r > 180) & (g > 180) & (b < 90)].mean(0)[::-1]])
# appartenance douce à chaque couleur (0..1) : jaune = fort en R et V, faible en B ; noir = sombre
lum = (r + g + b) / 3
yel = np.clip((np.minimum(r, g) - b - 60) / 100, 0, 1)
blk = np.clip((150 - lum) / 110, 0, 1) * (1 - yel)
TXT_Y = 110                    # au-dessous : le mot « RÉNOVATION »


def polys(mask, nom, eps=0.75):
    big = cv2.resize(mask, (W0 * S, H0 * S), interpolation=cv2.INTER_CUBIC)
    big[TXT_Y * S:] = 0
    m = (big > 0.5).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = []
    for c in cs:
        if cv2.contourArea(c) < (3 * S) ** 2: continue
        a = cv2.approxPolyDP(c, eps * S, True).reshape(-1, 2).astype(np.float64) / S
        out.append(a)
        print(f"{nom} : {len(a)} sommets", " ".join(f"({x:.1f},{y:.1f})" for x, y in a))
    return out


polys(yel, "jaune"); polys(blk, "noir")     # relevé brut (affiché pour mémoire) : bruité au 1/10 de pixel


def geometrie():
    """Le dessin RÉGULARISÉ (le relevé brut penchait les bas de jambages, 12/11) : deux pentes seulement (±s, en x par y), M et Y
       symétriques autour de l'axe C, filet blanc de largeur constante entre noir et jaune. Paramètres mesurés sur le relevé :
       bords du M Lo / Ro, jambage Li (Ri symétrique), haut T / bas B, épaisseur des diagonales du M wb, filet d (horizontal sur les
       diagonales) = g (sur les verticales) × √(1+s²), jambe du Y verticale à xv = Li + g, bords intérieurs des bras du Y à C ± 20,15,
       bord gauche de la jambe du Y passant par (40,1 ; 47,6)."""
    s, T, B, Lo, Ro, Li, g, wb = 0.716, 1.6, 108.6, 2.1, 101.9, 18.4, 4.1, 19.9
    C = (Lo + Ro) / 2; Ri = Ro - (Li - Lo); d = g * (1 + s * s) ** 0.5; xv = Li + g; yi, xi = 31.85, 72.15
    ys0, xs0 = 47.6, 40.1                                  # un point du bord gauche de la jambe du Y
    YLi_T, YRi_T = C - (C - yi), C + (xi - C)
    y3 = T + (YRi_T - YLi_T) / (2 * s)
    y6 = T + (Ro - d - xv) / s
    y7 = ys0 + (xs0 - xv) / s
    y8 = (xs0 - Lo - d + s * (ys0 + T)) / (2 * s)
    jaune = [(Lo + d, T), (YLi_T, T), (YLi_T + s * (y3 - T), y3), (YRi_T, T), (Ro - d, T), (xv, y6), (xv, y7),
             (Lo + d + s * (y8 - T), y8)]
    q2 = (xs0 - d - Lo + s * (ys0 + T)) / (2 * s)
    q3 = (xs0 - d - Lo + wb + s * (ys0 + T)) / (2 * s)
    q4 = T + (Li - Lo + wb) / s
    gauche = [(Lo, T), (Lo + s * (q2 - T), q2), (Lo - wb + s * (q3 - T), q3), (Li, q4), (Li, B), (Lo, B)]
    r4 = T + (Ro + wb - Ri) / s
    r5 = T + (Ro - Lo + 2 * wb) / (2 * s)
    r6 = T + (Ro - Lo + wb) / (2 * s)
    droite = [(Ro, T), (Ro, B), (Ri, B), (Ri, r4), (Lo - wb + s * (r5 - T), r5), (Lo - wb + s * (r6 - T), r6)]
    for nom, p in (("jaune", jaune), ("noir g", gauche), ("noir d", droite)):
        print(f"{nom} régularisé :", " ".join(f"({x:.1f},{y:.1f})" for x, y in p))
    import numpy as _np
    return [_np.array(jaune)], [_np.array(gauche), _np.array(droite)]


P_Y, P_N = geometrie()


# ---- le mot « RÉNOVATION » : boîte exacte sur l'original, police la plus proche --------------------------------------------------
tb = blk.copy(); tb[:TXT_Y] = 0
ys, xs = np.where(tb > 0.5)
bx0, bx1, by1 = xs.min(), xs.max() + 1, ys.max() + 1
rows = np.where((tb > 0.5).sum(1) > 0)[0]
print("texte : x", bx0, "-", bx1, " y", rows.min(), "-", by1)
FONTS = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Black.ttf",
         "/System/Library/Fonts/Supplemental/Verdana Bold.ttf", "/System/Library/Fonts/Supplemental/Tahoma Bold.ttf",
         ("/System/Library/Fonts/HelveticaNeue.ttc", 1), ("/System/Library/Fonts/Helvetica.ttc", 1),
         ("/System/Library/Fonts/Avenir Next.ttc", 0), "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf"]


def rendre_texte(font, W, H, lettres=1.0):
    """« RÉNOVATION » en noir sur blanc, étiré pour remplir W×H exactement (boîte des pixels encrés)"""
    path, idx = (font, 0) if isinstance(font, str) else font
    f = ImageFont.truetype(path, 400, index=idx)
    t = Image.new("L", (4000, 700), 0); d = ImageDraw.Draw(t); d.text((50, 100), "RÉNOVATION", font=f, fill=255)
    a = np.array(t); yy, xx = np.where(a > 127)
    a = a[yy.min():yy.max() + 1, xx.min():xx.max() + 1]
    rendre_texte.etirement = (W / H) / (a.shape[1] / a.shape[0])
    return cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255


ref = tb[rows.min():by1, bx0:bx1]
best = None
for fo in FONTS:
    try: t = rendre_texte(fo, bx1 - bx0, by1 - rows.min())
    except Exception as e: print("police illisible", fo, e); continue
    err = float(np.abs(t - ref).mean())
    print(f"  {err:.3f}  {fo}")
    if best is None or err < best[0]: best = (err, fo)
rendre_texte(best[1], bx1 - bx0, by1 - rows.min())
print("police retenue :", best[1], f"(écart {best[0]:.3f}, étirement horizontal ×{rendre_texte.etirement:.2f})")


# ---- tracé net -------------------------------------------------------------------------------------------------------------------
def tracer(col_m, col_y, avec_texte=True, marge=0):
    Wo, Ho = W0 * K, (H0 if avec_texte else TXT_Y) * K
    rgba = np.zeros((Ho, Wo, 4), np.uint8)
    for polys_, col in ((P_N, col_m), (P_Y, col_y)):
        lay = np.zeros((Ho, Wo), np.uint8)
        for p in polys_:
            cv2.fillPoly(lay, [np.round(p * K * 16).astype(np.int32)], 255, cv2.LINE_AA, shift=4)
        a = lay.astype(np.float32) / 255
        for c in range(3): rgba[..., c] = np.where(a > 0, col[c], rgba[..., c])
        rgba[..., 3] = np.maximum(rgba[..., 3], lay)
    if avec_texte:
        tw, th = (bx1 - bx0) * K, (by1 - rows.min()) * K
        t = (rendre_texte(best[1], tw, th) * 255).astype(np.uint8)
        y0, x0 = rows.min() * K, bx0 * K
        reg = rgba[y0:y0 + th, x0:x0 + tw]
        for c in range(3): reg[..., c] = np.where(t > 0, col_m[c], reg[..., c])
        reg[..., 3] = np.maximum(reg[..., 3], t)
    ys, xs = np.where(rgba[..., 3] > 0)
    return rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def save(a, nom):
    p = os.path.join(C, "img", nom); Image.fromarray(a, "RGBA").save(p); print("->", p, a.shape[1], "x", a.shape[0]); return p


full_dark = tracer(NOIR, JAUNE); save(full_dark, "logo_full_dark.png")
save(tracer((255, 255, 255), JAUNE), "logo_full_light.png")
save(tracer(NOIR, JAUNE, False), "logo_mark_dark.png")
mark_light = tracer((255, 255, 255), JAUNE, False); save(mark_light, "logo_mark_light.png")

# logo d'angle : marque blanche + jaune, ombre douce (lisible sur ciel comme sur tuiles)
h, w = mark_light.shape[:2]; pad = 60
coin = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.uint8); coin[pad:pad + h, pad:pad + w] = mark_light
sh = cv2.GaussianBlur(coin[..., 3].astype(np.float32), (0, 0), 18) * 0.55
sh = np.roll(sh, (10, 6), (0, 1))
a = coin[..., 3].astype(np.float32) / 255
out = np.zeros_like(coin, np.float32)
for c in range(3): out[..., c] = coin[..., c] * a
alpha = a * 255 + sh * (1 - a)
for c in range(3): out[..., c] = np.where(alpha > 0, out[..., c] * 255 / np.maximum(alpha, 1e-3), 0)
out[..., 3] = alpha
save(np.clip(out, 0, 255).astype(np.uint8), "logo_coin_light.png")

# ---- contrôle : tracé ramené à la taille de l'original, comparé pixel à pixel ---------------------------------------------------
pil = Image.fromarray(tracer(NOIR, JAUNE), "RGBA")
fond = Image.new("RGBA", pil.size, (255, 255, 255, 255)); fond.alpha_composite(pil)
ys_, xs_ = np.where(blk + yel > 0.5)
x0, y0, x1, y1 = xs_.min(), ys_.min(), xs_.max() + 1, ys_.max() + 1
red = np.array(fond.convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS))[..., ::-1].astype(np.float32)
orig = im[y0:y1, x0:x1]
ecart = np.abs(red - orig).mean(2)
print(f"écart moyen tracé / original : {ecart.mean():.1f} niveaux (sur 255) ; pixels à plus de 80 : {(ecart > 80).mean() * 100:.2f} %")
Z = 8
vis = np.hstack([cv2.resize(orig, None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST),
                 cv2.resize(red, None, fx=Z, fy=Z, interpolation=cv2.INTER_NEAREST),
                 cv2.resize(cv2.cvtColor(np.clip(ecart * 3, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR), None, fx=Z, fy=Z,
                            interpolation=cv2.INTER_NEAREST)])
cv2.imwrite(os.path.join(C, "analyse", "logo_controle.jpg"), vis)
print("-> analyse/logo_controle.jpg (original | tracé ramené à 105 px | écart ×3)")
