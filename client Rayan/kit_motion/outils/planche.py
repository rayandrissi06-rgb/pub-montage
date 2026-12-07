#!/usr/bin/env python3
"""Planche légendée d'un dossier de photos / vidéos (une vignette par fichier, numéro + nom ; vidéos : image du milieu, orientation
   appliquée) -> <sortie>_N.jpg (48 vignettes par planche) + <sortie>.txt (numéro, fichier, taille, durée).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/outils/planche.py" <dossier> <sortie sans extension>"""
import os, sys, subprocess, json, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]
EXT_I, EXT_V = (".jpg", ".jpeg", ".png"), (".mp4", ".mov")
files = sorted(f for f in os.listdir(src) if f.lower().endswith(EXT_I + EXT_V) and not f.startswith("."))
W, H, COLS = 300, 300, 8
cells, lines = [], []
def probe(p):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:stream_side_data=rotation:format=duration",
                                   "-of", "json", p], capture_output=True, text=True).stdout or "{}")
    s = (j.get("streams") or [{}])[0]; d = float(j.get("format", {}).get("duration", 0) or 0)
    rot = 0
    for sd in s.get("side_data_list", []) or []: rot = int(sd.get("rotation", 0) or 0)
    return s.get("width"), s.get("height"), rot, d
for k, f in enumerate(files, 1):
    p = os.path.join(src, f)
    if f.lower().endswith(EXT_V):
        w, h, rot, d = probe(p)
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{d/2:.2f}", "-i", p, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
        info = f"vidéo {im.shape[1] if im is not None else w}x{im.shape[0] if im is not None else h} {d:.1f}s"
    else:
        im = cv2.imread(p, cv2.IMREAD_COLOR)   # orientation EXIF appliquée par défaut
        info = f"photo {im.shape[1]}x{im.shape[0]}" if im is not None else "illisible"
    lines.append(f"{k:03d}\t{f}\t{info}")
    cell = np.full((H + 34, W, 3), 30, np.uint8)
    if im is not None:
        s = min(W / im.shape[1], H / im.shape[0]); t = cv2.resize(im, (max(1, int(im.shape[1] * s)), max(1, int(im.shape[0] * s))), interpolation=cv2.INTER_AREA)
        y, x = (H - t.shape[0]) // 2, (W - t.shape[1]) // 2; cell[y:y + t.shape[0], x:x + t.shape[1]] = t
    cv2.putText(cell, f"{k:03d} " + ("V " if f.lower().endswith(EXT_V) else "") + f[:26], (4, H + 22), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
    cells.append(cell)
for n in range(0, len(cells), 48):
    grp = cells[n:n + 48]; grp += [np.zeros_like(cells[0])] * ((-len(grp)) % COLS)
    rows = [np.hstack(grp[i:i + COLS]) for i in range(0, len(grp), COLS)]
    cv2.imwrite(f"{out}_{n // 48 + 1}.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])
open(out + ".txt", "w").write("\n".join(lines) + "\n")
print(len(files), "fichiers ->", out)
