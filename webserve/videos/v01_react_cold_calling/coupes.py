"""Vidéo 01 — script 1 : réaction au reel d'Evan (@evann.chatraix, fichier dans webserve/react vidéo/, lien travail/evan/evan_reel.mp4).
   v2 (2026-10-16, demandé : « pour la vidéo insta, on doit voir la vidéo aussi ») : le 1er morceau est le reel lui-même (image +
   son propre) ; il est synchronisé avec le rush 0001 : rush = reel + 8,94 s (mesuré deux fois par corrélation), ce qui permet de
   couper sur les vraies réactions du présentateur.
   Rush 0001 (vertical, Monaco, de jour sous un arbre) : 9,07-27,41 s = la vidéo d'Evan jouée par le téléphone (il la regarde ;
   8,3-9,0 s = fin d'une boucle précédente, à ne pas prendre ; la boucle repart à 27,75 s),
   puis sa réaction face caméra. Prises mesurées avec kit/takes.py (KIT_VAD_DB=-24 : bruit de fond extérieur).
   Lancer depuis la racine du projet :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v01_react_cold_calling/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_NUIT, G_REEL, grades     # étalonnages communs (v2 « plus chaud » : retour client du 2026-10-16)

e = mkedl(VID, [
    ("0001",   9.07,  27.41, "(remplacé ci-dessous par le reel d'Evan)"),
    ("0001",  38.84,  48.46, "Vous ne vous rendez pas compte à quel point la technique qu'il vient de révéler, elle est surpuissante, mais pas exactement dans la forme dans laquelle lui il l'a présenté. Lui il dit ça comme ça parce que c'est contre-intuitif et que ça fait réagir les gens."),
    ("0001",  57.41,  63.71, "Mais derrière ça se cache une très grosse leçon en vente. Il a mis son interlocuteur en face de son problème."),
    ("0001",  64.19,  68.90, "Et en cold calling, j'ai dû faire exactement la même chose pour générer des dizaines de milliers d'euros sur le modèle agence."),
    ("0001",  76.55,  82.03, "Mais la grande différence, c'est que j'ai dû apprendre à faire ça en un seul appel de 20 secondes, 30 secondes, 40 secondes."),
    ("0001",  96.74, 101.42, "Et surtout, j'ai dû apprendre à faire ressortir le problème de mon interlocuteur en posant des questions"),
    ("0001", 101.80, 103.39, "pour qu'il me les révèle lui-même."),
    ("0001", 109.73, 111.43, "Et ça, c'est un exercice qui est tout à fait différent"),
    ("0001", 111.89, 116.20, "et ça permettrait derrière d'apporter la solution pour laquelle il me payait par la suite.", 0.35),
])
# webserve : étalonnage par décor (jour délavé / nuit sombre), la vidéo d'Evan passe par le haut-parleur du téléphone
e["grade"] = G_JOUR
e["grades"] = grades()
# 1er morceau = le reel d'Evan, de 0 (il parle dès la 1re image) à 18,52 s (« explosait » finit à 18,38 ; sa boucle ne repart qu'après 18,65)
e["segments"][0].update({"src": "webserve/travail/evan/evan_reel.mp4", "in": 0.0, "frames": round(18.52 * 30), "evan": True,
                         "text": "[reel d'Evan] J'en suis pas fier mais j'ai les couilles de l'assumer. … mon nombre de rendez-vous, il explosait.",
                         "pre": "volume=-4.3dB"})          # reel -14,3 LUFS, voix du présentateur -18,6 : même niveau
e["grades"]["evan_reel"] = G_REEL
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
