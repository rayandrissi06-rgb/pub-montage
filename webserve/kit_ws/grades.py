"""Étalonnages webserve, communs à toutes les vidéos (filtres ffmpeg appliqués par bake_band.py, plan par plan, selon le rush).
   v2 (2026-10-16, retour du client : « un peu froid, bleu ») : on garde le look sombre / délavé des références mais moins appuyé,
   et plus chaud (plus de bleu dans les ombres, ombres et tons moyens tirés vers l'ambre). Comparatif : travail/grade/chaud/planche.jpg
   (colonnes : ancien, chaud1, chaud2 — retenu : nuit = chaud1, jour = entre les deux) -> devenu la variante « chaud » (C_*).
   v3 RETENUE (2026-10-16) : entre « standard » et « naturel » (G_*, plus bas) — planche : travail/grade/chaud/planche_teintes.jpg."""
C_JOUR = ("curves=all='0/0.015 0.25/0.21 0.5/0.47 0.75/0.74 1/0.95',eq=saturation=0.86:contrast=1.03,"
          "colorbalance=rs=0.035:bs=-0.015:rm=0.04:gm=0.008:bm=-0.04:rh=0.045:bh=-0.045,vignette=PI/5")
C_NUIT = ("curves=all='0/0 0.25/0.18 0.5/0.44 0.75/0.72 1/0.93',eq=saturation=0.82:contrast=1.04,"
          "colorbalance=rs=0.03:bs=-0.01:rm=0.03:bm=-0.03:rh=0.04:bh=-0.03,vignette=PI/4.8")
C_REEL = ("curves=all='0/0.015 0.25/0.21 0.5/0.47 0.75/0.74 1/0.95',eq=saturation=0.86:contrast=1.03,"   # vidéo « réagie » : même look,
          "colorbalance=rs=0.02:bs=-0.01:rm=0.02:bm=-0.02:rh=0.03:bh=-0.03,vignette=PI/5")               # réchauffée plus légèrement

JOUR = {"0001", "0002", "0003", "0004"}                 # esplanade, de jour
NUIT = {"0005", "0006", "0007", "0008", "0009", "0010", "0011", "0013", "0014"}   # Nobu / port, de nuit


def iphone():
    """b-rolls iPhone (rush/B-rolls /, reçus le 2026-10-16) : déjà traités par le téléphone (contrastés, saturés) -> G_REEL, le plus
       léger ; même nom que paths.rush_num (« IMG_0831.MOV » -> « img_0831 »)"""
    import os, re
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rush", "B-rolls ")
    return {re.sub(r"[^a-z0-9_]", "", os.path.splitext(f)[0].lower()) for f in (os.listdir(d) if os.path.isdir(d) else [])}


def grades(extra=None):
    """{rush: filtre} pour edl["grades"] ; extra = {"evan_reel": G_REEL, …} pour les vidéos réagies"""
    g = {n: G_JOUR for n in JOUR} | {n: G_NUIT for n in NUIT} | {n: G_REEL for n in iphone()}   # G_* = étalonnage retenu (fin du fichier)
    return g | (extra or {})


# ---- variantes (2026-10-16 : « garde ce rendu, et refais une version avec moins l'effet colorimétrique du compte Insta, plus normal ») ----
# « naturel » : presque l'image d'origine — noirs à peine relevés, saturation presque pleine, juste une touche chaude et un léger vignettage.
N_JOUR = ("curves=all='0/0.005 0.25/0.24 0.5/0.495 0.75/0.75 1/0.985',eq=saturation=0.95:contrast=1.02,"
          "colorbalance=rs=0.02:bs=-0.01:rm=0.025:gm=0.005:bm=-0.025:rh=0.02:bh=-0.02,vignette=PI/6")
N_NUIT = ("curves=all='0/0 0.25/0.23 0.5/0.49 0.75/0.745 1/0.98',eq=saturation=0.93:contrast=1.02,"
          "colorbalance=rs=0.02:bs=-0.005:rm=0.02:bm=-0.02:rh=0.02:bh=-0.015,vignette=PI/5.5")
N_REEL = ("curves=all='0/0.005 0.25/0.24 0.5/0.495 0.75/0.75 1/0.985',eq=saturation=0.95:contrast=1.02,"
          "colorbalance=rs=0.01:rm=0.01:bm=-0.01:rh=0.01:bh=-0.01,vignette=PI/6")
# « intermediaire » (demandé le 2026-10-16 : « entre chaude et naturelle, il y a encore un peu l'effet du compte, mais pas trop ») :
# chaque réglage à mi-chemin entre « chaud » et « naturel ».
I_JOUR = ("curves=all='0/0.01 0.25/0.225 0.5/0.483 0.75/0.745 1/0.968',eq=saturation=0.905:contrast=1.025,"
          "colorbalance=rs=0.028:bs=-0.012:rm=0.032:gm=0.006:bm=-0.032:rh=0.032:bh=-0.032,vignette=PI/5.5")
I_NUIT = ("curves=all='0/0 0.25/0.205 0.5/0.465 0.75/0.732 1/0.955',eq=saturation=0.875:contrast=1.03,"
          "colorbalance=rs=0.025:bs=-0.008:rm=0.025:bm=-0.025:rh=0.03:bh=-0.022,vignette=PI/5.15")
