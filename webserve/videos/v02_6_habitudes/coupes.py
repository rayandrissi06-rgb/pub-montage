"""Vidéo 02 — script 3 : « Je vais te donner 6 habitudes qui me permettent d'avoir 9 à 12 appels de vente par jour… »
   Rush 0002 (vertical, jour, esplanade de Monaco, en pied). Dernière prise complète de chaque phrase, faux départs retirés ;
   points de coupe mesurés au mot (webserve/kit_ws/mots_prise.py, KIT_VAD_DB=-24).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v02_6_habitudes/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_NUIT, G_REEL, grades     # étalonnages communs (v2 « plus chaud » : retour client du 2026-10-16)

e = mkedl(VID, [
    ("0002", 230.99, 241.34, "Je vais te donner 6 habitudes qui me permettent d'avoir entre 9 et 12 appels de vente par jour pour mon agence. Elles sont progressivement de plus en plus efficaces. La plupart des gens ne peuvent même pas dépasser la troisième, mais voyons jusqu'où toi tu peux aller."),
    ("0002", 315.47, 323.63, "Numéro 1, tu vas apprendre à écrire des bons hooks pour ton contenu. Savoir écrire des bons hooks qui performent va te permettre de garder ta cible plus longtemps sur tes vidéos"),
    ("0002", 327.76, 335.56, "et de cette manière ils vont écouter ce que tu as à dire. Et si tu es assez pertinent, à ce moment-là, ils vont réserver un appel avec toi pour discuter de ta solution et de ton produit."),
    ("0002", 350.38, 354.72, "Numéro 2, tu vas trouver ton format de contenu gagnant. Qu'est-ce que c'est ton format de contenu gagnant ?", -0.07),
    ("0002", 359.87, 372.48, "C'est le format qui t'apporte des rendez-vous, donc des ventes et donc de l'argent, mais qui est aussi facile à réaliser pour toi… De cette manière, tu pourras le répliquer à l'infini et derrière scaler sans limite."),
    ("0002", 380.10, 384.72, "Et qu'il pleuve, qu'il neige ou qu'il vente, je veux que tu me postes un réel de ce format tous les jours."),
    ("0002", 424.98, 430.39, "Numéro 3, et je veux que tu le fasses tout de suite après avoir regardé cette vidéo, je veux que tu appelles tous tes clients et que tu leur demandes"),
    ("0002", 434.07, 447.94, "pourquoi et comment ils ont réservé un rendez-vous avec toi avant de t'avoir payé. De cette manière, tu sauras ce qui a amené les gens qui ont dépensé chez toi… qui suivent la même chaîne."),
    ("0002", 468.49, 486.45, "Numéro 4, je veux que tu passes 5 fois 15 minutes dans ta journée à engager la conversation… qui se trouvent dans tes interactions."),
    ("0002", 505.12, 510.03, "Numéro 5, je veux que tu te ruines en ads, mets tout ton argent en ads avant de faire quoi que ce soit d'autre."),
    ("0002", 517.06, 523.29, "Mais ça, uniquement si tu as un show-up rate au-dessus de 80 % et uniquement si tu as un closing rate au-dessus de 20 %."),
    ("0002", 554.39, 564.06, "Et enfin numéro 6, tant que tu ne fais pas 50 000 euros par mois, je veux que tu passes 9 heures minimum de tes journées à faire les actions que je t'ai données dans cette vidéo qui vont vendre ton produit à ta place. Ok ?"),
    ("0002", 585.03, 587.49, "Et surtout, n'hésite pas à t'abonner à mon compte si tu veux plus de conseils comme ça.", 0.3),
])
e["grade"] = G_JOUR
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
