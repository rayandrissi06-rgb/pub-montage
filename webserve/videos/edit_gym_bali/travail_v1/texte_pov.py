"""Calque du texte « POV » (PNG 1080×1920 transparent) : SF Pro semi-gras, blanc, ombre douce, 2 lignes centrées
   dans la zone sûre (haut du cadre, sous l'en-tête Reels). usage : texte_pov.py sortie.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
LIGNES = ["POV: +200 €/month", "gym in Bali"]
TAILLE, INTERLIGNE, Y_CENTRE = 70, 88, 385   # 385 (et non 470) : ne mord plus sur la tête de Rayan dans les gros plans

font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", TAILLE)
font.set_variation_by_axes([100, 28, 400, 640])   # axes SFNS : largeur, taille optique, grade, graisse (semi-gras)

def dessiner(couleur, decal=(0, 0)):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y0 = Y_CENTRE - INTERLIGNE * len(LIGNES) / 2
    for i, l in enumerate(LIGNES):
        bb = d.textbbox((0, 0), l, font=font)
        x = (W - (bb[2] - bb[0])) / 2 - bb[0] + decal[0]
        y = y0 + i * INTERLIGNE - bb[1] + (INTERLIGNE - (font.getmetrics()[0])) / 2 + decal[1]
        d.text((x, y), l, font=font, fill=couleur)
    return im

ombre = dessiner((0, 0, 0, 150), (0, 3)).filter(ImageFilter.GaussianBlur(7))
contour = dessiner((0, 0, 0, 90)).filter(ImageFilter.GaussianBlur(2))
calque = Image.alpha_composite(Image.alpha_composite(ombre, contour), dessiner((255, 255, 255, 255)))
calque.save(sys.argv[1])
print("calque :", sys.argv[1], "lignes :", LIGNES)
