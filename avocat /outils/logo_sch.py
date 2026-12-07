#!/usr/bin/env python3
"""Logo du cabinet SCH (Maître Sihem Chaib Hidouci) en haute définition, redessiné d'après le seul fichier trouvé en ligne
   (analyse/web/logo_sch.jpg, 239 px, profil Justifit) : cadre fin, « SCH » (S anthracite, CH sable) en DIN, « Avocat » en DIN maigre.
   Police : Barlow (OFL), dessinée d'après le DIN. Proportions relevées sur l'original agrandi ×4 (cadre 726 × 527, capitales SCH
   hautes de 0,40 du cadre, largeur 0,746 ; « Avocat » : capitale 140 / 726, ligne de base 228 sous le cadre).
   Sorties (avocat /img/) : logo_full_{dark,light}.png (cadre + SCH + Avocat), logo_coin_{dark,light}.png (idem, cadre plus épais
   pour le petit logo d'angle), logo_mark_{dark,light}.png (cadre + SCH).
   usage (racine) : work/.venv/bin/python "avocat /outils/logo_sch.py\""""
import os
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); CL = os.path.dirname(HERE)
FR = os.path.join(CL, "fonts", "Barlow-Medium.ttf"); FL = os.path.join(CL, "fonts", "Barlow-Light.ttf")
ANTH, SABLE, CADRE = (74, 74, 75), (200, 169, 127), (128, 128, 130)
VERS = {"dark": dict(s=ANTH, ch=SABLE, cadre=CADRE, av=ANTH),
        "light": dict(s=(255, 255, 255), ch=(214, 186, 146), cadre=(255, 255, 255, 215), av=(255, 255, 255))}


def cap_font(path, cap_px):
    """police dont la hauteur de capitale (mesurée sur « H ») vaut cap_px"""
    f = ImageFont.truetype(path, 200); b = f.getbbox("H"); return ImageFont.truetype(path, round(200 * cap_px / (b[3] - b[1])))


def logo(ver, W=1200, stroke=None, avocat=True, pad=0.03):
    c = VERS[ver]; k = W / 726.0
    fw, fh = 726 * k, 527 * k; sw = stroke or max(2, round(3 * k))
    th = (755 if avocat else 527) * k
    m = round(pad * W)
    im = Image.new("RGBA", (round(fw + 2 * m), round(th + 2 * m)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = m, m
    d.rectangle([x0, y0, x0 + fw, y0 + fh], outline=c["cadre"], width=sw)
    f = cap_font(FR, 210 * k)
    parts = [("S", c["s"]), ("C", c["ch"]), ("H", c["ch"])]
    track = 0.012 * 210 * k                                      # approche serrée, comme l'original
    wid = sum(f.getlength(t) for t, _ in parts) + track * 2
    x = x0 + (fw - wid) / 2; hb = f.getbbox("H"); ytop = y0 + 140 * k - hb[1]                                  # haut des capitales à 140/527 du cadre (original)
    for t, col in parts:
        d.text((x, ytop), t, font=f, fill=col); x += f.getlength(t) + track
    if avocat:
        fa = cap_font(FL, 140 * k); ab = fa.getbbox("Avocat"); aw = fa.getlength("Avocat")
        base = y0 + fh + 228 * k                                 # ligne de base de « Avocat »
        hA = fa.getbbox("A")
        d.text((x0 + (fw - aw) / 2, base - hA[3]), "Avocat", font=fa, fill=c["av"])
    return im


os.makedirs(os.path.join(CL, "img"), exist_ok=True)
for v in VERS:
    logo(v).save(os.path.join(CL, "img", f"logo_full_{v}.png"))
    logo(v, W=600, stroke=9).save(os.path.join(CL, "img", f"logo_coin_{v}.png"))
    logo(v, avocat=False).save(os.path.join(CL, "img", f"logo_mark_{v}.png"))
# planche de contrôle : original agrandi à côté du redessin
o = Image.open(os.path.join(CL, "analyse", "web", "logo_sch.jpg")).convert("RGB").resize((956, 976), Image.LANCZOS)
r = Image.new("RGB", (956, 976), "white"); n = logo("dark", W=726 * 956 / 956 * 1.0, pad=0)
r.paste(n, (100 - 0, 85), n)
sheet = Image.new("RGB", (956 * 2 + 40, 976), "white"); sheet.paste(o, (0, 0)); sheet.paste(r, (956 + 40, 0))
dk = Image.new("RGB", (1200, 900), (31, 31, 34)); L = logo("light", W=700); dk.paste(L, (250, 60), L)
sheet.save(os.path.join(CL, "analyse", "logo_controle.png")); dk.save(os.path.join(CL, "analyse", "logo_controle_sombre.png"))
print("logos -> avocat /img/ ; contrôle -> analyse/logo_controle*.png")
