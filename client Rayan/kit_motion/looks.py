"""Étalonnage des pubs motion design (repris de Diagonales) : image propre, lumineuse et naturelle (une rénovation haut de gamme se juge à la lumière et aux
   matières), à peine réchauffée ; tous les plans raccordés. Un filtre ffmpeg par famille de source (bake.py, avant le recadrage), puis
   RENDU (compensation de la dominante verte du rendu HyperFrames, mesurée sur webserve le 2026-10-16) et un grain très léger."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "webserve", "kit_ws"))
from grades import RENDU                                   # même moteur de rendu : même compensation

# vidéos de chantier filmées au téléphone (gérant, artisans) : souvent ternes et un peu bleues sous les projecteurs -> un peu de
# contraste et de couleur, balance réchauffée, hautes lumières tenues
CHANTIER = ("curves=all='0/0.0 0.25/0.235 0.5/0.505 0.75/0.765 1/0.985',eq=saturation=1.06:contrast=1.05,"
            "colorbalance=rs=0.012:bs=-0.012:rm=0.022:gm=0.004:bm=-0.024:rh=0.012:bh=-0.012")
# photos de reportage (photographe) : déjà parfaites -> presque rien, juste la même chaleur que le reste
PHOTO = "curves=all='0/0 0.25/0.245 0.5/0.502 0.75/0.755 1/0.995',eq=saturation=1.0:contrast=1.01,colorbalance=rm=0.008:bm=-0.008"
# plans libres de droits (Mixkit) : souvent désaturés ou très étalonnés -> ramenés vers le naturel, une touche plus chaude
STOCK = ("curves=all='0/0.0 0.25/0.24 0.5/0.5 0.75/0.76 1/0.99',eq=saturation=1.03:contrast=1.03,"
         "colorbalance=rs=0.01:bs=-0.008:rm=0.016:bm=-0.016:rh=0.008:bh=-0.008")
# plans de nuit (avocate SCH, 2026-10-28) : ombres relevées pour qu'on lise les visages, l'ambiance nocturne reste
NUIT = ("curves=all='0/0.03 0.12/0.17 0.3/0.38 0.55/0.63 0.8/0.86 1/0.99',eq=saturation=1.04:contrast=1.02,"
        "colorbalance=rs=0.01:bs=-0.004:rm=0.012:bm=-0.01")
LOOKS = {"chantier": CHANTIER, "photo": PHOTO, "stock": STOCK, "nuit": NUIT, "none": "null"}
GRAIN = "noise=c0s=3:c0f=t+u"
