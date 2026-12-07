"""Planche d'images de la tablette avec le temps écrit sur chaque case (ffmpeg n'a pas drawtext).
   work/.venv/bin/python kit_tab/planche_tab.py <tablette.MP4> <t0> <t1> <pas> <sortie.jpg> [colonnes]"""
import sys, subprocess, cv2, numpy as np
src, t0, t1, step, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 6
W, H = 472, 328
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", src, "-vf", f"fps=1/{step},scale={W}:{H}:flags=area,format=bgr24",
                    "-f", "rawvideo", "-"], capture_output=True)
a = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3).copy()
for k, im in enumerate(a):
    cv2.putText(im, f"{t0 + k * step:.1f}", (8, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
rows = -(-len(a) // cols); g = np.full((rows * H, cols * W, 3), 40, np.uint8)
for k, im in enumerate(a): g[(k // cols) * H:(k // cols + 1) * H, (k % cols) * W:(k % cols + 1) * W] = im
cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 80]); print(out, len(a))
