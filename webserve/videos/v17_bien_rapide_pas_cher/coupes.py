"""Vidéo 17 — script 17 (« plagiat » du reel DZxHxZ6OCsN) : « Tu peux avoir quelque chose de bien et de pas cher, mais… — c'est une
   psychologie que tu peux utiliser en vente… À vous de me dire ». Rush 0060 (paysage 4K, appartement de nuit, debout dans le salon,
   iPad et stylet en main : l'écran ne se voit pas, il n'y a pas d'enregistrement d'écran ; le script ne demande pas le format tablette).
   Dérush bout par bout : travail/derush/bouts_0060.txt (seuil -22).
   Retiré : « Tu peux avoir… » ×4 ; « Quand on prospecte… / Quand ton prospect est ex… » ; « Tu peux tout simplement lui demander… »
   ×2 (gardée : la 3e, complète) ; « Parce que… / Parce que si… » ×4 ; « Alors du coup, vous choisissez quelque chose de pas cher ? »
   (1re prise).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v17_bien_rapide_pas_cher/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0060", 37.89, 50.47, "Tu peux avoir quelque chose de bien et de pas cher, mais je peux t'assurer que ce ne sera pas rapide. Tu peux avoir quelque chose de bien et de rapide, mais je peux t'assurer que ce ne sera pas pas cher. Tu peux avoir enfin quelque chose de rapide et de pas cher, mais ce ne sera pas bien."),
    ("0060", 51.19, 54.10, "Et ça, c'est une psychologie que tu peux utiliser en vente,"),
    ("0060", 57.80, 62.96, "quand ton prospect est hyper focus à avoir quelque chose de pas cher, à se procurer un service qui n'est pas cher."),
    ("0060", 75.46, 82.70, "Tu peux tout simplement lui demander : est-ce que pour vous, aujourd'hui, le plus important, c'est d'avoir quelque chose de pas cher ou quelque chose de bien et de rapide par rapport à votre objectif ?"),
    ("0060", 98.14, 104.17, "Parce que si vous voulez un truc pas cher, il n'y a pas de souci. Mais alors il faudra faire un sacrifice, soit sur la qualité, soit sur la vitesse."),
    ("0060", 111.10, 116.00, "Alors du coup, vous choisissez quelque chose de pas cher ou quelque chose de bien et rapide ? À vous de me dire."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0060": G_NUIT})
e["tablettes"] = {"0060": {"src": "webserve/rush/ScreenRecording_11-02-2026 23-15-35_1.mp4", "L": 31.0}}   # format tablette : calage vérifié (travail/sync/calage.json, 04/11)
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
