"""Planches étiquetées (temps en s) à partir des images extraites à 2 i/s."""
import glob, sys
from PIL import Image, ImageDraw, ImageFont
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 30)
COL, ROW = 10, 5
for rush in ["IMG_1491", "IMG_1492", "IMG_1493", "IMG_1494", "IMG_1495"]:
    ims = sorted(glob.glob(f"apercus/images/{rush}_*.jpg"))
    for p0 in range(0, len(ims), COL * ROW):
        lot = ims[p0:p0 + COL * ROW]
        W, H = 216, 384
        sheet = Image.new("RGB", (COL * (W + 4), ((len(lot) - 1) // COL + 1) * (H + 4)), "black")
        d = ImageDraw.Draw(sheet)
        for i, p in enumerate(lot):
            k = int(p[-8:-4]); t = (k - 1) * 0.5
            x, y = (i % COL) * (W + 4), (i // COL) * (H + 4)
            sheet.paste(Image.open(p), (x, y))
            d.rectangle([x, y, x + 80, y + 36], fill="black"); d.text((x + 4, y + 2), f"{t:g}", font=font, fill="yellow")
        sheet.save(f"apercus/{rush}_p{p0 // (COL * ROW) + 1}.jpg", quality=80)
        print(rush, p0 // (COL * ROW) + 1, len(lot))