I_REEL = ("curves=all='0/0.01 0.25/0.225 0.5/0.483 0.75/0.745 1/0.968',eq=saturation=0.905:contrast=1.025,"
          "colorbalance=rs=0.015:bs=-0.005:rm=0.015:bm=-0.015:rh=0.02:bh=-0.02,vignette=PI/5.5")
# « standard » (demandé le 2026-10-16 : « un étalonnage normal, comme pour une vidéo YouTube, pas d'assombrissement ») :
# noirs à 0, blancs à 1, légère courbe en S, un peu plus de couleur, balance des blancs à peine réchauffée ; ni délavé ni vignettage.
S_JOUR = ("curves=all='0/0 0.25/0.235 0.5/0.51 0.75/0.775 1/1',eq=saturation=1.08:contrast=1.04,"
          "colorbalance=rm=0.015:gm=0.003:bm=-0.015")
S_NUIT = "curves=all='0/0 0.25/0.24 0.5/0.51 0.75/0.77 1/1',eq=saturation=1.05:contrast=1.03"
S_REEL = "curves=all='0/0 0.25/0.24 0.5/0.505 0.75/0.765 1/1',eq=saturation=1.04:contrast=1.02"
# « ancien » : l'étalonnage des vidéos 01 v1/v2 et 02-04 v1 (teal des références, jugé « froid, bleu » par le client)
A_JOUR = ("curves=all='0/0.02 0.25/0.19 0.5/0.45 0.75/0.72 1/0.92',eq=saturation=0.78:contrast=1.03,"
          "colorbalance=rs=0.01:bs=0.03:rh=0.03:bh=-0.02,vignette=PI/4.8")
A_NUIT = ("curves=all='0/0 0.25/0.16 0.5/0.42 0.75/0.70 1/0.90',eq=saturation=0.72:contrast=1.05,"
          "colorbalance=rs=-0.01:bs=0.04:rh=0.04:gh=0.01:bh=-0.03,vignette=PI/4.5")
A_REEL = ("curves=all='0/0.02 0.25/0.20 0.5/0.46 0.75/0.73 1/0.93',eq=saturation=0.80:contrast=1.03,"
          "colorbalance=rs=0.0:bs=0.03:rh=0.02:bh=-0.02,vignette=PI/4.8")
LOOKS = {"standard": (S_JOUR, S_NUIT, S_REEL), "naturel": (N_JOUR, N_NUIT, N_REEL), "intermediaire": (I_JOUR, I_NUIT, I_REEL),
         "chaud": (C_JOUR, C_NUIT, C_REEL), "ancien": (A_JOUR, A_NUIT, A_REEL)}


def look_grade(look, rush):
    """filtre de la variante `look` pour un rush (numéro DJI « 0003 » ; autre nom = vidéo réagie)"""
    j, n, r = LOOKS[look]
    return j if rush in JOUR else n if rush in NUIT else r


# ---- ÉTALONNAGE RETENU (2026-10-16, l'utilisateur : « on va partir sur un truc entre standard et naturel ») -----------------------
# chaque réglage à mi-chemin entre « standard » (type YouTube) et « naturel » : image propre et lumineuse, à peine réchauffée,
# vignettage très léger, plus aucun effet sombre / délavé. C'est le défaut de grades() et de bake_band.py.
G_JOUR = ("curves=all='0/0.0025 0.25/0.2375 0.5/0.5025 0.75/0.7625 1/0.9925',eq=saturation=1.015:contrast=1.03,"
          "colorbalance=rs=0.01:bs=-0.005:rm=0.02:gm=0.004:bm=-0.02:rh=0.01:bh=-0.01,vignette=PI/7.5")
G_NUIT = ("curves=all='0/0 0.25/0.235 0.5/0.5 0.75/0.7575 1/0.99',eq=saturation=0.99:contrast=1.025,"
          "colorbalance=rs=0.01:bs=-0.0025:rm=0.01:bm=-0.01:rh=0.01:bh=-0.0075,vignette=PI/7.5")
G_REEL = ("curves=all='0/0.0025 0.25/0.24 0.5/0.5 0.75/0.7575 1/0.9925',eq=saturation=0.995:contrast=1.02,"
          "colorbalance=rs=0.005:rm=0.005:bm=-0.005:rh=0.005:bh=-0.005,vignette=PI/7.5")
LOOKS["retenu"] = (G_JOUR, G_NUIT, G_REEL)

# ---- compensation du rendu (mesurée le 2026-10-16 sur la vidéo 01 : bande cam.mp4 contre rendu HyperFrames, 11 images) -------------
# Le rendu (navigateur) baisse le rouge et le bleu dans les tons clairs (jusqu'à -6/255 vers 200) et remonte un peu le vert dans
# les noirs (+2) : légère dominante verte sur la peau et le ciel. bake_band.py applique en dernier la courbe inverse, à toutes les bandes.
RENDU = "curves=r='0.000/0.000 0.125/0.129 0.251/0.252 0.376/0.382 0.502/0.512 0.627/0.642 0.753/0.775 0.878/0.898 1.000/1.000':g='0.000/0.000 0.125/0.118 0.251/0.244 0.376/0.373 0.502/0.500 0.627/0.625 0.753/0.753 0.878/0.876 1.000/0.996':b='0.000/0.000 0.125/0.129 0.251/0.253 0.376/0.380 0.502/0.510 0.627/0.640 0.753/0.772 0.878/0.895 1.000/1.000'"
