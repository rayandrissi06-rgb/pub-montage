"""Luminosité pour synchroniser à l'image près.
   tablette : luminosité moyenne de l'écran (30 i/s) ; caméra : grille 48×27 de luminosités (30 i/s).
   work/.venv/bin/python kit_tab/lum.py <fichier> <sortie.npy>"""
import sys, subprocess, numpy as np
src, dst = sys.argv[1], sys.argv[2]
if "Screen" in src:
    W, H = 59, 41          # écran paysage décodé 2360×1640
else:
    W, H = 48, 27
vf = "fps=30,scale=%d:%d:flags=area,format=gray" % (W, H)
p = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "videotoolbox", "-i", src, "-vf", vf, "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W)
np.save(dst, a)
print(dst, a.shape)
