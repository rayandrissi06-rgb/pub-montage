"""Planche d'aperçu des photos d'un dossier (numérotées, avec leur nom) -> analyse/planches/photos_<dossier>.jpg
Usage : ../work/.venv/bin/python outils/planche_photos.py "kart group /Dar Mira "   (depuis « Zhamed rawy/ »)"""
import glob, os, sys, cv2, numpy as np

TW, TH, COLS = 300, 300, 8
src = sys.argv[1]
files = sorted(f for f in glob.glob(os.path.join(src, "*")) if f.lower().endswith((".jpg", ".jpeg", ".png")))
tiles = []
for f in files:
    img = cv2.imread(f, cv2.IMREAD_REDUCED_COLOR_4)
    t = np.full((TH, TW, 3), 40, np.uint8)
    if img is not None:
        h, w = img.shape[:2]; k = min(TW / w, (TH - 20) / h)
        img = cv2.resize(img, (int(w * k), int(h * k)), interpolation=cv2.INTER_AREA)
        y0, x0 = (TH - 20 - img.shape[0]) // 2, (TW - img.shape[1]) // 2
        t[y0:y0 + img.shape[0], x0:x0 + img.shape[1]] = img
        h0, w0 = cv2.imread(f, cv2.IMREAD_REDUCED_GRAYSCALE_8).shape[:2]
    cv2.putText(t, f"{os.path.splitext(os.path.basename(f))[0][:22]}", (4, TH - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(t)
while len(tiles) % COLS: tiles.append(np.full((TH, TW, 3), 128, np.uint8))
pad = lambda im: cv2.copyMakeBorder(im, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(128, 128, 128))
grid = np.vstack([np.hstack([pad(t) for t in tiles[r:r + COLS]]) for r in range(0, len(tiles), COLS)])
name = os.path.basename(os.path.normpath(src)).strip().replace(" ", "_")
out = f"analyse/planches/photos_{name}.jpg"
cv2.imwrite(out, grid, [cv2.IMWRITE_JPEG_QUALITY, 82]); print(out, len(files), "photos")
