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

# 2026-11-03 (v2, « même style que les vidéos de réf ») : étalonnage de l'autre monteur retrouvé sur ce même tournage — image brute de la
# caméra 2 calée sur ses images (outils/etalonnage_ref.py, écart 19 -> 2,3 sur 255, aucun vignettage) : bois orangé, peau chaude, noirs denses
LUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lut", "ref_scalelabs.cube")
REF = f"lut3d=file='{LUT}':interp=tetrahedral,unsharp=5:5:0.45"     # (recadrage ×1,45-1,9 d'une source 1080 : un peu de piqué)

# Mathis (2026-11-04) : témoignages (téléphone des clients) presque tels quels ; plans d'illustration (Mixkit) à peine resserrés
TEMOIN = "eq=contrast=1.03:saturation=1.04"
BROLL = "eq=contrast=1.04:saturation=1.03,unsharp=5:5:0.3"
# plan de banque livré terne (profil plat / log, ex. Pexels 2675565 du couvreur, 04/11) : contraste et couleurs rendus, sans pousser le bleu
BROLL_PLAT = ("curves=all='0/0 0.12/0.06 0.5/0.5 0.88/0.94 1/1',eq=contrast=1.12:saturation=1.32:gamma=0.97,"
              "colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.3")
# La LUT de l'agence (ref_scalelabs.cube) est calée sur SON tournage : pas pour Mathis. Studio déjà chaud et propre -> étalonnage
# retenu pour webserve + piqué (fenêtre 608×1080 agrandie ×1,8 à ×2,2)
REF = f"{RETENU},unsharp=5:5:0.55"
