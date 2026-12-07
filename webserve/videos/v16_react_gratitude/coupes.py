"""Vidéo 16 — script 16 : réaction au reel d'Evan (evann_chatraix) sur la gratitude (« Nourris un homme pendant 99 jours… une petite
   mesure de riz crée la gratitude, une grande crée la rancune »), fichier reçu le 04/11 : webserve/react vidéo /16 - Evan gratitude…,
   lien travail/react_sources/evan_gratitude.mp4 (46,1 s, -14,2 LUFS).
   Rush 0023 (paysage 4K, salon de nuit, assis à la table, téléphone) : le reel joué par le téléphone à 37,95-84,1 s (rush = reel + 37,951,
   kit_ws/synchro_son.py), puis sa réaction ; la fin de sa dernière phrase est dans le rush 0024 (« que celui qui a tout… »).
   Dérush bout par bout : travail/derush/bouts_0023.txt / bouts_0024.txt (seuil -34) ; écoutes isolées : travail/derush/ecoutes_reacts_1105.txt.
   Retiré : « Là, ce qu'il dit, c'est la plus grosse leçon de vie… » (dit PENDANT le reel, par-dessus son son) ; « C'est parti ! » ;
   « Mais plutôt de la gratitude… » (1re prise, collée : la 2e repart à 105,68 après un vrai silence) ; « C'est-à-dire que quelqu'un qui
   n'a rien, mais qui a conscience de tout » (1re prise) ; « Qui tous les jours exprime de la gratitude, entre le fait… » (abandonné) ;
   « Ok. » ; 0024 « Celui qui a tout, mais qui ne s'en rend pas compte » (1re prise).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v16_react_gratitude/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, G_REEL, grades     # étalonnage retenu, version « nuit » (salon en LED chaudes)

REEL = "webserve/travail/react_sources/evan_gratitude.mp4"
REEL_TXT = "[reel d'Evan] " + "Frappe un homme tous les jours pendant 99 jours, arrête au centième, il te remerciera. Nourris un homme tous les jours pendant 99 jours, puis arrête au centième, il te détestera. J'adore cette phrase. Même homme, réaction opposée. Et il y a un proverbe chinois qui a expliqué pourquoi il y a 100 ans. Ça dit qu'une petite mesure de riz créait la gratitude et une grande créait la rancune. Quand un homme affamé reçoit le peu de riz que tu lui as laissé de côté, tu lui sauves la vie. Donc quand il te dit merci, il le pense vraiment. Mais donne-lui-en beaucoup tous les jours et petit à petit, ça arrête d'être un cadeau. Ça devient la norme et maintenant, il s'y attend. Le premier jour où tu lui en donnes un peu moins, dans sa tête, tu ne l'as pas aidé, tu l'as volé. Les gens ne ressentent pas le niveau de ce qu'ils reçoivent, ils ressentent le changement. Alors tout ce qui est bien mais qui reste constant devient invisible. La gentillesse qui ne s'arrête jamais, c'est elle qu'on arrête de voir. Et c'est exactement pour ça que les gens qui sont toujours là pour toi, ce sont ceux que tu remercies le moins. Ils sont devenus ta norme."   # transcription du reel (travail/derush/reels_1105.txt)
e = mkedl(VID, [
    ("0023", 38.0, 84.0, REEL_TXT),            # remplacé ci-dessous par le reel lui-même
    ("0023", 89.74, 100.60, "Là, ce dont Evan parle dans ce reel, c'est extrêmement important de le comprendre. Et moi, ça a tout changé dans mon niveau de bonheur dans ma vie. J'ai compris que ton niveau de bonheur ne dépendait pas des bienfaits que la vie te donnait,"),
    ("0023", 105.62, 108.50, "mais plutôt de la gratitude que tu exprimes pour ces bienfaits-là."),
    ("0023", 111.58, 114.60, "C'est-à-dire que quelqu'un qui n'a rien, mais qui a conscience de tous ces bienfaits,"),
    ("0023", 118.10, 123.06, "qui tous les jours exprime de la gratitude, rien qu'envers le fait d'avoir la vue, qui est un bienfait énorme, ici,"),
    ("0023", 123.12, 124.18, "mais il sera plus heureux"),
    ("0024", 5.83, 11.76, "que celui qui a tout, mais qui n'exprime aucune gratitude, et qui cherche toujours plus loin, et qui regarde toujours ceux qui ont plus que lui."),
], lead=0.0, tail=0.0)
e["segments"][-1]["pre"] = "volume=2.8dB"      # 0024 -33,7 LUFS, 0023 -30,9 : même niveau
e["grade"] = G_NUIT
e["grades"] = grades({"0023": G_NUIT, "0024": G_NUIT, "evan_gratitude": G_REEL})
# 1er morceau = le reel lui-même (image + son propre), en entier
e["segments"][0].update({"src": REEL, "in": 0.0, "frames": round(46.05 * 30), "reel": True, "text": REEL_TXT,
                         "pre": "volume=-16.7dB"})   # reel -14,2 LUFS, voix du rush 0023 -30,9 LUFS : même niveau
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
