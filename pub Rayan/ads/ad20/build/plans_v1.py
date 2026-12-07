#!/usr/bin/env python3
"""Cadres de la pub 20 (webinaire, script 3) : (indice du 1er mot de la phrase, zoom). ≤ 0,82 = place au-dessus de la tête ; ≥ 0,9 sous
   les écrans partagés."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad20"
ZOOM = [(0, 1.0), (19, 1.12), (21, 0.82), (28, 0.78), (41, 1.05), (47, 0.92), (67, 0.82), (88, 0.92), (99, 1.0), (118, 0.82),
        (131, 1.05), (144, 0.92), (160, 1.0), (193, 0.95), (201, 1.06), (208, 1.0), (216, 0.92), (230, 0.92), (249, 0.8), (262, 0.92),
        (273, 0.82)]
webi_plans.poser(A, ZOOM)
