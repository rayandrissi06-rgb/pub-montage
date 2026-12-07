#!/usr/bin/env python3
"""Cadres de la pub 19 (webinaire, script 2) : (indice du 1er mot de la phrase, zoom). 0,8 = place au-dessus de la tête ; ≥ 0,9 sous
   les écrans partagés."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad19"
ZOOM = [(0, 1.0), (4, 1.12), (5, 0.82), (12, 0.92), (30, 0.82), (47, 0.92), (57, 0.92), (71, 1.0), (87, 0.82), (99, 0.92),
        (111, 1.08), (126, 0.9), (140, 0.92), (160, 0.82), (172, 0.95), (182, 0.92), (210, 1.06), (221, 0.92), (228, 0.92), (246, 0.82)]

# v2 (19/11, « plus dynamique, plein de mauvais cuts ») : deux cadres seulement, large / serré (×1,29), alternés à chaque coupe
# visible ; visage à hauteur fixe ; large imposé sous les éléments posés au-dessus de la tête (ROOM) ; plans > 3 s recoupés.
ROOM = [(6, 11), (24, 29), (47, 51, "t"), (54, 56, "t"), (95, 98), (161, 171), (186, 192), (248, 253)]
webi_plans.poser2(A, ZOOM, lo=0.82, hi=1.06, face_y=0.40, room=ROOM, lo_split=0.82, hi_split=1.06, lmax=3.0)
