"""Vidéo 03 — script 4 : « J'ai passé un an et trois mois… » (show-up rate, 3 choses, document à commenter).
   Rush 0004 (vertical, jour, esplanade de Monaco, en pied). Dernière prise complète de chaque phrase, faux départs retirés ;
   points de coupe mesurés au mot (webserve/kit_ws/mots_prise.py, KIT_VAD_DB=-24).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v03_show_up_rate/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_NUIT, G_REEL, grades     # étalonnages communs (v2 « plus chaud » : retour client du 2026-10-16)

e = mkedl(VID, [
    ("0004", 144.67, 157.02, "J'ai passé un an et trois mois à travailler sur mon business comme si ma vie en dépendait, 12 heures par jour, pour au final gagner absolument zéro euro. Et pire que ça, j'ai même perdu de l'argent dans le processus."),
    ("0004", 180.31, 192.61, "Et je te le dis honnêtement, j'ai fortement commencé à douter de moi à ce moment-là, me demander si j'étais réellement fait pour ça, me demander si mon business model me permettrait un jour de faire beaucoup d'argent. Enfin bref, j'ai tout remis en question."),
    ("0004", 231.96, 240.67, "Mais ce que j'en ai retenu, c'est que j'étais juste fou sans même m'en rendre compte. Einstein a dit que la folie, c'était de faire toujours la même chose et s'attendre à un résultat différent."),
    ("0004", 250.54, 256.21, "Je continuais encore et encore à amplifier des choses qui ne marchaient pas et ça me faisait perdre mon temps, mon énergie et mon argent."),
    ("0004", 303.67, 319.31, "Et cette chose-là qui tuait mon business, c'est sûrement la même chose qui tue le tien actuellement : c'est le show-up rate. Tu mets beaucoup de temps, d'énergie et d'argent en publicité… mais personne ne vient réellement à ces rendez-vous."),
    ("0004", 326.29, 339.45, "Tu passes ton temps à attendre les gens en visioconférence… et personne ne se présente au rendez-vous parce que tu manques de process.", -0.02),   # « process » finit à 339,45 ; petit bruit isolé à 339,58
    ("0004", 385.65, 392.73, "Maintenant, quelques années plus tard, on a 91 % de show-up rate, plus de 9 personnes sur 10 se présentent au rendez-vous qu'ils bookent dans notre agenda."),
    ("0004", 403.45, 407.91, "Et ça, alors qu'on a entre 9 et 12 appels de vente dans notre calendrier tous les jours."),
    ("0004", 428.23, 433.78, "Et ça grâce à trois choses qu'on a mises en place, et la troisième chose va absolument tout changer dans ton business si tu l'appliques vraiment."),
    ("0004", 458.41, 471.60, "Numéro 1, on contacte tous nos leads entrants en moins de 60 secondes… se fait contacter au téléphone en moins de 60 secondes."),
    ("0004", 508.66, 523.85, "Numéro 2, et ça personne n'en parle, on demande à notre prospect qu'est-ce qu'il pourrait faire de son côté… elle est propre à chacun."),
    ("0004", 526.07, 532.96, "Et c'est pour ça que demander à vos prospects ce qu'ils pourraient faire pour être sûrs à 100 % de ne pas oublier votre rendez-vous et de s'y présenter à l'heure"),
    ("0004", 540.56, 543.33, "va leur permettre d'identifier le meilleur levier dans leur manière de fonctionner,"),
    ("0004", 547.98, 551.65, "pour être sûrs à 100 % de venir, même si vous ne les relancez pas pour confirmer le rendez-vous."),
    ("0004", 570.69, 576.97, "Numéro 3, et c'est littéralement le plus important, est une personal brand mémorable. Il faut absolument que tes prospects sachent qui tu es", -0.02),
    ("0004", 579.45, 583.83, "et qu'ils soient à la limite reconnaissants de pouvoir échanger avec toi gratuitement lors d'une visioconférence."),
    ("0004", 585.75, 594.74, "Je vais te donner un exemple qui va te parler direct. Imagine que tu pouvais avoir un rendez-vous, un appel gratuit avec Hormozi dans son calendrier. Est-ce que tu penses vraiment que tu l'oublierais ?"),
    ("0004", 630.38, 636.69, "On est bien d'accord. Donc si tu as aussi cette problématique, que tu as un show-up rate en dessous des 80 %, c'est que ton business n'est pas sain."),
    ("0004", 639.30, 650.29, "Tu sens que tu brûles ton temps, ton énergie et ton argent pour ne pas en tirer le maximum de profit, le maximum de retour sur investissement : j'ai quelque chose pour toi, ne bouge surtout pas."),
    ("0004", 681.57, 686.73, "Tout ce qu'on a appris pendant ces trois dernières années en brûlant énormément de temps et des dizaines de milliers d'euros,"),
    ("0004", 693.61, 704.44, "ça a donné un enchaînement d'étapes qu'on reproduit systématiquement avant chaque rendez-vous… plus de 9 personnes sur 10 qui se présentent à nos rendez-vous"),
    ("0004", 709.30, 710.83, "alors qu'on a en moyenne 10 rendez-vous par jour."),
    ("0004", 721.72, 725.09, "Et j'ai réuni ces étapes-là dans un document extrêmement complet."),
    ("0004", 730.78, 738.78, "Et je peux te garantir que si tu les appliques une par une… au moins 9 personnes sur 10 vont se présenter à tes appels. Si tu veux que je te l'envoie en message privé,"),
    ("0004", 740.67, 744.21, "tu as juste à commenter « AGENDA » et je vais te l'envoyer dans la demi-heure normalement.", 0.3),
])
e["grade"] = G_JOUR
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
