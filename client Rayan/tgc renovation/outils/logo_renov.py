#!/usr/bin/env python3
"""Écusson TGC « version RÉNOVATION » (demande de l'utilisateur, 06/11 soir) : deux corps de métier, deux logos et deux numéros.
   - TOITURE (TGC JF Toiture) : l'écusson d'origine tel quel (« CHARPENTE · COUVERTURE · FAÇADE », Tel 06 83 75 69 07).
   - RÉNOVATION (TGC Rénovation) : même écusson, bandeau rouge « RÉNOVATION • EXTENSION • SURÉLÉVATION » et « Tel: 06 15 30 70 65 ».
   Seuls le texte du bandeau et le numéro sont refaits. Fond : chaque ligne du bandeau / de la plaque est refaite par un ajustement
   robuste (polynôme en x) de ses pixels propres -> le dégradé et le reflet d'origine restent, aucun fantôme de l'ancien texte.
   Texte : Open Sans (variable, OFL, fonts/) calé sur les mesures de l'original (écusson 1024²) :
     bandeau : capitales 38 px (y 534-572), Condensed Bold, points ronds de 9 px à 10 px des mots (un peu plus serré que l'original : 3 mots plus longs), centré sur x 513 ;
     numéro : chiffres 50 px, ExtraBold, 5 px dans une paire, 20 px entre les groupes, ligne de base en arc (821 au centre x 507,
     relevée de 1,09e-4·dx² : 6 px aux bouts, comme l'original).
   Travail en 2048² ; le détourage suit (logo_tgc.py).
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/outils/logo_renov.py"
   -> img/source_logo_renovation.png (2048², fond blanc), puis logo_tgc.py img/source_logo_renovation.png 1"""
import os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONT = os.path.join(D, "fonts", "OpenSans-var.ttf")
MOTS = ["RÉNOVATION", "EXTENSION", "SURÉLÉVATION"]
TEL = ["Tel:", "06", "15", "30", "70", "65"]
K = 2

img = cv2.resize(cv2.imread(os.path.join(D, "asset/bruno/file_00000000f78c71f4aa1690a29741ee8a.png")), None, fx=K, fy=K,
                 interpolation=cv2.INTER_LANCZOS4).astype(np.float64)

def refaire(y0, y1, x0, x1, propre, plume=8, deg=4):
    """remplace la zone par, ligne par ligne, un polynôme en x ajusté sur les pixels « propres » (hors texte) ; bords fondus"""
    y0, y1, x0, x1 = (v * K for v in (y0, y1, x0, x1))
    z = img[y0:y1, x0:x1]; ok = propre(z)
    ok &= ~cv2.dilate((~ok).astype(np.uint8), np.ones((4 * K + 1, 4 * K + 1), np.uint8)).astype(bool)
    xs = np.arange(x1 - x0) / (x1 - x0); fit = np.empty_like(z); prev = None
    for r in range(y1 - y0):
        m = ok[r]
        if m.sum() > 40:
            prev = [np.polyval(np.polyfit(xs[m], z[r, m, c], deg), xs) for c in range(3)]
        fit[r] = np.stack(prev, 1) if prev is not None else z[r]
    a = np.minimum(1, np.minimum(np.arange(x1 - x0), np.arange(x1 - x0)[::-1]) / (plume * K))[None, :, None]
    img[y0:y1, x0:x1] = fit * a + z * (1 - a)

refaire(527, 584, 136, 888, lambda z: (z[..., 2] > 100) & (z[..., 2] - z[..., 1] > 70) & (z[..., 2] - z[..., 0] > 70))   # bandeau rouge
refaire(761, 823, 214, 802, lambda z: z.max(2) < 30, plume=6, deg=2)                                                 # plaque noire

pil = Image.fromarray(cv2.cvtColor(img.clip(0, 255).astype(np.uint8), cv2.COLOR_BGR2RGB)).convert("RGBA")

