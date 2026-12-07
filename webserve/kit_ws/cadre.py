"""Cadrage d'un plan de la bande 4:3 (commun à bake_band.py et apercu_brolls.py : l'aperçu montre exactement ce qui sera fabriqué)."""
import os, statistics, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work"))
import paths as P
import facepos

FACE_Y = 0.33


def face(src, t0, t1):
    pts = [facepos.faces_at(t0 + k * (t1 - t0) / 5, src) for k in range(6)]
    pts = [p for p in pts if p]
    if not pts: return None
    return statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts)


YEUX_ZMAX = 1.0          # PAS de zoom ajouté pour caler les yeux (08/11 : « fais attention à ne pas zoomer inutilement, à ne pas trop
                         # zoomer ») : le cadre se DÉPLACE seulement ; sh["zoom_max"] (ex. 1.1) pour l'autoriser au cas par cas


def yeux(src, t0, t1):
    """(x, y) médians du milieu des yeux sur le plan + le PLUS HAUT sommet de tête estimé (haut du visage − 60 % de sa hauteur :
       cheveux bouclés de Reis ; tête penchée en avant = yeux plus bas dans la tête), None si aucun visage"""
    pts = [facepos.yeux_at(t0 + k * (t1 - t0) / 5, src) for k in range(6)]
    pts = [p for p in pts if p]
    if not pts: return None
    return statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts), min(p[3] - 0.6 * p[2] for p in pts)


def cadre_yeux(sh, W, H, base_w, ratio, ex, ey, tete):
    """(x, y, w, h, zoom) : les YEUX à sh["yeux"] de la hauteur du cadre (règle du 08/11, tous projets : yeux au 1er tiers, jamais
       de tête coupée). Le cadre se déplace seulement (pas de zoom ajouté, sauf sh["zoom_max"]) ; s'il sortirait de l'image, il est
       bloqué au bord (le contrôle kit/yeux_export.py le signale).
       La TÊTE ENTIÈRE passe avant le tiers : le haut du cadre reste au moins 4 % au-dessus du sommet de la tête (v12 : IMG_6820,
       yeux au tiers mais il regarde en bas, cheveux contre le bord)."""
    z0 = sh.get("zoom", 1.0); cible = sh["yeux"]; z = z0; zmax = sh.get("zoom_max", YEUX_ZMAX)
    while True:
        w = base_w / z; h = w / ratio; top = min(ey - cible * h, tete - 0.04 * h)
        if (top >= 0 and top + h <= H) or z >= z0 * zmax - 1e-6: break
        z = min(z0 * zmax, z + 0.02)
    cx = sh.get("cx", ex); x = cx - w / 2 + sh.get("dx", 0); y = top
    w, h = int(w) - int(w) % 2, int(h) - int(h) % 2
    return int(min(max(x, 0), W - w)), int(min(max(y, 0), H - h)), w, h, round(z, 3)


def crop(sh, src, t0, t1):
    """(x, y, w, h) dans l'image décodée. zoom 1.0 = la plus grande bande 4:3 possible ; visage (détecté, ou cx/cy donnés) à face_y
       de la hauteur de la bande."""
    W, H = P.dims(src)
    base_w = min(W, H * 4 / 3)
    if "yeux" in sh:                                        # yeux au 1er tiers (08/11) : position MESURÉE des yeux, plus le centre du visage
        ey_ = yeux(src, t0, t1)
        if ey_:
            x, y, w, h, z = cadre_yeux(sh, W, H, base_w, 4 / 3, *ey_); sh["zoom_eff"] = z
            return x, y, w, h
    w = base_w / sh.get("zoom", 1.0); h = w * 3 / 4
    fc = face(src, t0, t1) if "cx" not in sh else None
    cx = sh.get("cx", fc[0] if fc else W / 2); cy = sh.get("cy", fc[1] if fc else H / 2)
    x = cx - w / 2; y = cy - sh.get("face_y", FACE_Y) * h
    w, h = int(w) - int(w) % 2, int(h) - int(h) % 2
    x = int(min(max(x, 0), W - w)); y = int(min(max(y, 0), H - h))
    return x, y, w, h


def source(sh, starts, fps):
    """(fichier, début, fin) d'un plan : plan de coupe = son rush ; face caméra = le morceau du montage"""
    a, b = sh["f"]; n = b - a
    if sh["type"] == "broll":
        s = str(sh["src"])
        src = P.rush_file(s) if len(s) == 4 and s.isdigit() else (s if os.path.exists(s) else f"{P.RUSH}/B-rolls /{s}")
        t0 = sh["in"]
    else:
        f0, f1, tin, src = next(x for x in starts if x[0] <= a < x[1]); t0 = tin + (a - f0) / fps
        g = next(x for x in starts if x[0] <= b - 1 < x[1])
        if g[3] != src: raise SystemExit(f"le plan {sh['f']} chevauche deux rushes : coupe-le à la frontière")
    return src, t0, t0 + n / fps
