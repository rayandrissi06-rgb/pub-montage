#!/usr/bin/env python3
"""Main qui tient le téléphone (plan Mixkit 42636, licence « Free » : fond vert, écran bleu) -> calque détouré pour le style de la
   référence (le téléphone tenu en main, l'interface dans l'écran) :
     img/main/main.png   1080×1920 RGBA : la main et le téléphone, fond vert ET écran bleu transparents (débord de vert retiré)
     img/main/main.json  {"sw", "sh" (taille de l'écran dessiné), "m3d" (matrix3d CSS qui pose l'écran dans le cadre), "quad", "pivot"}
   L'écran dessiné (gat.js) passe SOUS le calque : le cadre noir du téléphone le borde, l'encoche reste visible.
   usage (racine) : work/.venv/bin/python gatrenov/outils/main_tel.py [instant=5.0] [échelle=0.8] [rotation=9]"""
import json, subprocess, sys
import cv2, numpy as np
D = "gatrenov"; SRC = f"{D}/stock/mixkit_42636.mp4"
T = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
K = float(sys.argv[2]) if len(sys.argv) > 2 else 0.8          # échelle 4K -> toile 1080×1920
W, H = 1080, 1920
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T), "-i", SRC, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
img = np.frombuffer(raw, np.uint8).reshape(2160, 3840, 3).astype(np.float32)
r, g, b = img[..., 0], img[..., 1], img[..., 2]
dg = g - np.maximum(r, b)                                       # vert dominant -> fond
db = b - np.maximum(r, g)                                       # bleu dominant -> écran
a = np.minimum(1 - np.clip((dg - 18) / 38, 0, 1), 1 - np.clip((db - 30) / 50, 0, 1))
a = cv2.GaussianBlur(a, (0, 0), 0.8)
g2 = np.minimum(g, np.maximum(r, b) + 4)                        # débord de vert sur les bords de la main
b2 = np.where(db > 0, np.minimum(b, np.maximum(r, g) + 6), b)   # reflet bleu sur le cadre
rgb = np.dstack([r, g2, b2])
# écran : plus grande zone bleue -> 4 côtés ajustés (droites) -> 4 coins, élargis de 10 px (le cadre recouvre le surplus)
m = (db > 60).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
c = max(cs, key=cv2.contourArea).reshape(-1, 2).astype(np.float32)
(cx, cy), (rw, rh), ang = cv2.minAreaRect(c)
th = np.deg2rad(ang); u = np.array([np.cos(th), np.sin(th)]); v = np.array([-np.sin(th), np.cos(th)])
if rw > rh: u, v, rw, rh = v, -u, rh, rw                         # u = largeur, v = hauteur de l'écran
if v[1] < 0: v = -v
if u[0] < 0: u = -u
P = c - [cx, cy]; pu, pv = P @ u, P @ v
lines = []
for sel in (pv < -rh / 2 * 0.8, pu > rw / 2 * 0.8, pv > rh / 2 * 0.8, pu < -rw / 2 * 0.8):      # haut, droite, bas, gauche
    keep =(np.abs(pu[sel]) < rw / 2 * 0.82) | (np.abs(pv[sel]) < rh / 2 * 0.86)
    q = c[sel][keep]
    vx, vy, x0, y0 = cv2.fitLine(q, cv2.DIST_HUBER, 0, 0.01, 0.01).ravel(); lines.append((np.array([x0, y0]), np.array([vx, vy])))
def inter(L1, L2):
    (p, d), (q, e) = L1, L2; A = np.array([d, -e]).T; s = np.linalg.solve(A, q - p); return p + s[0] * d
quad = [inter(lines[3], lines[0]), inter(lines[0], lines[1]), inter(lines[1], lines[2]), inter(lines[2], lines[3])]   # HG, HD, BD, BG
ctr = np.mean(quad, 0); quad = [p + (p - ctr) / np.linalg.norm(p - ctr) * 10 for p in quad]
# placement dans la toile : téléphone redressé de ROT degrés autour du centre de l'écran, centré horizontalement, écran vers y = 300-1620
ROT = float(sys.argv[3]) if len(sys.argv) > 3 else 9.0
pc = np.mean(quad, 0)
R = cv2.getRotationMatrix2D((float(pc[0]), float(pc[1])), ROT, K)                  # angle positif = sens antihoraire : redresse un téléphone penché à droite
R[0, 2] += W / 2 - pc[0]; R[1, 2] += 960 - pc[1]
M = np.float32(R)
dx = dy = 0
out = cv2.warpAffine(np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8), M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
cv2.imwrite(f"{D}/img/main/main.png", cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA))
Q = [[float(M[0, 0] * p[0] + M[0, 1] * p[1] + M[0, 2]), float(M[1, 0] * p[0] + M[1, 1] * p[1] + M[1, 2])] for p in quad]
sw = 600; sh = round(sw * np.linalg.norm(np.subtract(Q[3], Q[0])) / np.linalg.norm(np.subtract(Q[1], Q[0])))
Hm = cv2.getPerspectiveTransform(np.float32([[0, 0], [sw, 0], [sw, sh], [0, sh]]), np.float32(Q))
Hm = Hm / Hm[2, 2]
m3d = [Hm[0, 0], Hm[1, 0], 0, Hm[2, 0], Hm[0, 1], Hm[1, 1], 0, Hm[2, 1], 0, 0, 1, 0, Hm[0, 2], Hm[1, 2], 0, Hm[2, 2]]
# contrôle : bord du calque qui touche la toile (le bras doit sortir du cadre, jamais s'arrêter dedans)
coins = {n: [round(float(M[0, 0] * x + M[0, 1] * y + M[0, 2])), round(float(M[1, 0] * x + M[1, 1] * y + M[1, 2]))] for n, (x, y) in
         dict(src_HG=(0, 0), src_BG=(0, 2160), src_BD=(3840, 2160), src_HD=(3840, 0)).items()}
print("coins de l'image source dans la toile :", coins)
al = out[..., 3]; bords = dict(gauche=int(al[:, 0].max()), bas=int(al[-1, :].max()), droite=int(al[:, -1].max()), haut=int(al[0, :].max()))
json.dump(dict(sw=sw, sh=int(sh), m3d=[round(float(x), 8) for x in m3d], quad=Q, pivot=[float(np.mean([q[0] for q in Q])), float(max(q[1] for q in Q) + 150)],
               src=SRC, t=T, k=K), open(f"{D}/img/main/main.json", "w"), indent=1)
print("écran (toile) :", [[round(x) for x in q] for q in Q], f"; écran dessiné {sw}×{sh} ; calque opaque aux bords : {bords}")
