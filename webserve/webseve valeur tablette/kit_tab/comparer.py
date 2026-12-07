"""Contrôle visuel d'un décalage : lignes [tablette à t | caméra à t+L1 | caméra à t+L2 …] (main et iPad recadrés).
   work/.venv/bin/python kit_tab/comparer.py <cam.MP4|LRF> <tablette.MP4> t0 t1 pas crop_x,y,w,h(fraction) sortie.jpg L1 [L2 …]"""
import sys, subprocess, cv2, numpy as np
cam, tab, t0, t1, step, box, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6], sys.argv[7]
Ls = [float(v) for v in sys.argv[8:]]
bx, by, bw, bh = [float(v) for v in box.split(",")]
W, H = 400, 278
def grab(src, a, b, vf):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", src, "-vf", f"fps=1/{step},{vf},scale={W}:{H},format=bgr24",
                        "-f", "rawvideo", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).copy()
cols = [grab(tab, t0, t1, "null")]
for L in Ls: cols.append(grab(cam, t0 + L, t1 + L, f"crop=iw*{bw}:ih*{bh}:iw*{bx}:ih*{by}"))
n = min(len(c) for c in cols)
rows = []
for i in range(n):
    r = []
    for j, c in enumerate(cols):
        im = c[i]; lab = f"tab {t0 + i * step:.1f}" if j == 0 else f"cam {t0 + i * step + Ls[j - 1]:.2f} (L={Ls[j - 1]})"
        cv2.putText(im, lab, (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2); r.append(im)
    rows.append(np.hstack(r))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 75]); print(out, n)