def police(px, wght, wdth):
    f = ImageFont.truetype(FONT, round(px)); f.set_variation_by_axes([wght, wdth]); return f

def haut(f, g):
    b = f.getbbox(g); return b[3] - b[1]

def calque(items, cx, base, ombre, arc=0.0):
    """items : [(texte | ('point', diamètre), police, espace_avant)] posés sur une ligne de base, centrés sur cx (px 1024),
       ligne de base courbée (arc : relèvement en px par px² d'écart au centre), ombre douce dessous"""
    W = sum(e * K + (f.getlength(t) if isinstance(t, str) else t[1] * K) for t, f, e in items)
    L = Image.new("RGBA", pil.size, (0, 0, 0, 0)); O = Image.new("RGBA", pil.size, (0, 0, 0, 0))
    dl, do = ImageDraw.Draw(L), ImageDraw.Draw(O); x = cx * K - W / 2
    for t, f, e in items:
        x += e * K
        if isinstance(t, str):
            y = base * K - f.getmetrics()[0]
            do.text((x + ombre[0] * K, y + ombre[1] * K), t, font=f, fill=ombre[2]); dl.text((x, y), t, font=f, fill=(255, 255, 255, 255))
            x += f.getlength(t)
        else:
            d = t[1] * K; yc = (base - t[2]) * K
            for dd, off, col in ((do, ombre[:2], ombre[2]), (dl, (0, 0), (255, 255, 255, 255))):
                dd.ellipse((x + off[0] * K, yc - d / 2 + off[1] * K, x + d + off[0] * K, yc + d / 2 + off[1] * K), fill=col)
            x += d
    O = O.filter(ImageFilter.GaussianBlur(ombre[3] * K))
    out = Image.alpha_composite(O, L)
    if arc:
        a = np.array(out); h, w = a.shape[:2]; X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        Y = Y + (arc * ((X / K - cx) ** 2) * K).astype(np.float32)                 # les bouts remontent
        out = Image.fromarray(cv2.remap(a, X, Y, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)))
    pil.alpha_composite(out); return W / K

# bandeau : Open Sans Condensed Bold, capitales 38 px ; points ronds 10 px, à 13 px des mots ; largeur max 700 px (original : 698)
fb = police(200 * 38 * K / haut(police(200, 700, 75), "H"), 700, 75)
def items_bandeau(f, k=1.0):
    it = []
    for i, m in enumerate(MOTS):
        if i: it.append((("point", 9 * k, 18 * k), f, 10 * k))
        it.append((m, f, 10 * k if i else 0))
    return it
larg = sum(e * K + (f.getlength(t) if isinstance(t, str) else t[1] * K) for t, f, e in items_bandeau(fb)) / K
k = min(1.0, 700 / larg)
if k < 1: fb = police(200 * 38 * k * K / haut(police(200, 700, 75), "H"), 700, 75)
wb = calque(items_bandeau(fb, k), 513, 572 - (1 - k) * 19, (0, 1.5, (60, 0, 0, 190), 1.2))
# numéro : Open Sans ExtraBold, chiffres 50 px ; 20 px entre les groupes (19 après « Tel: ») ; arc de l'original
for wd in range(100, 74, -1):                                                # axe de largeur : la largeur de l'original (565 px)
    ft = police(200 * 50 * K / haut(police(200, 800, wd), "0"), 800, wd)
    if sum(ft.getlength(g) for g in TEL) / K + 19 + 4 * 20 <= 565: break
wt = calque([(g, ft, (0 if i == 0 else 19 if i == 1 else 20)) for i, g in enumerate(TEL)], 507, 821, (0, 1.5, (0, 0, 0, 200), 1.2),
            arc=1.09e-4)
out = os.path.join(D, "img", "source_logo_renovation.png")
pil.convert("RGB").save(out)
print(f"bandeau {wb:.0f} px (échelle {k:.3f}), numéro {wt:.0f} px (original 565) -> {out}")
