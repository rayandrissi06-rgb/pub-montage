#!/usr/bin/env python3
"""Cadres de la pub 23 (immobilier, script 3) : rush 0029 cadré serré (yeux vers 35 %). 0,62 = image entière."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad23"
ZOOM = [(0, 0.72), (2, 0.62), (11, 0.7), (33, 0.62), (44, 0.7), (66, 0.76), (73, 0.62), (92, 0.7), (97, 0.78), (113, 0.62)]

# v2 (19/11, « plus dynamique, plein de mauvais cuts ») : deux cadres seulement, large / serré (×1,29), alternés à chaque coupe
# visible ; visage à hauteur fixe ; large imposé sous les éléments posés au-dessus de la tête (ROOM) ; plans > 3 s recoupés.
ROOM = []
webi_plans.poser2(A, ZOOM, lo=0.68, hi=0.88, face_y=0.355, room=ROOM, lo_split=0.64, hi_split=0.82, lmax=3.0)
