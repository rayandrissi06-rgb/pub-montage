"""Vidéo 28 — script 28 : « J'ai fait 92 000 euros le mois dernier, il y a 4 ans je travaillais à Carrefour… 3 signes qui montrent que tu
   es fait pour entreprendre et rien d'autre ». Rush 0073 (paysage 4K, appartement de nuit, assis à la table face caméra).
   Dérush bout par bout : travail/derush/bouts_0073.txt (seuil -21).
   Retiré : « J'ai… / J'ai fait / J'ai fait 82… / J'ai fait 92 000 euros le mois dernier, il y a 4… » ; « Pourquoi ? » (28,2 s, tout
   bas) ; « Et au cours de mon évolution… » ×7 (gardée : la dernière, complète) ; « Numéro 1, tu n'aimes pas… » et « Le premier signe,
   c'est que tu n'aimes pas que… » ×2 ; « 2. Ça te tue de recevoir des ordres, mais… » (1re prise).
   Gardé : « Mais tu es vraiment prêt à gagner moins d'argent pour être plus libre » après « …pour être plus libre » : insistance voulue
   (« mais VRAIMENT prêt »), pas une reprise.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v28_92k_carrefour/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0073", 24.92, 28.12, "J'ai fait 92 000 euros le mois dernier. Il y a genre 4 ans, je travaillais à Carrefour."),
    ("0073", 59.74, 64.28, "Et au cours de mon évolution, j'ai remarqué trois signes qui montrent que tu es fait pour entreprendre, et rien d'autre."),
    ("0073", 80.27, 91.72, "Le premier signe, c'est que tu détestes l'idée que ton temps a une valeur fixe. Par exemple, quand tu es salarié, une heure de ton temps vaut par exemple 11 euros, et dans six mois, tu sais que ce sera la même chose. Mais toi, ça, ça te dérange, ça te fait mal."),
    ("0073", 98.34, 111.29, "2. Ça te tue de recevoir des ordres. Pas ça te dérange : ça te tue. Au plus profond de toi, tu sens que tu n'es pas à ta place et que recevoir des ordres, c'est pas fait pour toi, c'est pas normal, c'est pas quelque chose que tu supporterais sur le long terme."),
    ("0073", 113.97, 121.30, "Et le dernier signe, c'est que tu es prêt à gagner moins d'argent pour être plus libre. Mais tu es vraiment prêt à gagner moins d'argent pour être plus libre."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0073": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
