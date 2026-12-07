"""Vidéo 04 — script 5 : « Alors je te préviens, ça va sûrement te choquer… 350 appels de vente… j'étais totalement pauvre ».
   Rush 0008 (vertical, nuit, Nobu, assis à table). Dernière prise complète de chaque phrase, faux départs et reprises retirés ;
   points de coupe mesurés au mot (webserve/kit_ws/mots_prise.py, KIT_VAD_DB=-24) et sur l'enveloppe du son.
   Attention : au Nobu l'ambiance du restaurant dépasse le seuil de détection ; « Et ça, il y a plein… » commence à 393,32 s
   (392,2-393,3 s = ambiance seule, vérifié au niveau et au spectre).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v04_350_appels/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_NUIT, G_REEL, grades     # étalonnages communs (v2 « plus chaud » : retour client du 2026-10-16)

e = mkedl(VID, [
    ("0008", 295.05, 302.72, "Alors je te préviens, ça va sûrement te choquer, mais le mois record où j'ai booké plus de 350 appels de vente en un mois pour mon agence, j'étais totalement pauvre."),
    ("0008", 334.14, 339.87, "Aujourd'hui, j'ai moins d'appels de vente, mais mon entreprise génère plus de 100 000 euros par mois, tous les mois, de manière stable. Pourquoi ?"),
    ("0008", 356.96, 360.02, "Parce que voir beaucoup de rendez-vous dans ton agenda nourrit ton ego,"),
    ("0008", 371.16, 377.60, "alors qu'un bon show-up rate, le fait que les gens qui prennent des rendez-vous avec toi se présentent vraiment au rendez-vous, nourrit ton compte bancaire."),
    ("0008", 393.32, 400.10, "Et ça, il y a plein d'entrepreneurs qui ne l'ont toujours pas compris. Tu veux booker des centaines d'appels dans ton agenda, tu verras, c'est easy."),
    ("0008", 413.15, 421.91, "Tu sais ce que tu fais ? Tu balances des milliers d'euros en publicité, tu fais du contenu très large et non spécifique, en volume, tu postes 20, 30, 40 fois par jour."),
    ("0008", 449.59, 454.99, "Tu envoies 300 messages par jour à des personnes qui sont dans ta cible et tu verras, c'est easy."),
    ("0008", 487.08, 496.60, "Mais si tu vends un service high ticket à une cible spécifique, à quoi bon booker 10 appels de vente par jour si même pas la moitié se présente vraiment au rendez-vous ?"),
    ("0008", 531.22, 540.50, "Tu préfères 200 rendez-vous par mois et 10 000 euros de cash encaissé sur ton compte bancaire, ou 100 rendez-vous par mois, la moitié, mais 100 000 euros de cash encaissé sur ton compte bancaire ?"),
    ("0008", 552.28, 558.64, "Tu n'es pas le gérant d'un moulin, tu es un entrepreneur. Alors arrête de confondre marketing attractif et un business sain."),
    ("0008", 574.10, 581.54, "Parce qu'à la fin du mois, ton propriétaire n'en a rien à foutre du nombre de rendez-vous que tu as eu sur ton agenda. Il veut que tu payes ton loyer, un point c'est tout."),
    ("0008", 622.27, 625.61, "Alors arrête de rassurer ton ego avec des centaines de rendez-vous sur ton agenda."),
    ("0008", 632.33, 637.99, "Essaye de faire en sorte que la majorité des personnes qui ont pris rendez-vous avec toi se présentent vraiment au rendez-vous, plus de 9 sur 10."),
    ("0008", 639.06, 640.67, "C'est le minimum pour un business qui est sain", -0.10),
    ("0008", 641.98, 643.23, "et qui imprime beaucoup de cash."),
    ("0008", 646.97, 653.12, "Fais en sorte que les personnes viennent dans les meilleures conditions, dans un endroit calme, avec leur ordinateur, qu'ils puissent prendre une décision"),
    ("0008", 656.75, 660.12, "et te payer derrière si ta solution est pertinente par rapport à leurs problématiques."),
    ("0008", 691.92, 694.45, "Et si tu veux qu'on déploie ensemble un vrai process de show-up"),
    ("0008", 695.81, 698.42, "pour transformer ton agenda plein en centaines de milliers d'euros,", -0.08),
    ("0008", 707.39, 709.84, "commente le mot AGENDA et je t'envoie un message privé.", 0.3),
])
e["grade"] = G_NUIT
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
