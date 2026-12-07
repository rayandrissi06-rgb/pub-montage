"""Images de la caméra entre t0 et t1 (15 i/s), recadrées, avec le temps écrit.  work/.venv/bin/python kit_tab/bande_cam.py 0007 t0 t1 x,y,w,h sortie.jpg [fps]"""
import sys, glob, subprocess, cv2, numpy as np
cam, t0, t1, box, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5]
fps = float(sys.argv[6]) if len(sys.argv) > 6 else 15
lrf = glob.glob(f"rush/**/DJI_*_{cam}_D.LRF", recursive=True); src = lrf[0] if lrf else glob.glob(f"rush/**/DJI_*_{cam}_D*.MP4", recursive=True)[0]
bx, by, bw, bh = [float(v) for v in box.split(",")]
W, H = 330, 230
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", src, "-vf",
                    f"fps={fps},crop=iw*{bw}:ih*{bh}:iw*{bx}:ih*{by},scale={W}:{H},format=bgr24", "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).copy()
for k, im in enumerate(a): cv2.putText(im, f"{t0 + k / fps:.2f}", (5, 20), 0, 0.6, (0, 0, 255), 2)
rows = [np.hstack(a[r:r + 6]) for r in range(0, len(a) - len(a) % 6, 6)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 75]); print(out, len(a))
