#!/usr/bin/env python3
"""Cadres de la pub 18 (webinaire, script 1) : (indice du 1er mot de la phrase, zoom). 0,8 = place au-dessus de la tête (bandeau nom,
   pastilles) ; ≥ 0,9 sous les écrans partagés."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad18"
ZOOM = [(0, 0.8), (9, 0.95), (16, 0.92), (32, 1.06), (47, 0.92), (75, 1.12), (82, 1.0), (100, 0.84), (110, 1.0), (121, 0.92),
        (153, 1.0), (176, 0.82), (184, 1.04), (195, 0.92), (231, 0.82), (246, 0.92), (262, 1.1), (275, 0.92), (299, 0.82), (309, 0.92),
        (321, 0.92), (331, 0.82)]

# v2 (19/11, « plus dynamique, plein de mauvais cuts ») : deux cadres seulement, large / serré (×1,29), alternés à chaque coupe
# visible ; visage à hauteur fixe ; large imposé sous les éléments posés au-dessus de la tête (ROOM) ; plans > 3 s recoupés.
ROOM = [(10, 16, "t"), (19, 22, "t"), (65, 74), (121, 124, "t"), (133, 140, "t"), (147, 152), (179, 183), (241, 245), (279, 285, "t"), (301, 308), (331, 336)]
webi_plans.poser2(A, ZOOM, lo=0.82, hi=1.06, face_y=0.40, room=ROOM, lo_split=0.82, hi_split=1.06, lmax=3.0)
