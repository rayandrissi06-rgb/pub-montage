#!/usr/bin/env python3
"""Planche détaillée des vidéos du client : une ligne par vidéo, N images réparties (temps écrit sous chaque image) — pour étiqueter
   chaque VID[...] de choix.py sur ce qu'on VOIT (piège Alpes TCR du 06/11 : « bassin » montrait la maison).
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/outils/planche_videos.py" <dossier> <sortie sans .jpg> [n=6] [par_planche=8]"""
import os, sys, subprocess, json, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 6
PAR = int(sys.argv[4]) if len(sys.argv) > 4 else 8
files = sorted(f for f in os.listdir(src) if f.lower().endswith((".mp4", ".mov")))
H = 300
rows = []
for f in files:
    p = os.path.join(src, f)
    d = float(json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p],
                                        capture_output=True, text=True).stdout)["format"]["duration"])
    cells = []
    for k in range(N):
        t = d * (k + 0.5) / N
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{t:.2f}", "-i", p, "-frames:v", "1", "-f", "image2pipe",
                            "-vcodec", "png", "-"], capture_output=True)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), cv2.IMREAD_COLOR)
        if im is None: im = np.zeros((H, H, 3), np.uint8)
        s = H / im.shape[0]; im = cv2.resize(im, (max(1, int(im.shape[1] * s)), H), interpolation=cv2.INTER_AREA)
        cv2.rectangle(im, (0, H - 26), (im.shape[1], H), (0, 0, 0), -1)
        cv2.putText(im, f"{t:.1f}s", (4, H - 7), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
        cells.append(im); cells.append(np.full((H, 4, 3), 40, np.uint8))
    lab = np.full((H, 150, 3), 25, np.uint8)
    cv2.putText(lab, os.path.splitext(f)[0], (6, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.putText(lab, f"{d:.1f}s", (6, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (200, 200, 200), 1, cv2.LINE_AA)
    rows.append(np.hstack([lab] + cells))
W = max(r.shape[1] for r in rows)
rows = [np.hstack([r, np.full((H, W - r.shape[1], 3), 25, np.uint8)]) if r.shape[1] < W else r for r in rows]
for n in range(0, len(rows), PAR):
    g = []
    for r in rows[n:n + PAR]: g += [r, np.full((6, W, 3), 60, np.uint8)]
    cv2.imwrite(f"{out}_{n // PAR + 1}.jpg", np.vstack(g), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(len(files), "vidéos ->", out)
