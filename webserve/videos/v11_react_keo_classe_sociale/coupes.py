"""Vidéo 11 — script 11 : réaction au reel « Kéo se fait arrêter sur les Champs avec sa SVJ ?? » (« Ils étaient gentil.mp4 » dans
   webserve/react vidéo/, lien travail/react_sources/keo_svj.mp4 — musique seule, pas de paroles) : « les entrepreneurs en ligne, la
   nouvelle classe sociale avec le plus gros pouvoir d'achat ».
   Rush 0051 (paysage 4K, hall de l'hôtel en fin de journée, lumière orangée) : 0-21 s il regarde le reel sur son téléphone, 22-57 s
   discussion hors sujet (« je finis ma vidéo »), puis sa réaction avec plusieurs reprises.
   Dérush bout par bout : travail/derush/bouts_0051.txt ; écoutes isolées : travail/derush/ecoutes_v11*.txt ; raccords montés :
   travail/derush/raccords_v11.txt. Points de coupe = instants RÉELS dans un vrai silence (mkedl lead=0, tail=0).
   Retiré (faux départs et reprises) : « Ça c'est Kéo qui a ramené sa SVJ » ×2 ; « …de notre génération et de notre… de notre
   génération… » (on garde « …les plus avancés » + son dernier départ « de notre génération d'entrepreneurs en ligne ») ; « Mais c'est
   vrai que ça me… » ×2 ; « En fait, c'est que les autres… » ; le 1er « sur les… » ; « Et c'est vrai qu'aujourd'hui, un mec qui a un
   business en ligne, là… » ; « 5-6 fois de plus… Ils ont… » ; le 1er « sans que… ».
   Gardé : « la classe sociale, la nouvelle classe sociale » (il se reprend à l'intérieur de la phrase, sans pause pour couper proprement).
   APRÈS le resserrage (seuil -17), bornes retouchées avec webserve/kit_ws/ajuster_bornes.py (ne pas relancer coupes.py sans les refaire) :
   « je suis » (pause 112,45-112,84 rendue), « c'est que les mecs » (126,85), « sans que » (170,72), fin 172,95.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v11_react_keo_classe_sociale/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_REEL, grades     # étalonnage retenu « entre standard et naturel »

REEL = "webserve/travail/react_sources/keo_svj.mp4"
e = mkedl(VID, [
    ("0051", 3.0, 18.0, ""),   # remplacé ci-dessous par le reel lui-même (musique seule : aucun mot attendu)
    ("0051", 79.80, 85.55, "Alors ça, c'est Kéo qui a ramené sa SVJ en France. Et bon, là, c'est à l'extrême. Kéo, c'est un des mecs les plus avancés"),
    ("0051", 91.55, 93.60, "de notre génération d'entrepreneurs en ligne."),
    ("0051", 100.15, 124.85, "Mais c'est vrai que ça me fait penser à quelque chose que je remarque dans ma vie de tous les jours, c'est qu'en fait aujourd'hui, la classe sociale, la nouvelle classe sociale qui a le plus gros pouvoir d'achat, pour moi, c'est nous, les entrepreneurs en ligne. C'est-à-dire que moi, quand je sors dans ma vie de tous les jours, je côtoie des très beaux endroits, je suis tout le temps dans des très beaux hôtels. Tous ceux que je vois dépenser énormément d'argent, des milliers d'euros par jour pendant une semaine, deux semaines, surtout quand on est en vacances, etc."),
    ("0051", 126.80, 132.85, "C'est que les mecs qui ont des business en ligne, ou alors des mecs qui ont 60, 70 ans, qui ont des entreprises, qui ont tout arraché"),
    ("0051", 133.95, 135.40, "sur les 40 dernières années."),
    ("0051", 144.22, 146.60, "C'est vrai qu'aujourd'hui, la plupart des mecs qui ont des business en ligne, ils ont"),
    ("0051", 150.37, 152.85, "10, 15 fois plus de pouvoir d'achat que par exemple un médecin."),
    ("0051", 159.70, 165.54, "Un médecin ou un avocat ne pourra pas se permettre de dépenser des 5000, 6000, 15000 euros par jour en vacances pendant une semaine,"),
    ("0051", 170.75, 172.95, "sans que ça le mette en danger financièrement."),
], lead=0.0, tail=0.0)
e["grade"] = G_JOUR
e["grades"] = grades({"0051": G_JOUR, "keo_svj": G_REEL})
# 1er morceau = le reel lui-même (image + musique propre), en entier (15,6 s)
e["segments"][0].update({"src": REEL, "in": 0.0, "frames": round(15.50 * 30), "reel": True,
                         "text": "[reel de Kéo : musique, pas de paroles]", "pre": "volume=-5dB"})   # reel -14 LUFS (musique), voix -18,5
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
