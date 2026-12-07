"""Signaux d'activité pour synchroniser la caméra (DJI) et l'enregistrement d'écran de la tablette (sans son).
   - tablette : différence d'une image à l'autre (10 i/s, image réduite) = encre qui apparaît, déplacement du tableau Miro ;
   - caméra : mouvement dans l'image (10 i/s, image réduite).
   work/.venv/bin/python kit_tab/signaux.py <fichier> <sortie.npy> [x0 y0 x1 y1 en fraction : zone à garder]"""
import sys, subprocess, numpy as np
src, dst = sys.argv[1], sys.argv[2]
box = [float(v) for v in sys.argv[3:7]] if len(sys.argv) > 6 else None
W, H = 192, 108
vf = "fps=10,scale=%d:%d,format=gray" % (W, H)
if "Screen" in src: W, H = 118, 170; vf = "fps=10,scale=%d:%d,format=gray" % (W, H)
p = subprocess.run(["ffmpeg", "-v", "error", "-hwaccel", "videotoolbox", "-i", src, "-vf", vf, "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
if box:
    x0, y0, x1, y1 = box; a = a[:, int(y0*H):int(y1*H), int(x0*W):int(x1*W)]
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2))
np.save(dst, np.concatenate([[0], d]))
print(dst, len(d) + 1, "images")
