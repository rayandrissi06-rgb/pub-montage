#!/usr/bin/env python3
"""Logo VOLTANCRE détouré PROPREMENT (v2, 2026-11-07) — retour de l'utilisateur sur la v1 : « tu as détouré le logo comme de la merde,
   fais propre et ne refais plus jamais l'erreur ». La v1 (outils/logo_voltancre_v1_fond_blanc.py) partait du JPEG WhatsApp sur fond
   BLANC : bords JPEG crénelés, lueur « démélangée » du blanc, frange lavande, creux des lettres remplis de blanc, slogan pâteux.
   v2 : source sur fond NOIR uni fournie le 07/11 (asset/logo_voltancre_fond_noir.png : fond = (18, 19, 20) EXACTEMENT), sans redessin :
     - les 7 DISQUES de métal = vrais cercles (Hough puis recalage sous-pixel sur leur bord) : contour parfaitement lisse, intérieur
       entièrement opaque (le petit disque sombre et la partie teintée d'orange ne sont plus criblés), couleur du bord prise juste dedans ;
     - ARC (ruban de métal) et LETTRES = opaques ; bords anticrénelés par projection (pixel − fond) sur (métal voisin − fond), couleur du
       bord = celle du métal (décontaminée : aucun liseré sur fond clair) ;
     - CREUX DES LETTRES : dans le fichier du client ils sont remplis de BLANC (le fond blanc d'origine resté enfermé quand le fond
       extérieur a été passé en noir : intérieur du C, boucle du R, triangle du A, O / D du slogan, interstices L-T-A…) -> rendus
       TRANSPARENTS, bords calculés contre ce blanc ; les 7 ronds blancs DANS le « O » (la prise Type 2) font partie du dessin : gardés ;
     - LUMIÈRE ORANGE (lueur + trait de l'arc) = lumière sur fond noir : alpha = intensité, couleur pleine (identique sur fond sombre) ;
       frange lavande / bleutée de la source retirée ;
     - travail à ×3 (Lanczos), sortie ×1,5 par réduction en alpha prémultiplié (pas de franges).
   Sorties img/ (v1 gardée dans img/avant_0711/) :
     logo_full_light / logo_mark_light = pour FOND SOMBRE (lueur entière) ;
     logo_full_dark  / logo_mark_dark  = pour FOND CLAIR (trait orange plein, halo réduit : une lueur ne se voit pas sur du clair) ;
     logo_nom_* = « VOLTANCRE » + slogan ; logo_coin_light = « VOLTANCRE » en BLANC ombré, ronds du « O » ajourés (angle, sur photos).
   Contrôle OBLIGATOIRE : work/.venv/bin/python kit/logo_planche.py <png> … puis REGARDER la planche (fonds + loupes ×3).
   usage (racine) : work/.venv/bin/python "client Rayan/Voltancre/outils/logo_voltancre.py" """
import os, cv2, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
src = cv2.imread(os.path.join(D, "asset/logo_voltancre_fond_noir.png"), cv2.IMREAD_UNCHANGED)[..., :3].astype(np.float64)
bord = np.concatenate([src[:6].reshape(-1, 3), src[-6:].reshape(-1, 3), src[:, :6].reshape(-1, 3), src[:, -6:].reshape(-1, 3)])
BG = np.median(bord, 0); BLANC = np.array([255.0, 255.0, 255.0])
K = 3; Y_NOM = 775                                                    # ×3 ; le texte commence à y = 775 (source)
O_C, O_R = (352.0, 852.0), 40.0                                       # le « O » aux 7 ronds (source) : ses ronds blancs sont gardés

