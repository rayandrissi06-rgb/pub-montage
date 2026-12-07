"""Quantité d'encre visible sur la tablette (pixels sombres hors interface Miro), 30 i/s, et instants où de l'encre apparaît.
   work/.venv/bin/python kit_tab/encre.py <tablette.MP4> <sortie.npy>"""
import sys, subprocess, numpy as np
src, dst = sys.argv[1], sys.argv[2]
W, H = 590, 410                                     # quart de 2360×1640
p = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "videotoolbox", "-i", src, "-vf", f"fps=30,scale={W}:{H}:flags=area,format=gray",
                    "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W)
m = np.ones((H, W), bool)                            # interface Miro (mesurée en 2360×1640, /4) : barres du haut, outils à gauche, zoom en bas à droite
m[:32, :155] = False; m[:32, 400:] = False; m[45:385, :32] = False; m[378:, 465:] = False; m[400:, :] = False; m[:, 583:] = False
ink = (a < 205) & m
np.save(dst, ink.reshape(len(a), -1).sum(axis=1).astype(np.int32))
print(dst, len(a))
