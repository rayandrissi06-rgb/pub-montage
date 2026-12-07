"""Vidéo 23 — script 23 : « Il y a 3 ans, avec mon meilleur pote, on avait rien… les 3 signes que ce sera la pire décision de ta vie de
   t'associer avec quelqu'un… à bon entendeur ». Rush 0068 (paysage 4K, appartement de nuit, assis face caméra).
   Dérush bout par bout : travail/derush/bouts_0068.txt (seuil -22).
   Accroche : la DERNIÈRE prise (53,6-70,2 s), d'un seul tenant jusqu'à « Le dernier va te surprendre » (« meilleur ami » au lieu de
   « meilleur pote »). Retiré : 8 prises de l'accroche (0,4 à 52,8 s) ; « Numéro 1 » (82,5 s) ; « Et 3, enfin, ne te… » ×6 (on garde la
   dernière, suivie de « À bon entendeur »).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v23_3_signes_associe/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0068", 53.47, 70.37, "Il y a trois ans, avec mon meilleur ami, on n'avait rien, on n'avait pas un euro, on était au bout du rouleau. On s'est associé justement sur notre business, et aujourd'hui on a une agence de service, entre 90 et 120 000 euros par mois. Et je vais te donner dans cette vidéo les trois signes qui vont te montrer que ça va être la pire décision de ta vie de t'associer avec une personne. Le dernier va te surprendre."),
    ("0068", 84.16, 94.80, "Numéro 1, ne t'associe jamais avec un mec qui n'est pas un minimum fit. Pas besoin du tout que ton associé soit un athlète, mais juste si c'est quelqu'un qui est gros, qui ne prend pas soin de lui, oublie directement, ça va être une très mauvaise idée."),
    ("0068", 98.71, 104.94, "Numéro 2, ne t'associe jamais avec un mec qui n'accepte pas la critique de manière générale et qui se remet jamais en question, même dans sa vie de tous les jours."),
    ("0068", 128.60, 134.25, "Et 3, enfin, ne t'associe jamais avec un gars qui trompe sa copine ou sa femme. À bon entendeur."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0068": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
