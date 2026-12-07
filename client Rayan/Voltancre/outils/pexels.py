#!/usr/bin/env python3
"""Plans libres de droits PEXELS (licence Pexels : usage commercial, modification, sans attribution ; Mixkit n'a presque aucun plan
   « Free » de recharge : les siens sont « Restricted »). Les pages de recherche Pexels bloquent les robots : les identifiants viennent
   des pages de recherche lues par WebFetch (analyse/pexels/ids_*.txt) ; les vignettes et les fichiers passent par le CDN.
   usage (racine) :
     work/.venv/bin/python "client Rayan/Voltancre/outils/pexels.py" planche <sortie.jpg> id1 id2 …     (vignettes numérotées)
     work/.venv/bin/python "client Rayan/Voltancre/outils/pexels.py" prendre <dossier> id1 id2 …         -> <dossier>/pexels_<id>.mp4 (4K si dispo)"""
import os, sys, time, subprocess, urllib.request
import cv2, numpy as np
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}
def get(u):
    time.sleep(0.6)
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: return r.read()
if sys.argv[1] == "planche":
    out, ids = sys.argv[2], sys.argv[3:]; tiles = []
    for i in ids:
        try: im = cv2.imdecode(np.frombuffer(get(f"https://images.pexels.com/videos/{i}/pictures/preview-0.jpg"), np.uint8), 1)
        except Exception:
            # pas de vignette (plans récents) : une image au tiers de la version basse définition, lue sur le CDN
            try:
                r = urllib.request.urlopen(urllib.request.Request(f"https://www.pexels.com/download/video/{i}/?h=360&w=640", headers=UA, method="HEAD"), timeout=30)
                u = r.geturl()
                x = subprocess.run(["ffmpeg", "-v", "error", "-ss", "2", "-i", u, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "mjpeg", "-"], capture_output=True, timeout=90).stdout
                im = cv2.imdecode(np.frombuffer(x, np.uint8), 1)
                if im is None: raise ValueError("image vide")
            except Exception as e: print("pas d'aperçu", i, e); continue
        h, w = im.shape[:2]; s = 240 / max(h, w); im = cv2.resize(im, (int(w * s), int(h * s)))
        t = np.zeros((260, 240, 3), np.uint8); y0 = 20 + (240 - im.shape[0]) // 2; x0 = (240 - im.shape[1]) // 2
        t[y0:y0 + im.shape[0], x0:x0 + im.shape[1]] = im
        cv2.putText(t, i + (" V" if h > w else ""), (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA); tiles.append(t)
    cols = 8
    while len(tiles) % cols: tiles.append(np.zeros((260, 240, 3), np.uint8))
    cv2.imwrite(out, np.vstack([np.hstack(tiles[k:k + cols]) for k in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out, len(ids))
else:
    dst = sys.argv[2]; os.makedirs(dst, exist_ok=True)
    for i in sys.argv[3:]:
        f = f"{dst}/pexels_{i}.mp4"
        if os.path.exists(f): print("déjà là", f); continue
        b = get(f"https://www.pexels.com/download/video/{i}/")
        if len(b) < 100000: print("ÉCHEC", i); continue
        open(f, "wb").write(b)
        print("->", f, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height:format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.replace("\n", " "))
