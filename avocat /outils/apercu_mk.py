#!/usr/bin/env python3
"""Planche de candidats Mixkit : 3 images par plan (10 %, 50 %, 85 % de sa durée), lues dans la vidéo en ligne (720p) sans la
   télécharger, avec l'id, la durée et la taille d'origine. Sert à juger cadrage, mouvement et sujet avant de prendre un plan.
   usage (racine) : work/.venv/bin/python "avocat /outils/apercu_mk.py" <sortie.jpg> id1 id2 …"""
import subprocess, sys
import cv2, numpy as np
out, ids = sys.argv[1], sys.argv[2:]
rows = []
for i in ids:
    url = None
    for q in ("720", "1080"):
        u = f"https://assets.mixkit.co/videos/{i}/{i}-{q}.mp4"
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height", "-of", "csv=p=0", u],
                           capture_output=True, text=True, timeout=60)
        if r.returncode == 0 and r.stdout.strip(): url = u; info = r.stdout.split(); break
    if not url: print("introuvable", i); continue
    wh = info[0]; dur = float(info[-1])
    tiles = []
    for f in (0.1, 0.5, 0.85):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{dur * f:.2f}", "-i", url, "-frames:v", "1", "-vf", "scale=-2:240", "-f", "image2pipe",
                            "-vcodec", "png", "-"], capture_output=True, timeout=90, stdin=subprocess.DEVNULL)
        im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1) if r.stdout else None
        if im is None: im = np.zeros((240, 427, 3), np.uint8)
        if im.shape[1] > 427: im = im[:, (im.shape[1] - 427) // 2:(im.shape[1] - 427) // 2 + 427]
        if im.shape[1] < 427: im = cv2.copyMakeBorder(im, 0, 0, 0, 427 - im.shape[1], cv2.BORDER_CONSTANT)
        tiles.append(im)
    row = np.hstack(tiles); cv2.rectangle(row, (0, 0), (row.shape[1], 26), (0, 0, 0), -1)
    cv2.putText(row, f"{i}  {dur:.0f}s  {wh}", (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA)
    rows.append(row); print(i, dur, wh, flush=True)
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
