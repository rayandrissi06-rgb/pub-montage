"""Étalonnage des vidéos de Jordan : on part de l'étalonnage retenu par l'utilisateur pour webserve (« entre standard et naturel » :
   image propre et lumineuse, à peine réchauffée, vignettage très léger) — webserve/kit_ws/grades.py, G_JOUR — et de la même
   compensation du rendu HyperFrames (RENDU). Studio intérieur, mur beige éclairé, bois chaud : on ne réchauffe presque pas."""
import os, sys
import importlib.util as _u
_s = _u.spec_from_file_location("grades_ws", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "webserve", "kit_ws", "grades.py"))
_g = _u.module_from_spec(_s); _s.loader.exec_module(_g)
RENDU = _g.RENDU                                                  # courbe inverse du rendu HyperFrames, mesurée le 2026-10-16

RETENU = ("curves=all='0/0 0.25/0.24 0.5/0.505 0.75/0.765 1/0.995',eq=saturation=1.02:contrast=1.035,"
          "colorbalance=rm=0.008:bm=-0.008:rh=0.005:bh=-0.005,vignette=PI/7.5")
