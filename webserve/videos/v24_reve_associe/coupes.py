"""Vidéo 24 — script 24 : « Cette nuit, j'ai fait un rêve qui m'a fait réaliser que sans mon associé… comment trouver l'associé qui te
   fera avancer 10 fois plus vite ». Rush 0069 (paysage 4K, appartement de nuit, assis face caméra).
   Dérush bout par bout : travail/derush/bouts_0069.txt (seuil -24). Retiré : « C'est… » (0,5 s), un bruit (2,4 s), « Cette nuit j'ai
   fait… » (7,6 s) ; « Donc je veux que tu scannes ton entourage et que tu trouves… » (1re prise, 41,7 s) ; « Donc je vais t'ex… » (30,4-31,2 s : reprise CACHÉE, Whisper étirait « t'expliquer » ; écoute isolée + profil, 04/11).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v24_reve_associe/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0069", 10.10, 23.74, "Cette nuit, j'ai fait un rêve qui m'a fait réaliser que sans mon associé, mon business à plus de 6 chiffres par mois se serait crashé depuis bien longtemps, et je serais peut-être au fond du trou aujourd'hui. Mais en même temps, travailler avec le mauvais associé, ça a ruiné la vie de plusieurs millions de personnes."),
    ("0069", 31.30, 34.29, "Je vais t'expliquer comment trouver l'associé qui te fera avancer 10 fois plus vite."),
    ("0069", 43.71, 60.80, "Donc je veux que tu scannes ton entourage et que tu trouves la personne qui a plus d'ambition que toi, qui n'a pas d'ego, qui n'a pas l'argent dans le cœur, qui n'a aucune grosse addiction et qui a déjà eu des grosses victoires dans sa vie hors business. Aussi simple que ça."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0069": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
