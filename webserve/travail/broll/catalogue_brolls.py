"""Catalogue des b-rolls (webserve/rush/B-rolls /) : une rangée d'images par clip (nom, durée, seconde sous chaque image),
   planches de 5 clips -> webserve/travail/broll/cat_brolls_NN.jpg. Long clip : une image toutes les ~3 s sur plusieurs rangées.
   Lancer depuis la racine : work/.venv/bin/python webserve/travail/broll/catalogue_brolls.py [clip …]"""
import os, sys, subprocess, numpy as np, cv2
sys.path.insert(0, "kit"); import paths as P
D = "webserve/rush/B-rolls "; OUT = "webserve/travail/broll"; TH = 300           # hauteur d'une vignette
clips = sys.argv[1:] or sorted(os.listdir(D), key=str.lower)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def grab(f, t, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", f"scale={w}:{h},format=bgr24",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).copy() if len(raw) == w * h * 3 else np.zeros((h, w, 3), np.uint8)


def label(im, txt, y, scale=0.6):
    cv2.putText(im, txt, (6, y), cv2.FONT_HERSHEY_SIMPLEX, scale, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(im, txt, (6, y), cv2.FONT_HERSHEY_SIMPLEX, scale, (255, 255, 255), 1, cv2.LINE_AA)


rows = []
for c in clips:
    f = f"{D}/{c}"; d = dur(f); W, H = P.dims(f); tw = int(TH * W / H) // 2 * 2
    n = int(min(max(round(d / 1.0), 4), 12)) if d <= 40 else int(d // 3)             # court : ~1 image/s (max 12) ; long : 1 toutes les 3 s
    ts = [(k + 0.5) * d / n for k in range(n)]
    ims = []
    for t in ts:
        im = grab(f, t, tw, TH); label(im, f"{t:.1f}s", TH - 10); ims.append(im)
    per_row = max(1, 1900 // (tw + 4))
    for r0 in range(0, len(ims), per_row):
        chunk = ims[r0:r0 + per_row]
        row = np.hstack([np.pad(i, ((0, 0), (0, 4), (0, 0))) for i in chunk])
        row = np.pad(row, ((0, 0), (0, 1904 - row.shape[1]), (0, 0)))
        head = np.full((30, 1904, 3), 40, np.uint8)
        label(head, f"{os.path.splitext(c)[0]}   {d:.1f} s   {W}x{H}" + ("   (suite)" if r0 else ""), 21, 0.65)
        rows.append((c, np.vstack([head, row])))
    print(f"{c}: {d:.1f}s {W}x{H}, {n} images", flush=True)
# planches : ~5 clips (on coupe entre deux clips, pas au milieu)
sheets, cur, names = [], [], set()
for c, r in rows:
    if cur and len(names) >= 5 and c not in names: sheets.append(cur); cur, names = [], set()
    cur.append(r); names.add(c)
if cur: sheets.append(cur)
for k, s in enumerate(sheets):
    cv2.imwrite(f"{OUT}/cat_brolls_{k:02d}.jpg", np.vstack([np.pad(x, ((0, 6), (0, 0), (0, 0))) for x in s]), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(sheets), "planches ->", f"{OUT}/cat_brolls_NN.jpg")
