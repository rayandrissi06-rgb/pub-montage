#!/usr/bin/env python3
"""Plans libres de droits Mixkit : recherche par thèmes, licence vérifiée PLAN PAR PLAN (attribut data-license="videoFree" de la page
   du plan ; « videoRestricted » = refusé, même si le JSON de la page dit Free), planche des vignettes, téléchargement.
   usage (racine) :
     work/.venv/bin/python "client Rayan/kit_motion/outils/mixkit.py" chercher <sortie sans ext> theme1 theme2 …   (thème = tag Mixkit,
         ex. construction, discover/kitchen) -> <sortie>.jpg (vignettes numérotées par id) + <sortie>.txt (id, durée, titre)
     work/.venv/bin/python "client Rayan/kit_motion/outils/mixkit.py" prendre <dossier broll> <liste.txt de chercher> id1 id2 …   -> <dossier>/mixkit_<id>.mp4
         (meilleure définition disponible : 2160, 1080 puis 720 ; licence revérifiée)"""
import os, re, subprocess, sys, json, urllib.request
import cv2, numpy as np
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}


def get(url, binary=False):
    """une requête toutes les 2 s au plus ; page anti-robots (« Just a moment… ») -> on attend et on recommence (3 fois)"""
    import time
    for k in range(4):
        time.sleep(2.0 + 20 * k)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                b = r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404: raise
            b = b"Just a moment"
        if binary or b"Just a moment" not in b[:600]: return b if binary else b.decode("utf-8", "ignore")
    raise RuntimeError("bloqué par la protection anti-robots : " + url)


def page(slug):
    h = get(f"https://mixkit.co/free-stock-video/{slug}/")
    lic = re.findall(r'data-license="(video\w+)"', h)
    dur = re.search(r'"duration":"PT(\d+)M(\d+)S"', h)
    return dict(slug=slug, id=slug.rsplit("-", 1)[1], free=bool(lic) and all(l == "videoFree" for l in lic), lic=lic,
                dur=int(dur.group(1)) * 60 + int(dur.group(2)) if dur else 0)


if sys.argv[1] == "chercher":
    out, themes = sys.argv[2], sys.argv[3:]
    slugs = []
    for t in themes:
        for url in (f"https://mixkit.co/free-stock-video/{t}/", f"https://mixkit.co/free-stock-video/{t}/?page=2"):
            try: h = get(url)
            except Exception: continue
            for s in re.findall(r'href="/free-stock-video/([a-z0-9-]+-\d+)/"', h):
                if s not in slugs: slugs.append(s)
    rows, tiles = [], []
    for s in slugs:
        try: p = page(s)
        except Exception: continue
        if not p["free"]: continue
        try:
            im = cv2.imdecode(np.frombuffer(get(f"https://assets.mixkit.co/videos/{p['id']}/{p['id']}-thumb-720-0.jpg", True), np.uint8), 1)
        except Exception: im = None
        if im is None: continue
        im = cv2.resize(im, (320, 180)); cv2.rectangle(im, (0, 0), (320, 24), (0, 0, 0), -1)
        cv2.putText(im, f"{p['id']} {p['dur']}s {s[:-len(p['id']) - 1][:26]}", (4, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(im); rows.append(f"{p['id']}\t{p['dur']} s\t{s}")
    cols = 6
    while len(tiles) % cols: tiles.append(np.zeros((180, 320, 3), np.uint8))
    if tiles: cv2.imwrite(out + ".jpg", np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 82])
    open(out + ".txt", "w").write("\n".join(rows) + "\n")
    print(f"{len(rows)} plans « Free » sur {len(slugs)} trouvés -> {out}.jpg / .txt")
else:
    dst, liste = sys.argv[2], sys.argv[3]; os.makedirs(dst, exist_ok=True)
    slug = {l.split("\t")[0]: l.split("\t")[2] for l in open(liste).read().splitlines() if l.count("\t") == 2}
    for i in sys.argv[4:]:
        f = f"{dst}/mixkit_{i}.mp4"
        if os.path.exists(f): print("déjà là", f); continue
        if i not in slug or not page(slug[i])["free"]: print("REFUS (licence non « Free » ou id inconnu)", i); continue
        ok = False
        for q in ("2160", "1080", "720"):
            try:
                b = get(f"https://assets.mixkit.co/videos/{i}/{i}-{q}.mp4", True)
                if len(b) > 100000: open(f, "wb").write(b); ok = True; break
            except Exception: pass
        print(("->" if ok else "ÉCHEC"), f, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height:format=duration", "-of", "csv=p=0", f],
                                                      capture_output=True, text=True).stdout.replace("\n", " ") if ok else "")
