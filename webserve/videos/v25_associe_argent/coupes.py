"""Vidéo 25 — script 25 : « Personne n'est assez courageux pour le dire… sans mon associé, j'aurais jamais réussi… tout le monde pense
   que l'argent rend heureux… l'argent, c'est la meilleure des choses, mais uniquement si tu as un bon entourage ».
   Rush 0070 (paysage 4K, appartement de nuit, assis face caméra). Dérush bout par bout : travail/derush/bouts_0070.txt (seuil -23,5).
   Retiré : « Personne… » ×6 ; « Tout. / Tout le monde. » ; « C'est de la merde. » redit tout bas (32,9 s) ; « J'ai 21 ans. / Je vais en
   tenir… » ; « J'ai mangé » ; « Toutes les… / Toutes les expériences incroyables que j'ai vécues grâce à l'argent » (1re prise, 101 s) ;
   « J'vois » marmonné après la dernière phrase (136,7 s).
   Écarts au script : « une réussite de merde empoisonnée » (script : « réussite empoisonnée ») ; « J'ai 21 ans et… », « je refais deux
   fois des pays dans la même année », « top 0,01 % » (script : 0,1 %) ajoutés au tournage.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v25_associe_argent/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0070", 14.54, 23.77, "Personne n'est assez courageux pour le dire, mais moi je vais le dire haut et fort : sans mon associé, j'aurais jamais réussi, déjà. Et même si j'avais réussi, ça aurait été une réussite de merde empoisonnée dont je veux absolument pas."),
    ("0070", 29.53, 32.80, "Tout le monde pense que l'argent, ça rend heureux, alors que c'est de la merde."),
    ("0070", 45.27, 53.15, "J'ai 21 ans et j'ai conduit toutes les plus grosses voitures du monde. Toutes les plus grosses voitures du monde que tu peux imaginer dans ta tête, je les ai toutes conduites. Toutes."),
    ("0070", 55.70, 61.58, "J'ai fait le tour du monde à 20 ans. Je suis encore en train de faire le tour du monde. Je refais deux fois des pays dans la même année."),
    ("0070", 67.07, 75.84, "J'ai mangé dans les meilleurs restaurants, j'ai dormi dans les plus grands palaces, j'ai dormi dans les plus grandes villas. J'ai absolument tout fait, tout essayé, tout vécu."),
    ("0070", 83.12, 93.35, "Donc je sais ce que je vous dis. L'argent, c'est la meilleure des choses, mais uniquement si tu as un bon entourage, un bon lien avec ta famille, si tu as des amis en or avec qui profiter de tout ce que l'argent a à t'offrir."),
    ("0070", 106.39, 114.64, "Toutes les expériences incroyables que j'ai vécues grâce à l'argent, c'était dingue parce que j'étais avec mes meilleurs potes. Avoir tout ce luxe tout seul, c'est un cauchemar."),
    ("0070", 118.80, 136.62, "Et même aujourd'hui, en étant dans le top 0,01 % financièrement, des fois, je passe mes meilleures soirées dans des vieilles voitures avec mes potes, à tourner avec un fast-food, à parler de tout et de rien, plutôt que tout seul ou avec des filles qui servent à rien dans les meilleurs restos de Monaco."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0070": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