# ---------- 1. disques : Hough puis recalage sous-pixel du bord
Dm1 = (src - BG).clip(0, None).min(2)                                 # composante NEUTRE (métal) : faible dans la lueur orange (bleu ≈ fond)
m = (Dm1 > 22).astype(np.uint8) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
hc = cv2.HoughCircles(cv2.GaussianBlur(m, (0, 0), 2), cv2.HOUGH_GRADIENT, dp=1, minDist=60, param1=120, param2=28, minRadius=45, maxRadius=125)[0]
def recaler(cx, cy, r):
    """bord = mi-hauteur de la composante neutre entre dedans et dehors, sur 180 rayons ; rayons gênés (arc, disque voisin) écartés"""
    pts = []
    for th in np.linspace(0, 2 * np.pi, 180, endpoint=False):
        rr = np.arange(r - 14, r + 14, 0.25); xs = (cx + rr * np.cos(th)).astype(np.float32); ys = (cy + rr * np.sin(th)).astype(np.float32)
        prof = cv2.remap(Dm1.astype(np.float32), xs[None], ys[None], cv2.INTER_LINEAR)[0]
        din, dout = np.median(prof[:24]), np.median(prof[-24:])
        if din < 25 or dout > 0.35 * din: continue
        mid = (din + dout) / 2; k = np.where((prof[:-1] >= mid) & (prof[1:] < mid))[0]
        if len(k) != 1: continue
        i = k[0]; t = rr[i] + (prof[i] - mid) / max(prof[i] - prof[i + 1], 1e-6) * 0.25
        pts.append((cx + t * np.cos(th), cy + t * np.sin(th)))
    P = np.array(pts)
    for _ in range(3):                                                # cercle aux moindres carrés, points aberrants retirés
        A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]; b = (P ** 2).sum(1)
        c0, c1, c2 = np.linalg.lstsq(A, b, rcond=None)[0]; rr = np.sqrt(c2 + c0 ** 2 + c1 ** 2)
        res = np.abs(np.hypot(P[:, 0] - c0, P[:, 1] - c1) - rr); P = P[res < max(0.6, 2.5 * np.median(res))]
    return c0, c1, rr, len(P)
disques = []
for cx, cy, r in hc:
    if cy > Y_NOM - 15: continue
    c0, c1, rr, n = recaler(cx, cy, r)
    if n >= 60: disques.append((c0, c1, rr))                          # les faux cercles de Hough (sur la courbe de l'arc) n'ont pas de bord net
print("disques :", [(round(a, 1), round(b, 1), round(c, 2)) for a, b, c in disques])
assert len(disques) == 7, "il faut les 7 disques"

# ---------- 2. image de travail ×3
im = cv2.resize(src, None, fx=K, fy=K, interpolation=cv2.INTER_LANCZOS4).clip(0, 255)
H, W = im.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
px, py = (xx + 0.5) / K - 0.5, (yy + 0.5) / K - 0.5                     # coordonnées source de chaque pixel ×3
Dl = (im - BG).clip(0, None); Dm = Dl.min(2); Dx = Dl.max(2)
B_, G_, R_ = im[..., 0], im[..., 1], im[..., 2]
texte = py >= Y_NOM

# disques : couverture exacte (rampe de 2 px à ×3 = 1 px en sortie) ; couleur du bord prise 2 px source à l'intérieur
a_disq = np.zeros((H, W)); col_disq = im.copy(); meilleur = np.zeros((H, W))
for c0, c1, rr in disques:
    d = np.hypot(px - c0, py - c1); cov = np.clip((rr - d) * K / 2 + 0.5, 0, 1)
    pres = (d > rr - 2.2) & (cov > meilleur)
    ang = np.arctan2(py - c1, px - c0); rin = rr - 2.2
    sx = ((c0 + rin * np.cos(ang)) + 0.5) * K - 0.5; sy = ((c1 + rin * np.sin(ang)) + 0.5) * K - 0.5
    samp = cv2.remap(im.astype(np.float32), sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR).astype(np.float64)
    col_disq = np.where(pres[..., None], samp, col_disq)
    meilleur = np.maximum(meilleur, cov); a_disq = np.maximum(a_disq, cov)

