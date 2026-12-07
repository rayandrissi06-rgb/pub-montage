"""Vidéo 08 — script 8 : « Je vais détruire tes 3 plus grosses croyances limitantes à propos de l'argent dans les 30 prochaines secondes ».
   Rush 0047 (vertical 1728×3072, hall de l'hôtel Fairmont à Monaco, de jour) : un ordinateur posé devant lui affiche un compte à
   rebours de 30 s (visible en bas à droite de l'image) ; une dizaine d'essais, la DERNIÈRE prise (266,4-304,9 s) est complète et
   d'un seul tenant : le minuteur part à « Numéro 1 » (272 s) et arrive à 0:01 quand il dit « Je vais même finir avec une seconde
   d'avance » (301 s). AUCUNE coupe à l'intérieur (elle casserait le compte à rebours).
   Dérush bout par bout : travail/derush/bouts_0047.txt ; image : travail/frames/0047/prise_264-305.jpg (une image par seconde).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v08_croyances_argent/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, grades     # étalonnage retenu « entre standard et naturel »

e = mkedl(VID, [
    ("0047", 266.40, 304.85, "Je vais détruire tes 3 plus grosses croyances limitantes à propos de l'argent dans les 30 prochaines secondes. Numéro 1, tu penses pouvoir t'enrichir en investissant ton argent, alors que personne ne l'a jamais fait. Investir, ça ne rend uniquement les personnes qui sont déjà riches encore plus riches. Numéro 2, tu as l'impression qu'économiser ton argent te rendra riche, alors que c'est tout l'inverse. Plus tu dépenseras d'argent, plus tu en gagneras, et ça, c'est une loi universelle de l'argent dont personne ne parle. Numéro 3, tu as l'impression de ne pas être encore assez riche pour faire de la charité. La réalité, c'est que tu n'auras jamais l'impression de l'être, donc le meilleur moment pour donner, c'est maintenant. J'ai même fini avec une seconde d'avance. Abonne-toi à mon compte pour plus de vidéos comme ça."),
], lead=0.0, tail=0.0)
e["grade"] = G_JOUR
e["grades"] = grades({"0047": G_JOUR})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
