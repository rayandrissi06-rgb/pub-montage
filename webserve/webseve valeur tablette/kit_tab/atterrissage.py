"""Calage fin : début exact d'un mot écrit après une pause (1re image où l'encre apparaît sur la tablette) et images de la caméra
   autour de t + L (toutes les 2 images), pour voir à quelle image le stylo se pose.
   work/.venv/bin/python kit_tab/atterrissage.py 0005 sr202103 <t_approx_tablette> <L_approx> sortie.jpg"""
import sys, glob, subprocess, cv2, numpy as np
cam, tab, ta, La, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
lrf = glob.glob(f"rush/*/DJI_*_{cam}_D.LRF"); src_cam = lrf[0] if lrf else glob.glob(f"rush/DJI_*_{cam}_D*.MP4")[0]
hh, mm, ss = tab[2:4], tab[4:6], tab[6:8]; src_tab = glob.glob(f"rush/*/ScreenRecording_*{hh}-{mm}-{ss}_1.MP4")[0]
e = np.load(f"travail/sync/E_{tab}.npy").astype(np.int64); d = np.diff(e, prepend=e[0])
i0 = int((ta - 1.5) * 30); i1 = int((ta + 1.5) * 30)
on = next(i for i in range(i0, i1) if d[i] > 4)
t_on = on / 30
print(f"encre : 1re image à {t_on:.3f} s (tablette), +{d[on]} px")
W, H = 330, 230
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t_on + La - 0.8:.3f}", "-t", "1.6", "-i", src_cam, "-vf",
                    f"fps=15,crop=iw*0.45:ih*0.5:iw*0.15:ih*0.42,scale={W}:{H},format=bgr24", "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).copy()
for k, im in enumerate(a):
    t = t_on + La - 0.8 + k / 15
    cv2.putText(im, f"{t:.2f}  L={t - t_on:+.2f}", (5, 20), 0, 0.55, (0, 0, 255), 2)
rows = [np.hstack(a[r:r + 6]) for r in range(0, len(a) - len(a) % 6, 6)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 75]); print(out)