# ---------- 3. cœur du métal hors disques (arc, lettres) et creux blancs du texte
blanc = texte & (im.min(2) >= 222)
nb, lb, sb, cb = cv2.connectedComponentsWithStats(blanc.astype(np.uint8), 8)
garde = [i for i in range(1, nb) if np.hypot((cb[i][0] + 0.5) / K - 0.5 - O_C[0], (cb[i][1] + 0.5) / K - 0.5 - O_C[1]) < O_R]
creux = blanc & ~np.isin(lb, garde)                                   # creux (à rendre transparents) ; les ronds du « O » restent du métal
bleute = (B_ > R_ * 1.02) & (B_ - R_ > 6)                         # frange lavande de la source : jamais du métal
coeur = ((Dm > 35) & ~creux & ~bleute).astype(np.uint8)
coeur = cv2.morphologyEx(coeur, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
# TEXTE : le fond de la source est EXACT (18, 19, 20) -> un pixel qui ne touche ni le fond pur ni un creux blanc est l'intérieur
# d'une lettre, opaque même s'il est très sombre (barre haute du E : partie sombre du dégradé, prise pour un bord avant)
vide1 = (np.abs(src - BG).max(2) <= 2)
n1, l1, s1, c1 = cv2.connectedComponentsWithStats(((src.min(2) >= 222) & (np.arange(src.shape[0])[:, None] >= Y_NOM)).astype(np.uint8), 8)
creux1 = np.isin(l1, [i for i in range(1, n1) if np.hypot(c1[i][0] - O_C[0], c1[i][1] - O_C[1]) >= O_R])
d1 = cv2.distanceTransform((~(vide1 | creux1)).astype(np.uint8), cv2.DIST_L2, 3)
solide = cv2.resize((d1 > 1.5).astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST) > 0
coeur = (coeur | (solide & texte & ~creux)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(coeur, 8)
coeur = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= 40 * K * K]).astype(np.uint8)
inv = (1 - coeur).astype(np.uint8); n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv, 4)   # petits trous de texture
petits = [i for i in range(1, n2) if st2[i, cv2.CC_STAT_AREA] < 10 * K * K]
coeur[np.isin(lab2, petits) & ~creux] = 1
# texte : toute zone ENFERMÉE dans une lettre qui n'est ni du fond pur ni un creux blanc = strie sombre du métal brossé -> opaque
# (sinon de fins traits transparents dans les lettres) ; dans l'emblème on ne le fait pas (la lueur enfermée entre arc et disques)
inv = (1 - coeur).astype(np.uint8); n3, lab3, st3, _ = cv2.connectedComponentsWithStats(inv, 4)
moy = np.bincount(lab3.ravel(), weights=Dm.ravel(), minlength=n3) / np.maximum(np.bincount(lab3.ravel(), minlength=n3), 1)
fcr = np.bincount(lab3.ravel(), weights=creux.ravel().astype(float), minlength=n3) / np.maximum(np.bincount(lab3.ravel(), minlength=n3), 1)
bordure = set(np.unique(np.r_[lab3[0], lab3[-1], lab3[:, 0], lab3[:, -1]]))
stries = [i for i in range(1, n3) if i not in bordure and moy[i] > 6 and fcr[i] < 0.05 and st3[i, cv2.CC_STAT_AREA] < 400 * K * K]
coeur[np.isin(lab3, stries) & texte] = 1

