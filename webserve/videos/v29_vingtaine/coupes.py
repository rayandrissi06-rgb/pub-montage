"""Vidéo 29 — script 29 (reel DepYm6_BI9E copié en français) : « Mon objectif dans ma vingtaine, c'est d'en faire le maximum… je pourrais
   plus revenir en arrière… qui te pousse à viser plus… Bon, je vais dormir là les gars, dans une villa incroyable, bonne nuit à vous ».
   Rush 0075 (paysage 4K, appartement de nuit, assis à la table face caméra). Dérush bout par bout : travail/derush/bouts_0075.txt
   (seuil -21,5) ; écoutes isolées : travail/derush/ecoutes_1102f.txt.
   Retiré : « Un bon objectif. / Mon objectif dans ma vingtaine, c'est d'en faire le max. » ; « C'est ça que je veux. » (1re) ; « Mais… /
   Mais déjà… / Déjà… » ×3 ; « Une fois que j'ai été exposé à ce mo(nde)… » ×3 (gardée : la dernière, 92,2 s) ; « Je sors / Je savais,
   je savais / C'est à ce moment-là que j'ai su que je devais y arriver, que je… » (gardée : 131,8 s, complète) ; « Et je me suis dit… » ;
   « Ma vie a commencé à devenir brillante et j'ai su… » (1re) ; « Donc au fond tout. » ; « Qui pousse. » ; « qui te pousse à viser
   plus, à vouloir plus, et putain, à tout déchirer » (2e prise, avec un juron : gardée la 1re, sans) ; « Bon, je vais dormir là » ×2.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v29_vingtaine/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0075", 6.74, 17.60, "Mon objectif dans la vingtaine, c'est d'en faire le maximum pour que ma trentaine, ma quarantaine, ma cinquantaine valent le coup d'être vécues, d'avoir des enfants qui me respectent, d'avoir une femme qui respecte ce que j'ai accompli."),
    ("0075", 25.12, 33.78, "C'est ça que je veux, il n'y a rien que je veux plus que ça. Et ce que je fais maintenant, ça me prépare pour le futur. Donc quand des gens viennent me demander pourquoi je fais ce que je fais,"),
    ("0075", 47.13, 55.83, "déjà, qu'est-ce qu'il y a d'autre à faire ? J'ai déjà fait trop de choses, j'ai déjà vu trop de choses, je ne peux plus revenir en arrière. Même si je le voulais, je ne pourrais plus revenir en arrière."),
    ("0075", 92.12, 98.79, "Une fois que j'ai été exposé à ce monde, que j'ai vu qu'il y avait des gens qui réussissaient beaucoup mieux que moi, que j'ai vu qu'il y avait des gens qui avaient la vie que je rêvais d'avoir,"),
    ("0075", 131.70, 135.10, "c'est à ce moment-là que j'ai su que je voulais y arriver, que je devais y arriver."),
    ("0075", 146.56, 151.56, "Et j'étais persuadé que j'allais trouver comment faire. Puis je m'en suis rapproché, grandement rapproché."),
    ("0075", 160.65, 169.20, "Ma vie a commencé à devenir brillante, et j'ai su, et je sais, que ce qui va venir par la suite va être encore plus brillant, encore plus incroyable, et que ça vaut le coup fois mille."),
    ("0075", 181.99, 187.90, "Donc au fond, tout ça, c'est comprendre qui tu es, comprendre de quoi tu as besoin pour déclencher ce truc en toi,"),
    ("0075", 197.69, 200.63, "qui te pousse à viser plus, à vouloir plus et à tout déchirer."),
    ("0075", 220.79, 225.00, "Bon, je vais dormir là, les gars, dans une villa incroyable. Bonne nuit à vous."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0075": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
