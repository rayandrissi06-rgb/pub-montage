#!/usr/bin/env python3
"""PLANCHE DE CONTRÔLE D'UN LOGO DÉTOURÉ — TOUS LES CLIENTS (2026-11-07, Voltancre : « tu as détouré le logo comme de la merde, fais
   propre et ne refais plus jamais l'erreur »). Un détourage ne s'utilise JAMAIS sans avoir regardé cette planche :
     - le logo posé sur noir, graphite, gris clair, blanc, la couleur de la marque et une photo (les fonds où il sera vraiment vu) ;
     - des LOUPES ×3 (bords des formes, lettres, slogan) sur fond sombre ET sur fond clair : crénelage, liseré sombre ou blanc, frange
       de couleur, trous dans les lettres, bouts de fond restés collés, creux de lettres bouchés, lueur sale.
   usage (racine) : work/.venv/bin/python kit/logo_planche.py <logo.png> [<autre.png> …] [--couleur "#f5901e"] [--photo <image ou vidéo>]
                    [--loupe x0,y0,x1,y1 …]  (fractions de la largeur / hauteur du logo ; défaut : 3 zones automatiques, les plus détaillées)
   -> <logo>_planche.jpg à côté de la première image (chemin affiché) : à REGARDER (Read) avant tout usage."""
import os, subprocess, sys, tempfile
import cv2, numpy as np

args = sys.argv[1:]
def opt(nom, defaut=None, multi=False):
    global args
    vals = []
    while nom in args:
        i = args.index(nom); vals.append(args[i + 1]); del args[i:i + 2]
    return vals if multi else (vals[-1] if vals else defaut)
coul = opt("--couleur", "#f5901e"); photo = opt("--photo"); loupes = [tuple(map(float, l.split(","))) for l in opt("--loupe", multi=True)]
logos = args
hexbgr = lambda h: (int(h[5:7], 16), int(h[3:5], 16), int(h[1:3], 16))

def lire_photo(p, w, h):
    if p and os.path.splitext(p)[1].lower() in (".mp4", ".mov", ".m4v"):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2", "-i", p, "-frames:v", "1", f"{t}/f.png"], check=True)
            im = cv2.imread(f"{t}/f.png")
    else:
        im = cv2.imread(p) if p else None
    if im is None:                                                       # dégradé + bruit : simule une photo
        yy, xx = np.mgrid[0:h, 0:w]; im = np.dstack([90 + 80 * xx / w, 110 + 60 * yy / h, 140 - 50 * xx / w]).astype(np.uint8)
        im = cv2.add(im, np.random.default_rng(1).integers(0, 40, im.shape, dtype=np.uint8))
    return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)

def poser(fond, rgba):
    a = rgba[..., 3:4] / 255.0
    return (rgba[..., :3] * a + fond * (1 - a)).astype(np.uint8)

def etiquette(im, txt):
    cv2.putText(im, txt, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 3, cv2.LINE_AA)
    cv2.putText(im, txt, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
    return im

def zones_auto(rgba, n=3):
    a = rgba[..., 3].astype(np.float64)
    e = cv2.GaussianBlur(np.abs(cv2.Laplacian(a, cv2.CV_64F)), (0, 0), 6)
    H, W = a.shape; bw, bh = max(40, W // 6), max(30, H // 8); out = []
    for _ in range(n):
        y, x = np.unravel_index(np.argmax(e), e.shape)
        x0, y0 = max(0, min(W - bw, x - bw // 2)), max(0, min(H - bh, y - bh // 2))
        out.append((x0 / W, y0 / H, (x0 + bw) / W, (y0 + bh) / H)); e[max(0, y0 - bh):y0 + 2 * bh, max(0, x0 - bw):x0 + 2 * bw] = 0
    return out

lignes = []
for L in logos:
    rgba = cv2.imread(L, cv2.IMREAD_UNCHANGED)
    if rgba is None or rgba.shape[2] != 4: sys.exit(f"{L} : pas de canal alpha (un logo détouré est un PNG transparent)")
    rgba = rgba.astype(np.float64); H, W = rgba.shape[:2]
    tw = 300; th = int(H * tw / W); petit = cv2.resize(rgba, (tw, th), interpolation=cv2.INTER_AREA)
    fonds = [("noir", (0, 0, 0)), ("graphite", (27, 23, 20)), ("gris clair", (238, 240, 240)), ("blanc", (255, 255, 255)), (f"couleur {coul}", hexbgr(coul))]
    cases = []
    for nom, c in fonds:
        f = np.zeros((th + 30, tw + 30, 3)); f[:] = c
        f[15:15 + th, 15:15 + tw] = poser(f[15:15 + th, 15:15 + tw], petit); cases.append(etiquette(f.astype(np.uint8), nom))
    ph = lire_photo(photo, tw + 30, th + 30).astype(np.float64); ph[15:15 + th, 15:15 + tw] = poser(ph[15:15 + th, 15:15 + tw], petit)
    cases.append(etiquette(ph.astype(np.uint8), "photo"))
    lignes.append(np.hstack(cases))
    # loupes ×3 : chaque zone sur fond sombre ET sur fond clair, hauteur fixe, retour à la ligne
    larg = lignes[-1].shape[1]; zl = []
    for (x0, y0, x1, y1) in (loupes or zones_auto(rgba)):
        z = rgba[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]
        z = cv2.resize(z, None, fx=3, fy=3, interpolation=cv2.INTER_NEAREST)
        hz = 300; z = cv2.resize(z, (max(1, int(z.shape[1] * hz / z.shape[0])), hz), interpolation=cv2.INTER_NEAREST)
        if z.shape[1] > larg // 2 - 8: z = z[:, :larg // 2 - 8]
        for c in ((27, 23, 20), (238, 240, 240)):
            f = np.zeros(z.shape[:2] + (3,)); f[:] = c; zl.append(etiquette(cv2.copyMakeBorder(poser(f, z), 0, 0, 0, 6, cv2.BORDER_CONSTANT, value=(90, 90, 90)), "loupe x3"))
    rang, cur = [], []
    for z in zl:
        if cur and sum(c.shape[1] for c in cur) + z.shape[1] > larg: rang.append(cur); cur = []
        cur.append(z)
    rang.append(cur)
    for r in rang:
        r = np.hstack(r); lignes.append(cv2.copyMakeBorder(r, 0, 0, 0, larg - r.shape[1], cv2.BORDER_CONSTANT, value=(90, 90, 90)))
larg = max(l.shape[1] for l in lignes)
planche = np.vstack([cv2.copyMakeBorder(l, 0, 8, 0, larg - l.shape[1], cv2.BORDER_CONSTANT, value=(60, 60, 60)) for l in lignes])
out = os.path.splitext(logos[0])[0] + "_planche.jpg"
cv2.imwrite(out, planche, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(out)