# couleur du métal voisin (moyenne intérieure, pas de bord mélangé) pour chaque pixel
inter = cv2.erode(coeur, np.ones((5, 5), np.uint8)).astype(np.float64)
somme = cv2.blur(im * inter[..., None], (9, 9)); poids = cv2.blur(inter, (9, 9))[..., None]
coul_int = np.where(poids > 0.05, somme / np.maximum(poids, 1e-6), im)
dist, lab = cv2.distanceTransformWithLabels((1 - coeur).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
ys, xs = np.where(coeur > 0); lab_xy = np.zeros((lab.max() + 1, 2), np.int64); lab_xy[lab[ys, xs]] = np.stack([ys, xs], 1)
cf = coul_int[lab_xy[lab, 0], lab_xy[lab, 1]]

# ---------- 4. bords du métal : projection contre le NOIR, ou contre le BLANC des creux (texte), selon ce qui explique le mieux le pixel
def proj(fond):
    v = cf - fond; a = (((im - fond) * v).sum(2) / np.maximum((v * v).sum(2), 1)).clip(0, 1)
    return a, np.linalg.norm((im - fond) - a[..., None] * v, axis=2)
a_n, r_n = proj(BG); a_b, r_b = proj(BLANC)
pres_creux = cv2.dilate(creux.astype(np.uint8), np.ones((4 * K, 4 * K), np.uint8)) > 0
a_bord = np.where(pres_creux & (r_b < r_n), a_b, a_n)
bande = (coeur == 0) & (dist <= 2.5 * K) & ~creux & ~bleute
a_bord = np.where(bande, a_bord, 0.0)
a_bord = np.where(bande & ~pres_creux & (r_n > 0.45 * np.linalg.norm(im - BG, axis=2) + 8), a_bord * 0.5, a_bord)   # ce n'est pas du métal (lueur)
a_metal = np.where(coeur > 0, 1.0, a_bord)
col_metal = np.where(coeur[..., None] > 0, im, cf)

# ---------- 5. lumière orange (lueur + trait) : lumière sur fond noir ; rien dans le texte ni dans les creux
a_lum = (Dx / (255 - BG.min())).clip(0, 1)
violet = ((B_ > R_ * 0.92) & ((im.max(2) - im.min(2)) / np.maximum(im.max(2), 1) > 0.10)) | bleute
a_lum = np.where(violet | (Dx < 5) | texte, 0, a_lum)
coul_lum = (BG + Dl / np.maximum(a_lum[..., None], 1e-3)).clip(0, 255)

# ---------- 6. composition (disques > métal > lumière)
a_sol = np.maximum(a_disq, a_metal)
col_sol = np.where(a_disq[..., None] >= a_metal[..., None], col_disq, col_metal)
a_lum = np.where(coul_lum[..., 0] > coul_lum[..., 2] + 8, 0, a_lum)   # dernière trace bleutée de la source
a_l = a_lum * (1 - a_sol)
A = (a_sol + a_l).clip(0, 1)
C = np.where(A[..., None] > 1e-4, (a_sol[..., None] * col_sol + a_l[..., None] * coul_lum) / np.maximum(A[..., None], 1e-4), 0).clip(0, 255)

def redim(c, a, k=1.5 / K):
    pm = np.dstack([c * a[..., None], a]); o = cv2.resize(pm, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    al = o[..., 3]; col = np.where(al[..., None] > 1e-4, o[..., :3] / np.maximum(al[..., None], 1e-4), 0)
    return np.dstack([col, al * 255]).round().clip(0, 255).astype(np.uint8)
def recadre(s, m=12):
    y_, x_ = np.where(s[..., 3] > 4); return s[max(0, y_.min() - m):y_.max() + m + 1, max(0, x_.min() - m):x_.max() + m + 1]

# version FOND CLAIR : trait orange plein (le cœur de la lumière), halo réduit
fort = np.clip((a_lum - 0.42) / 0.22, 0, 1)
a_l2 = np.maximum(fort, a_lum * 0.3) * (1 - a_sol)
A2 = (a_sol + a_l2).clip(0, 1)
C2 = np.where(A2[..., None] > 1e-4, (a_sol[..., None] * col_sol + a_l2[..., None] * coul_lum) / np.maximum(A2[..., None], 1e-4), 0).clip(0, 255)

os.makedirs(os.path.join(D, "img"), exist_ok=True)
for nom, y0, y1 in (("full", 0, H), ("mark", 0, int(Y_NOM * K)), ("nom", int(Y_NOM * K), H)):
    for v, (c, a) in (("light", (C, A)), ("dark", (C2, A2))):
        s = recadre(redim(c[y0:y1], a[y0:y1])); cv2.imwrite(os.path.join(D, "img", f"logo_{nom}_{v}.png"), s)
        print(f"logo_{nom}_{v}.png", s.shape[1], "x", s.shape[0])

# ---------- 7. angle : « VOLTANCRE » seul en BLANC, ronds du « O » ajourés, ombre douce
y0, y1 = int(785 * K), int(905 * K)
al = a_metal[y0:y1].copy()
ronds = np.isin(lb, garde)[y0:y1]                                      # les 7 ronds : ajourés (la photo se voit à travers)
al = np.where(cv2.dilate(ronds.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0, al * 0, al)
al = np.where(ronds, 0, al)
# minuscules trous laissés par les interstices entre lettres (lettres qui se touchent) : bouchés, sauf les ronds du « O »
pl = (al > 0.5).astype(np.uint8); n4, lab4, st4, _ = cv2.connectedComponentsWithStats(1 - pl, 4)
bord4 = set(np.unique(np.r_[lab4[0], lab4[-1], lab4[:, 0], lab4[:, -1]]))
trous = [i for i in range(1, n4) if i not in bord4 and st4[i, cv2.CC_STAT_AREA] < 40 * K * K]
al = np.where(np.isin(lab4, trous) & ~cv2.dilate(ronds.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool), 1.0, al)
omb = cv2.GaussianBlur(cv2.dilate(al, np.ones((3 * K, 3 * K), np.uint8)), (0, 0), 4 * K) * 0.55
omb = np.where(ronds, omb * 0.4, omb)
Aa = np.maximum(al, omb); blancv = al / np.maximum(Aa, 1e-4)
s = recadre(redim(np.repeat((255 * blancv)[..., None], 3, 2), Aa), m=8)
cv2.imwrite(os.path.join(D, "img", "logo_coin_light.png"), s); print("logo_coin_light.png", s.shape[1], "x", s.shape[0])
