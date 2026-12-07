"""Images pleines (orientation décodée) avec une grille en % pour choisir le cadrage 4:3 d'un plan de coupe.
   work/.venv/bin/python webserve/travail/broll/grille.py sortie.jpg "IMG_0831.mov@17.5" "0003@113" …"""
import sys, subprocess, numpy as np, cv2, os
sys.path.insert(0, "kit"); os.environ.setdefault("KIT_RUSH", "webserve/rush"); import paths as P
out, specs = sys.argv[1], sys.argv[2:]
cells = []
for sp in specs:
    name, t = sp.rsplit("@", 1)
    src = P.rush_file(name) if len(name) == 4 and name.isdigit() else f"webserve/rush/B-rolls /{name}"
    W, H = P.dims(src); h = 900; w = int(h * W / H)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", t, "-i", src, "-frames:v", "1", "-vf", f"scale={w}:{h},format=bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
    im = np.frombuffer(raw, np.uint8).reshape(h, w, 3).copy()
    for k in range(1, 10):
        x, y = int(w * k / 10), int(h * k / 10)
        cv2.line(im, (x, 0), (x, h), (0, 255, 255), 1); cv2.line(im, (0, y), (w, y), (0, 255, 255), 1)
        cv2.putText(im, f"{k*10}", (x + 2, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1); cv2.putText(im, f"{k*10}", (2, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
    cv2.putText(im, sp, (6, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 4); cv2.putText(im, sp, (6, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cells.append(np.pad(im, ((0, 0), (0, 6), (0, 0))))
hmax = max(c.shape[0] for c in cells)
cv2.imwrite(out, np.hstack([np.pad(c, ((0, hmax - c.shape[0]), (0, 0), (0, 0))) for c in cells]), [cv2.IMWRITE_JPEG_QUALITY, 82])
print(out)
