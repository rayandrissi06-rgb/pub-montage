#!/usr/bin/env python3
"""Planches numérotées des photos du client (G001… dans l'ordre des noms = ordre des dates) -> analyse/photos/index.json + planche_N.jpg.
   usage (racine) : work/.venv/bin/python gatrenov/outils/planche_photos.py"""
import glob, json, os
from PIL import Image, ImageOps, ImageDraw
D = "gatrenov"
fs = sorted(glob.glob(f"{D}/GhattRenov Assets/*"))
idx = {f"G{i + 1:03d}": f for i, f in enumerate(fs)}
json.dump(idx, open(f"{D}/analyse/photos/index.json", "w"), ensure_ascii=False, indent=1)
TW, TH, cols, rows = 240, 320, 8, 4
tiles = []
for k, f in idx.items():
    im = ImageOps.exif_transpose(Image.open(f)).convert("RGB"); w, h = im.size
    im.thumbnail((TW, TH - 20))
    c = Image.new("RGB", (TW, TH), (30, 30, 30)); c.paste(im, ((TW - im.width) // 2, 0))
    d = ImageDraw.Draw(c); d.text((4, TH - 17), f"{k}  {w}x{h}", fill=(255, 230, 0))
    tiles.append(c)
for p in range(0, len(tiles), cols * rows):
    ch = tiles[p:p + cols * rows]
    g = Image.new("RGB", (TW * cols, TH * ((len(ch) + cols - 1) // cols)), (0, 0, 0))
    for j, t in enumerate(ch): g.paste(t, ((j % cols) * TW, (j // cols) * TH))
    g.save(f"{D}/analyse/photos/planche_{p // (cols * rows) + 1}.jpg", quality=80)
print(len(idx), "photos")
