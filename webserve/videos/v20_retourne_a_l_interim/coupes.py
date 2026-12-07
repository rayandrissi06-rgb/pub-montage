"""Vidéo 20 — script 20 (reel de Hamza Yacoubi refait « à sa sauce », sans script ; tournage du 02/11) : « Retourne à l'intérim… là où est ta vraie place… Il est 2 heures du matin… nous, on est
   faits pour ça… tu nous laisses gérer ça ». Rush 0064 (paysage 4K, appartement de nuit, assis face caméra ; fond -33 : la clim).
   Dérush bout par bout : travail/derush/bouts_0064.txt (seuil -20).
   Retiré : 1re prise du début (0,3 s : le rush démarre sur la parole) ; « là où il y a… » (7,6 s, abandonné) ; « Là où est ta vraie
   place (finalement) / laisse-nous… / On a les… / La route est… » ×7 ; « Je me demande à ce que je… / Est-ce que je suis bien ? » ;
   « Est-ce que je n'aurais peut-être pas dû… » (71,2 s, abandonné : repris à 73,1) ; « Puis d'un coup… » ×2 ; « Nous on est faits pour
   ça mon frérot, si c'est pas… » ; « Viens, on… » ; « questions, questions » (94,93-95,85 s : répétés, on n'en garde qu'un, règle zéro doublement) ; la dernière prise de « Viens, on gagne… » (plus bas).
   Gardé : « Retourne à l'intérim, retourne à l'intérim, retourne à ton vrai travail » (répétition VOULUE, comme le reel copié « Va à
   l'intérim… Va à l'intérim » ; sous-titrée en entier).
   Raccords : « …retourne à l'école, | là où est ta vraie place » (4e prise du début + 7e de la suite) ; « …pas dû faire ça ? | Est-ce que
   j'aurais peut-être pas dû écouter lui ou lui ? » (creux à -38 dBFS à 71,13 s, fond de la pièce -40).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v20_retourne_a_l_interim/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0064", 3.93, 7.55, "Retourne à l'intérim, retourne à ton vrai travail et retourne à l'école,"),
    ("0064", 35.61, 55.45, "là où est ta vraie place finalement. Laisse-nous, nous, sur le terrain. On est solides, on a des nerfs à toute épreuve. Il est 2 heures du matin, je suis en train de tourner du contenu. À 3 heures du matin, j'aurai un appel de vente. Peut-être que je vais le close, si je le close je vais être content, demain je vais bien commencer ma journée, je vais peut-être enchaîner, je vais peut-être gagner 10 000 euros, demain je vais être hyper content. Peut-être que trois jours après, je vais gagner 0 euro pendant les trois jours, et d'un coup je remets en question toute ma vie."),
    ("0064", 59.50, 65.68, "Je me demande si je fais bien de faire du business, est-ce que ça va ? Est-ce que mon business va durer sur le long terme ? Est-ce que dans 5-10 ans, je serai toujours là ?"),
    ("0064", 67.99, 71.13, "Est-ce que mon business model, c'est le meilleur ? Est-ce que je n'aurais peut-être pas dû faire ça ?"),
    ("0064", 73.00, 75.14, "Est-ce que j'aurais peut-être pas dû écouter lui ou lui ?"),
    ("0064", 80.10, 84.65, "Puis d'un coup, je me prends pour le loup de Wall Street. Ensuite, je me demande si je suis vraiment fait pour l'entrepreneuriat."),
    ("0064", 92.04, 94.93, "Nous, on est faits pour ça, mon frère. Si tu doutes, si tu as des questions,"),
    ("0064", 95.85, 98.79, "c'est pas fait pour toi. Mets-toi sur le côté, mets-toi à gauche."),
    ("0064", 100.45, 103.15, "Viens, on gagne du temps, tu nous laisses gérer ça."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0064": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
