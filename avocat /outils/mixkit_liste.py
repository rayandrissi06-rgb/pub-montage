#!/usr/bin/env python3
"""Repérage rapide de plans Mixkit par thèmes (pages de tag, 2 pages chacune) : planche de vignettes numérotées + liste au format de
   client Rayan/kit_motion/outils/mixkit.py (id, durée, slug). La licence n'est PAS vérifiée ici (une page par plan = trop lent pour un
   repérage) : elle l'est au téléchargement des plans retenus (`mixkit.py prendre`, refus si la page du plan n'est pas « videoFree »).
   usage (racine) : work/.venv/bin/python "avocat /outils/mixkit_liste.py" <sortie sans ext> tag1 tag2 …   (tag = chemin Mixkit :
                    night, sad, discover/mailbox …)"""
import os, re, sys, time, urllib.request
import cv2, numpy as np
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}


def get(url, binary=False, wait=2.0):
    for k in range(3):
        time.sleep(wait + 15 * k)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r: b = r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return b"" if binary else ""
            b = b"Just a moment"
        except Exception: b = b"Just a moment"
        if binary or b"Just a moment" not in b[:600]: return b if binary else b.decode("utf-8", "ignore")
    return b"" if binary else ""


out, tags = sys.argv[1], sys.argv[2:]
seen, rows, tiles = set(), [], []
for t in tags:
    for url in (f"https://mixkit.co/free-stock-video/{t}/", f"https://mixkit.co/free-stock-video/{t}/?page=2"):
        h = get(url)
        for s in re.findall(r'href="/free-stock-video/([a-z0-9-]+-(\d+))/"', h):
            slug, i = s
            if i in seen: continue
            seen.add(i)
            im = cv2.imdecode(np.frombuffer(get(f"https://assets.mixkit.co/videos/{i}/{i}-thumb-720-0.jpg", True, 0.05) or b"\0", np.uint8), 1)
            if im is None: continue
            im = cv2.resize(im, (320, 180)); cv2.rectangle(im, (0, 0), (320, 24), (0, 0, 0), -1)
            cv2.putText(im, f"{i} {slug[:-len(i) - 1][:30]}", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(im); rows.append(f"{i}\t0 s\t{slug}\t{t}")
    print(t, len(rows), flush=True)
cols = 6; per = 60
for n in range(0, len(tiles), per):
    T = tiles[n:n + per]
    while len(T) % cols: T.append(np.zeros((180, 320, 3), np.uint8))
    cv2.imwrite(f"{out}_{n // per + 1}.jpg", np.vstack([np.hstack(T[i:i + cols]) for i in range(0, len(T), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
open(out + ".txt", "w").write("\n".join(r.rsplit("\t", 1)[0] for r in rows) + "\n")
open(out + "_tags.txt", "w").write("\n".join(rows) + "\n")
print(f"{len(rows)} plans -> {out}_*.jpg / .txt")
