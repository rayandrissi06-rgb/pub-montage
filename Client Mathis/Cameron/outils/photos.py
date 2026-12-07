#!/usr/bin/env python3
"""Photos de Cameron (PRO&TOIT) : asset/ (zip du client, jamais modifié, HEIC / JPG / PNG) -> asset_num/pNNN.jpg (JPEG, orientation
   EXIF appliquée, 2400 px max) + analyse/planche.txt (n°, fichier d'origine, taille) + planches numérotées analyse/planche_N.jpg.
   Le logo n'est pas numéroté (img/). HEIC lus par sips (macOS), orientation par PIL.exif_transpose.
   usage (racine) : work/.venv/bin/python -I "Client Mathis/Cameron/outils/photos.py" """
import os, subprocess, sys, tempfile
from PIL import Image, ImageOps, ImageDraw, ImageFont

R = "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/Client Mathis/Cameron"
A, N, AN = f"{R}/asset", f"{R}/asset_num", f"{R}/analyse"
os.makedirs(N, exist_ok=True); os.makedirs(AN, exist_ok=True)
fs = sorted(f for f in os.listdir(A) if not f.startswith(".") and "logo" not in f.lower())
rows, thumbs = [], []
with tempfile.TemporaryDirectory() as tmp:
    for i, f in enumerate(fs, 1):
        src, dst = f"{A}/{f}", f"{N}/p{i:03d}.jpg"
        if f.lower().endswith(".heic"):
            t = f"{tmp}/x.jpg"
            subprocess.run(["sips", "-s", "format", "jpeg", src, "--out", t], capture_output=True, check=True)
            im = Image.open(t)
        else:
            im = Image.open(src)
        im = ImageOps.exif_transpose(im).convert("RGB")
        w0, h0 = im.size
        if max(im.size) > 2400:
            im.thumbnail((2400, 2400), Image.LANCZOS)
        im.save(dst, quality=92)
        rows.append(f"{i:03d}\t{f}\tphoto {w0}x{h0}")
        th = im.copy(); th.thumbnail((360, 360)); thumbs.append((i, th))
        print(rows[-1])
open(f"{AN}/planche.txt", "w").write("\n".join(rows) + "\n")
try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 34)
except Exception:
    font = ImageFont.load_default()
C, L, S = 5, 4, 380
for k in range(0, len(thumbs), C * L):
    pl = Image.new("RGB", (C * S, L * S), (30, 30, 30)); d = ImageDraw.Draw(pl)
    for j, (i, th) in enumerate(thumbs[k:k + C * L]):
        x, y = (j % C) * S + (S - th.width) // 2, (j // C) * S + (S - th.height) // 2
        pl.paste(th, (x, y)); d.rectangle([(j % C) * S + 4, (j // C) * S + 4, (j % C) * S + 92, (j // C) * S + 46], fill=(0, 0, 0))
        d.text(((j % C) * S + 10, (j // C) * S + 6), f"{i:03d}", fill=(255, 225, 0), font=font)
    pl.save(f"{AN}/planche_{k // (C * L) + 1}.jpg", quality=88)
print("planches :", (len(thumbs) + C * L - 1) // (C * L))
