"""Vidéo 27 — rush 0072 : « Au lieu d'acheter un appartement… investissez dans votre cerveau ». Probablement le script 27 (« copier [le reel
   Dc5vzUZNcMv] et adapter au format tablette » : aucun autre rush ne lui correspond ; tourné face caméra, sans tablette) — À CONFIRMER.
   Rush 0072 (paysage 4K, appartement de nuit, assis face caméra ; improvisé). Dérush bout par bout : travail/derush/bouts_0072.txt
   (seuil -21,5) ; retranscription par fenêtres : travail/derush/ecoutes_1102f.txt.
   Retiré : « Investez ! / Investissez, investissez dans votre… » (gardé : « Investissez dans votre cerveau », 10,2 s) ; « Ton
   appartement qui (est)… » ×3 ; « Et en fait le psy… » (44,4 s) ; « Ce que je veux dire… / Donc en fait… » ×3 ; « Ton ass… » (59,5 s,
   abandonné : « …à l'ère du numérique, | ta ressource, ta valeur, c'est ton cerveau ») ; « Et tu ferais mieux d'investir tous les sous »
   (1re prise, 64,9 s).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v27_investis_cerveau/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0072", 0.22, 6.30, "Au lieu d'acheter un appartement, au lieu d'acheter des locaux ou un actif si vous êtes un entrepreneur, faites plutôt ça :"),
    ("0072", 10.07, 11.50, "investissez dans votre cerveau."),
    ("0072", 11.66, 18.95, "Parce qu'en fait aujourd'hui, le modèle économique à l'ancienne, oui, j'achète de l'immobilier, oui, là, tu te sécurises, mais c'est pas comme ça que tu vas faire de l'argent."),
    ("0072", 23.43, 28.45, "Ton appartement que tu vas mettre 20 ans à payer, qui te rapporte quelques pourcents et qui t'a coûté 300 000 euros,"),
    ("0072", 28.43, 44.27, "en fait aujourd'hui, il y a un petit de 17 ans qui arrive à côté, il paye 10 000 euros un mec qui est au top, un mec qui est tout en haut de la pyramide et qui fait 500 000 euros par mois, il lui donne ses connaissances,"),
    ("0072", 46.04, 49.55, "en fait le petit se retrouve à faire 50 000 euros par mois 5 mois plus tard."),
    ("0072", 56.14, 58.70, "Donc en fait, aujourd'hui, plus que jamais, à l'ère du numérique,"),
    ("0072", 61.40, 64.70, "ta ressource, ta valeur, c'est ton cerveau, d'accord ?"),
    ("0072", 69.47, 74.05, "Et tu ferais mieux d'investir tous tes sous dedans plutôt que de les mettre dans des actifs physiques."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0072": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
