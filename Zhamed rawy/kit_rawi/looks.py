"""Étalonnage du style Kart (analyse/style_reference.md) : chaud et naturel, contraste doux, noirs à peine relevés, jamais saturé.
   Un filtre ffmpeg par famille de source, appliqué par bake.py avant le recadrage ; puis RENDU (compensation de la dominante verte
   du rendu HyperFrames, mesurée sur webserve le 2026-10-16) et un grain très léger, sur toute la bande."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "webserve", "kit_ws"))
from grades import RENDU                                   # même moteur de rendu que webserve : même compensation

# photos d'appareil (Al Maktoum Archives, Creators HQ, Front Liners…) : déjà propres -> touche chaude, hautes lumières adoucies
PHOTO = ("curves=all='0/0.012 0.25/0.245 0.5/0.502 0.75/0.752 1/0.982',eq=saturation=0.97:contrast=1.0,"
         "colorbalance=rs=0.008:bs=-0.008:rm=0.014:gm=0.002:bm=-0.014:rh=0.012:bh=-0.012")
# photos noir et blanc : on garde le N&B, à peine réchauffé dans les tons moyens
BW = "curves=all='0/0.018 0.5/0.5 1/0.975',colorbalance=rm=0.012:bm=-0.012"
# réels Instagram (déjà étalonnés par le téléphone ou le monteur, souvent plus saturés) : un peu moins de couleur, même chaleur
REEL = ("curves=all='0/0.012 0.25/0.24 0.5/0.5 0.75/0.75 1/0.98',eq=saturation=0.93:contrast=0.99,"
        "colorbalance=rs=0.006:bs=-0.006:rm=0.012:bm=-0.012:rh=0.01:bh=-0.01")
# rendus 3D (K12, K17…) : souvent plus froids et plus contrastés
RENDER3D = ("curves=all='0/0.015 0.25/0.245 0.5/0.5 0.75/0.748 1/0.975',eq=saturation=0.92:contrast=0.98,"
            "colorbalance=rs=0.012:bs=-0.01:rm=0.016:bm=-0.016:rh=0.012:bh=-0.012")
LOOKS = {"photo": PHOTO, "bw": BW, "reel": REEL, "render": RENDER3D, "none": "null"}
GRAIN = "noise=c0s=4:c0f=t+u"
