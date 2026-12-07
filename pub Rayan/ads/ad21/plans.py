#!/usr/bin/env python3
"""Cadres de la pub 21 (immobilier, script 1). Rush 0027 cadré serré (yeux déjà vers 35 % de la hauteur) : 0,62 = image entière,
   0,7-0,78 = un peu plus serré ; sous les écrans partagés, 0,62-0,7 (le visage descend de 500 px)."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad21"
ZOOM = [(0, 0.7), (6, 0.62), (15, 0.76), (22, 0.62), (38, 0.7), (59, 0.62), (80, 0.74), (91, 0.62), (127, 0.7), (132, 0.78), (145, 0.62)]

# v2 (19/11, « plus dynamique, plein de mauvais cuts ») : deux cadres seulement, large / serré (×1,29), alternés à chaque coupe
# visible ; visage à hauteur fixe ; large imposé sous les éléments posés au-dessus de la tête (ROOM) ; plans > 3 s recoupés.
ROOM = []
webi_plans.poser2(A, ZOOM, lo=0.68, hi=0.88, face_y=0.355, room=ROOM, lo_split=0.64, hi_split=0.82, lmax=3.0)
