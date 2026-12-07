#!/usr/bin/env python3
"""BT Services n'a fourni AUCUN logo (dossier « asset » = photos et vidéo de chantiers ; rien de trouvé en ligne le 2026-11-05) :
   le nom est posé en typographie sobre (Avenir Next Heavy / Demi Bold), sans emblème inventé -> img/logo_*.png (fond transparent).
   Si le client envoie son logo : le détourer dans img/ sous les mêmes noms (et ajuster theme.json : couleurs, coin, grand_w).
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/outils/nom_typo.py" """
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
    xb, wb = mot("BT", HEAVY, -6)
    xs, ws = mot("SERVICES", DEMI, 26)
    pad, gap = 30, 64
    asc_h = HEAVY.getbbox("BT")
    W = int(pad * 2 + wb + (0 if mark else gap + 12 + gap + ws)); H = int(asc_h[3] - asc_h[1] + pad * 2)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = pad - asc_h[1]
    for ch, x in zip("BT", xb): d.text((pad + x, y0), ch, font=HEAVY, fill=bt)
    if not mark:
        xl = pad + wb + gap
        d.rectangle([xl, pad + 18, xl + 11, H - pad - 18], fill=ligne)                     # filet vertical entre BT et SERVICES
        bs = DEMI.getbbox("SERVICES"); ys = pad + (H - 2 * pad - (bs[3] - bs[1])) / 2 - bs[1]
        for ch, x in zip("SERVICES", xs): d.text((xl + 12 + gap + x, ys), ch, font=DEMI, fill=sv)
    im.save(os.path.join(D, "img", out)); print(out, im.size)


os.makedirs(os.path.join(D, "img"), exist_ok=True)
nom(hexrgb(T["or"]), hexrgb("#ffffff"), hexrgb("#ffffff", 150), "logo_full_light.png")            # sur image / fond sombre
nom(hexrgb(T["orf"]), hexrgb(T["nuit"]), hexrgb(T["nuit"], 110), "logo_full_dark.png")             # sur la toile claire des cartes
nom(hexrgb(T["or"]), None, None, "logo_mark_light.png", mark=True)
nom(hexrgb(T["orf"]), None, None, "logo_mark_dark.png", mark=True)
