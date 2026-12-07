#!/usr/bin/env python3
"""Cadres de la pub 22 (immobilier, script 2) : rushes 0030 / 0028 cadrés serrés (yeux vers 35 %). 0,62 = image entière."""
import sys; sys.path.insert(0, "pub Rayan/outils"); import webi_plans
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad22"
ZOOM = [(0, 0.72), (2, 0.62), (13, 0.7), (35, 0.76), (40, 0.66), (43, 0.62), (71, 0.74), (83, 0.62), (113, 0.7), (132, 0.72),
        (137, 0.64), (151, 0.62)]
webi_plans.poser(A, ZOOM)
