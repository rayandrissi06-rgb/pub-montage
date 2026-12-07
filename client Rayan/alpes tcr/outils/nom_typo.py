#!/usr/bin/env python3
"""Alpes TCR n'a fourni AUCUN logo (assets = photos, vidéos, captures ; rien en ligne le 06/11, seulement une fiche d'annuaire) :
   le nom est posé en typographie sobre (Avenir Next Heavy / Demi Bold), sans emblème inventé -> img/logo_*.png (fond transparent).
   Si le client envoie son logo : le détourer dans img/ sous les mêmes noms (et ajuster theme.json : couleurs, coin, grand_w).
   usage (racine) : work/.venv/bin/python "client Rayan/alpes tcr/outils/nom_typo.py" """
import os, json
from PIL import Image, ImageDraw, ImageFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
T = json.load(open(os.path.join(D, "theme.json")))["couleurs"]
AV = "/System/Library/Fonts/Avenir Next.ttc"
HEAVY, DEMI = ImageFont.truetype(AV, 300, index=8), ImageFont.truetype(AV, 150, index=2)
hexrgb = lambda h, a=255: tuple(int(h.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def mot(txt, font, track):
    """largeur d'un mot avec interlettrage (en px) ; renvoie les positions des lettres"""
    xs, x = [], 0
    for ch in txt:
        xs.append(x); x += font.getlength(ch) + track
    return xs, x - track


def nom(bt, sv, ligne, out, mark=False):
    xb, wb = mot("ALPES", HEAVY, 2)
    xs, ws = mot("TCR", DEMI, 30)
    pad, gap = 30, 64
    asc_h = HEAVY.getbbox("ALPES")
    W = int(pad * 2 + wb + (0 if mark else gap + 12 + gap + ws)); H = int(asc_h[3] - asc_h[1] + pad * 2)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = pad - asc_h[1]
    for ch, x in zip("ALPES", xb): d.text((pad + x, y0), ch, font=HEAVY, fill=bt)
    if not mark:
        xl = pad + wb + gap
        d.rectangle([xl, pad + 18, xl + 11, H - pad - 18], fill=ligne)                     # filet vertical entre ALPES et TCR
        bs = DEMI.getbbox("TCR"); ys = pad + (H - 2 * pad - (bs[3] - bs[1])) / 2 - bs[1]
        for ch, x in zip("TCR", xs): d.text((xl + 12 + gap + x, ys), ch, font=DEMI, fill=sv)
    im.save(os.path.join(D, "img", out)); print(out, im.size)


os.makedirs(os.path.join(D, "img"), exist_ok=True)
nom(hexrgb(T["or"]), hexrgb("#ffffff"), hexrgb("#ffffff", 150), "logo_full_light.png")            # sur image / fond sombre
nom(hexrgb(T["orf"]), hexrgb(T["nuit"]), hexrgb(T["nuit"], 110), "logo_full_dark.png")             # sur la toile claire des cartes
nom(hexrgb(T["or"]), None, None, "logo_mark_light.png", mark=True)
nom(hexrgb(T["orf"]), None, None, "logo_mark_dark.png", mark=True)


# nom d'ANGLE (06/11) : « ALPES » bleu sur ciel / façades claires = illisible (instantanés de la pub 03) -> blanc + « TCR » bleu pâle,
# ombre douce pour se détacher de n'importe quelle image
from PIL import ImageFilter
def coin(out):
    nom(hexrgb("#ffffff"), hexrgb(T["orpale"]), hexrgb("#ffffff", 170), "_coin_tmp.png")
    p = os.path.join(D, "img", "_coin_tmp.png"); im = Image.open(p).convert("RGBA"); os.remove(p)
    pad = 24; W2, H2 = im.size[0] + pad * 2, im.size[1] + pad * 2
    a = Image.new("L", (W2, H2), 0); a.paste(im.split()[3], (pad, pad + 4))
    sh = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.55)))
    sh.alpha_composite(im, (pad, pad)); sh.save(os.path.join(D, "img", out)); print(out, sh.size)
coin("logo_coin_light.png")
