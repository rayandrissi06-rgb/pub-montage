"""Traitement d'une image de la tablette (enregistrement d'écran Miro, 2360×1640) — commun à la fabrication (bake_tab.py) et aux aperçus.
   - interface Miro masquée (barres du haut, outils à gauche et palette du stylo, zoom en bas à droite, barres de défilement) ;
   - quadrillage blanchi, encre noire épaissie (le trait de 3 px devient lisible une fois l'image réduite) ;
   - fond « papier » très légèrement chaud, encre presque noire ;
   - écrans parasites (centre de contrôle, menus grisés, rotation de l'écran) détectés : on garde la dernière image propre ;
   - NOTIFICATIONS iOS (bandeau sombre en haut au centre : messages, mails — données personnelles, vu dans 0011 à 53 s) effacées."""
import cv2, numpy as np

SW, SH = 2360, 1640                      # image décodée (paysage)
# zones d'interface (x0, y0, x1, y1), mesurées sur une image pleine résolution (travail/frames/sr203559_150.png)
UI = [(0, 0, 645, 128), (1585, 0, SW, 128), (0, 175, 245, 1535), (1845, 1505, SW, SH), (0, 1605, SW, SH), (2325, 0, SW, SH)]
# masques en plus pour un enregistrement dont l'interface Miro diffère (webserve v07, 2026-10-21 : barre « Par quoi on commence ? » en bas
# au centre, barre du haut plus large, bulle d'aide « Dessinez à main levée ») : TAB_UI_EXTRA="x0,y0,x1,y1;x0,y0,x1,y1" (pleine résolution)
import os as _os
UI += [tuple(int(v) for v in r.split(",")) for r in _os.environ.get("TAB_UI_EXTRA", "").split(";") if r.strip()]
LO, HI = 70, 215                         # niveaux : <= LO -> encre pleine, >= HI -> papier (le quadrillage, ~225-232, disparaît)
PAPER = np.array([246, 247, 249], np.float32)    # BGR : blanc cassé, à peine chaud
INK = np.array([30, 27, 24], np.float32)         # BGR : presque noir


BANNER = (600, 0, 1770, 190)            # zone des notifications iOS (paysage, en haut au centre), pleine résolution


def banniere(gray, k=1):
    """une notification est affichée ? (bandeau gris foncé plein ; l'encre seule ne remplit jamais la zone) — k = facteur de réduction"""
    x0, y0, x1, y1 = [v // k for v in BANNER]
    z = gray[y0 + 16 // k:y1 - 20 // k, x0 + 30 // k:x1 - 30 // k]
    return z.size > 0 and float((z < 120).mean()) > 0.45


def clean(gray):
    """gris pleine résolution -> (valeur 0..1 où 0 = encre, masque d'encre réduit au quart pour le cadrage)"""
    g = gray.astype(np.float32)
    if banniere(gray): x0, y0, x1, y1 = BANNER; g[y0:y1, x0:x1] = 245
    for x0, y0, x1, y1 in UI: g[y0:y1, x0:x1] = 245
    v = np.clip((g - LO) / (HI - LO), 0, 1)
    v = cv2.erode(v, np.ones((3, 3), np.uint8), iterations=2)          # épaissit l'encre de 2 px de chaque côté
    q = cv2.resize(v, (SW // 4, SH // 4), interpolation=cv2.INTER_AREA) < 0.8
    return v, q


def parasite(gray, ref_mean):
    """écran gris (centre de contrôle, menu) ou noir (rotation) : moyenne bien plus basse que le papier habituel"""
    m = float(gray[200:1500:8, 200:2300:8].mean())
    return m < ref_mean - 18, m


def colorize(v, crop, out_w, out_h):
    """v (0..1) -> image BGR out_w×out_h du cadre crop=(x, y, w, h) en coordonnées pleine résolution"""
    x, y, w, h = [int(round(a)) for a in crop]
    c = v[y:y + h, x:x + w]
    c = cv2.resize(c, (out_w, out_h), interpolation=cv2.INTER_AREA if w > out_w else cv2.INTER_CUBIC)
    return (INK[None, None, :] + (PAPER - INK)[None, None, :] * c[..., None]).clip(0, 255).astype(np.uint8)


def ink_box(q, min_area=6):
    """boîte de l'encre (coordonnées pleine résolution) d'un masque réduit au quart ; les points isolés minuscules sont ignorés"""
    n, lab, st, _ = cv2.connectedComponentsWithStats(q.astype(np.uint8), connectivity=8)
    keep = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= min_area]
    if not keep: return None
    x0 = min(st[i, 0] for i in keep); y0 = min(st[i, 1] for i in keep)
    x1 = max(st[i, 0] + st[i, 2] for i in keep); y1 = max(st[i, 1] + st[i, 3] for i in keep)
    return np.array([x0 * 4, y0 * 4, x1 * 4, y1 * 4], np.float32)
