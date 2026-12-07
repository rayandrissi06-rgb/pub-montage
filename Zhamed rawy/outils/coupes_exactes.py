"""Coupes franches d'une vidéo, mesurées image par image (écart moyen entre deux images > seuil), et plans qui en résultent.
   usage : ../work/.venv/bin/python outils/coupes_exactes.py <vidéo> [seuil=28]  -> « début-fin (durée) » de chaque plan"""
import subprocess, sys, numpy as np
f = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 28
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=30,scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(r.stdout, np.uint8).reshape(-1, 160, 90).astype(float)
d = np.abs(np.diff(a, axis=0)).mean((1, 2))
cuts = [0.0] + [round((k + 1) / 30, 3) for k, x in enumerate(d) if x > thr] + [round(len(a) / 30, 3)]
print(" ".join(f"{x:.2f}-{y:.2f}({y - x:.1f})" for x, y in zip(cuts, cuts[1:]) if y - x > 0.2))
