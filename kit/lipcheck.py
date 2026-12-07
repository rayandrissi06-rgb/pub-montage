#!/usr/bin/env python3
"""Contrôle « qui parle ? » : planche de la bouche de Rayan sur une prise (8 images). Si les lèvres ne bougent pas alors qu'on
   entend une phrase, c'est quelqu'un de l'équipe qui souffle le texte -> ne JAMAIS monter cette prise.
   usage: lipcheck.py <rush_num> <début_s> <fin_s> [sortie.png]     (lancer avec work/.venv/bin/python, puis regarder l'image)"""
import sys, glob, subprocess
sys.path.insert(0, "work"); import facepos
import paths as P
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); out = sys.argv[4] if len(sys.argv) > 4 else f"{P.WORK}/blk/lips_{n}_{a:.0f}.png"
src = P.rush_file(n)
x, y, w, h = facepos.faces_at((a + b) / 2, src)
cw, ch = int(w * 1.4), int(h * 0.85); cx, cy = int(x - cw / 2), int(y - h * 0.05)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-i", src, "-t", str(b - a), "-vf",
                f"fps={8 / (b - a):.3f},crop={cw}:{ch}:{cx}:{cy},scale=220:-2,tile=8x1", "-frames:v", "1", out], check=True)
print("->", out, " (8 images de", a, "à", b, "s : les lèvres doivent bouger)")
