"""Étalonnage GhattRenov, d'après la vidéo de référence (analyse/style_reference.md) : image « cinéma » naturelle, chaude et douce —
   noirs à peine relevés, hautes lumières tenues, saturation un peu retenue, tous les plans raccordés. Un filtre ffmpeg par famille de
   source (bake.py, avant le recadrage), puis RENDU (compensation de la dominante verte du rendu HyperFrames, mesurée sur webserve le
   2026-10-16), un léger vignetage et un grain très fin."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "webserve", "kit_ws"))
from grades import RENDU                                   # même moteur de rendu : même compensation

# photos du client (téléphone, grand angle, murs blancs souvent froids ou brûlés) : hautes lumières rattrapées, chaleur, douceur
PHOTO = ("curves=all='0/0.03 0.25/0.255 0.5/0.505 0.75/0.745 1/0.955',eq=saturation=0.97:contrast=1.0,"
         "colorbalance=rs=0.012:bs=-0.006:rm=0.022:gm=0.002:bm=-0.022:rh=0.012:bh=-0.016")
# plans libres de droits (Mixkit) : souvent très étalonnés -> ramenés vers le même naturel chaud et doux
STOCK = ("curves=all='0/0.035 0.25/0.26 0.5/0.505 0.75/0.75 1/0.965',eq=saturation=0.95:contrast=0.99,"
         "colorbalance=rs=0.01:bs=-0.006:rm=0.016:bm=-0.016:rh=0.008:bh=-0.01")
LOOKS = {"photo": PHOTO, "stock": STOCK, "none": "null"}
VIGNETTE = "vignette=angle=0.42:mode=forward"
GRAIN = "noise=c0s=3:c0f=t+u"
