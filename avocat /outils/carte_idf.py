#!/usr/bin/env python3
"""Carte de l'Île-de-France (« avocate en Île-de-France ») pour la carte « carte » de kit_motion : les 8 départements franciliens
   (zone) et leurs voisins (contexte), contours officiels simplifiés (kit_motion/geo/departements.geojson, IGN / Etalab), épingle
   sur Paris (cabinet : Paris 16ᵉ, barreau de Paris). Réutilise la fonction build de kit_motion/geo/cartes.py (sans relancer les
   cartes des autres clients) -> avocat /img/zone.svg + zone_pts.json.
   usage (racine) : work/.venv/bin/python "avocat /outils/carte_idf.py\""""
import os
src = open("client Rayan/kit_motion/geo/cartes.py").read().split("# Maisons de Demain")[0]
ns = {"__file__": os.path.abspath("client Rayan/kit_motion/geo/cartes.py")}; exec(src, ns)
ns["R"] = "."
IDF = ["75", "77", "78", "91", "92", "93", "94", "95"]
ns["build"]("avocat ", IDF, ["60", "02", "51", "10", "89", "45", "28", "27"], {"paris": (48.8566, 2.3522)})
