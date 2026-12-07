#!/usr/bin/env python3
"""Vérification visuelle des regards sur le côté trouvés par regard.py : pour chaque passage, le visage au pic (bande caméra), avec
   l'instant, |dx|, et où il tombe : FIN de prise (dernières 0,6 s d'un morceau), DÉBUT de prise (premières 0,6 s), MILIEU (en pleine
   phrase), sous une CARTE (invisible). usage : regard_planche.py <pub> [--seuil 0.12]  -> <pub>/regard_<pub>_pics.jpg + liste"""
import json, os, re, subprocess, sys
import numpy as np, cv2
A = sys.argv[1].rstrip("/"); SEUIL = float(sys.argv[sys.argv.index("--seuil") + 1]) if "--seuil" in sys.argv else 0.12
R = json.load(open(f"{A}/regard_{os.path.basename(A)}.json")); T, DX = R["t"], R["dx"]
e = json.load(open(f"{A}/edl.json")); B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
Bs = [b / 30 for b in B]
W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
cartes = [(c0[k], c1[k]) for k in c0 if k in c1]
P = []; a = None
for k, (t, dx) in enumerate(zip(T, DX)):
    bad = dx is not None and abs(dx) >= SEUIL
    if bad and a is None: a = k
    if not bad and a is not None:
        if k - a >= 2: P.append((a, k))
        a = None
rows = []
for a, b in P:
    pk = max(range(a, b), key=lambda k: abs(DX[k])); t = T[pk]; t0, t1 = T[a], T[b - 1] + 1 / 30
    seg = max(j for j in range(len(Bs) - 1) if Bs[j] <= t)
    parle = any(w["s"] - 0.03 <= t <= w["e"] + 0.03 for w in W)
    if any(c[0] - 0.05 <= t <= c[1] + 0.05 for c in cartes): ou = "CARTE"
    elif t - Bs[seg] < 0.6: ou = "DÉBUT"
    elif Bs[seg + 1] - t < 0.6: ou = "FIN"
    else: ou = "MILIEU"
    rows.append(dict(t0=round(t0, 3), t1=round(t1, 3), pic=t, dx=DX[pk], ou=ou, parle=parle, morceau=e["segments"][seg]["id"],
                     fin_morceau=round(Bs[seg + 1], 3), debut_morceau=round(Bs[seg], 3)))
# images au pic
sel = "+".join(f"eq(n\\,{round(r['pic'] * 30)})" for r in rows)
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{A}/assets/cam.mp4", "-vf", f"select='{sel}',scale=540:960", "-fps_mode", "passthrough",
                    "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
n = 540 * 960 * 3; ims = [np.frombuffer(r.stdout[k * n:(k + 1) * n], np.uint8).reshape(960, 540, 3) for k in range(len(r.stdout) // n)]
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)
tiles = []
for row, im in zip(rows, ims):
    _, f = det.detect(im); tile = np.zeros((130, 300, 3), np.uint8)
    if f is not None and len(f):
        v = max(f, key=lambda q: q[2] * q[3]); (rx, ry), (lx, ly) = v[4:6], v[6:8]; d = float(np.hypot(lx - rx, ly - ry))
        cx, cy = (rx + lx) / 2, (ry + ly) / 2; x0, y0 = int(max(0, cx - 1.1 * d)), int(max(0, cy - 0.32 * d))
        crop = im[y0:y0 + int(0.64 * d), x0:x0 + int(2.2 * d)]
        if crop.size: tile[:110] = cv2.resize(crop, (300, 110))
    col = (80, 80, 255) if row["ou"] in ("FIN", "DÉBUT", "MILIEU") else (160, 160, 160)
    cv2.putText(tile, f"{row['pic']:.2f}s {row['ou']} {'parle' if row['parle'] else 'muet'} {row['dx']:+.2f}", (4, 125), cv2.FONT_HERSHEY_SIMPLEX, 0.45, col, 1)
    tiles.append(tile)
while len(tiles) % 6: tiles.append(np.zeros((130, 300, 3), np.uint8))
if tiles: cv2.imwrite(f"{A}/regard_{os.path.basename(A)}_pics.jpg", np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)]))
json.dump(rows, open(f"{A}/regard_{os.path.basename(A)}_passages.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(f"== {A} : {len(rows)} passages ; " + ", ".join(f"{k} {v}" for k, v in Counter(r['ou'] for r in rows).items()))
for r_ in rows: print(f"   {r_['t0']:6.2f}-{r_['t1']:6.2f} pic {r_['pic']:6.2f} dx {r_['dx']:+.2f} {r_['ou']:6s} {'parle' if r_['parle'] else 'muet '} {r_['morceau']} [{r_['debut_morceau']:.2f}-{r_['fin_morceau']:.2f}]")
