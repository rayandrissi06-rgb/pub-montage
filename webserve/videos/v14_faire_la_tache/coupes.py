"""Vidéo 14 — script 14 : « Te préparer à faire la tâche, c'est pas faire la tâche… La seule façon de faire cette tâche, c'est de faire
   cette tâche » (texte du reel d'Evan, react vidéo/« Le seul moyen de faire ce truc… », dit face caméra). Dossier nommé v14_faire_la_tache
   (v14_vlog_ryan = l'ancienne vidéo 14 tirée du rush 0014, sans rapport).
   Rush 0020 (paysage 4K, appartement de nuit, assis face caméra). Dérush bout par bout : travail/derush/bouts_0020.txt (seuil -36,5).
   Retiré : « Te préparer. / Te préparer à faire la tâche, c'est pas faire la tâche. » (1re prise, redite au début de la suivante) ;
   « Tu vas détester parce que… » et la prise 41,4-45,2 s (inintelligible en écoute isolée : on garde « Te détester… » de 35 s
   et « Détester ceux qui ont fait le truc… » de 45,3 s) ; « Lire comment faire la tâche, c'est… » ×3 et la prise « …c'est toujours pas fait là » ;
   « La… / La seule… » et « La seule façon, » (81,5-82,3 s : reprise CACHÉE juste avant « La seule façon de faire cette tâche », écoute isolée).
   Écarts au script : « Fantasmer sur toute l'admiration… » pas tourné ; il dit « Te bloquer du temps », « Te faire une to-do list ».
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v14_faire_la_tache/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0020", 18.54, 27.40, "Te préparer à faire la tâche, c'est pas faire la tâche. Te bloquer du temps pour faire le truc, c'est pas faire le truc. Te faire une to-do list pour faire le truc, c'est pas faire le truc. Dire à tout le monde que tu vas faire la tâche, ce n'est pas faire la tâche."),
    ("0020", 34.95, 37.50, "Te détester parce que t'as pas fait le truc, c'est pas faire le truc."),
    ("0020", 45.31, 47.62, "Détester ceux qui ont fait le truc, c'est pas faire le truc."),
    ("0020", 66.59, 71.10, "Lire comment faire la tâche, c'est pas faire la tâche. Lire comment les autres ont fait la tâche, c'est toujours pas faire la tâche."),
    ("0020", 82.42, 85.66, "La seule façon de faire cette tâche, c'est de faire cette tâche."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0020": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
