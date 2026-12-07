"""Vidéo 05 — vlog de nuit au Nobu (rushes 0007, 0009, 0011 : « les vidéos 7, 9 et 11 ») en réel de ~2 min.
   0007 : présentation au Nobu (« on va appeler un de nos clients… deux grosses demandes de chantier »), l'équipe (Ilyas, Ahmed) ;
   0009 : il compose le numéro, attend (image seulement) ; 0011 : l'appel à Kalim (deux demandes, son site pas à jour -> « on te le
   refait »), puis le bilan (Reis, Ilyas).
   Retiré (demande de l'utilisateur, 2026-10-19) : le deuil de Kalim (0011 8-59 s), les insultes et jurons (« putain », « b***h »,
   « ça me casse les c… »), et tout ce qui ne sert pas l'histoire (Covid, procédure judiciaire de Kalim, négociation du prix,
   « on la temporise », règlement, relances). Noms des prospects et prix : autorisés, mais pas nécessaires ici.
   Points de coupe = instants de coupe RÉELS (pas de marge ajoutée : mkedl(lead=0, tail=0)), chacun vérifié par transcription
   de l'extrait seul (scratchpad ecoute.py) et sur les creux de niveau ; les coupes au milieu d'un bloc tombent dans un creux mesuré.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v05_vlog_appel_client/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades

# 5e valeur = gain (dB) du morceau, appliqué avant le traitement de la voix (« pre ») : Kalim au haut-parleur du téléphone
# (-25 à -29 dBFS), Ahmed et Ilyas plus loin du micro (-24 à -30) ; Reis ≈ -21,5 dBFS (mesuré sur la parole de chaque morceau)
T = [
    # ---- intro (0007, Reis face caméra, terrasse du Nobu) -------------------------------------------------------------------
    ("0007", 1.90, 4.30, "On est à Monaco, au Nobu,"),
    ("0007", 4.30, 7.10, "un des meilleurs restaurants pour ceux qui connaissent.", 10),   # dit en filmant la vue (panoramique) :
    # micro tourné, -10 dB -> remonté ; gardé avec son image réelle (bouche synchrone), pas en plan de coupe
    ("0007", 7.75, 17.36, "Et on va appeler un de nos clients qu'on vient de signer très récemment. Il a une entreprise de rénovation et d'électricité générale. On a lancé ses campagnes publicitaires"),
    ("0007", 18.91, 19.32, "aujourd'hui,"),                       # « hier, non, aujourd'hui. On les a lancées aujourd'hui » -> creux à 18,91 s
    ("0007", 21.55, 25.75, "et on a déjà deux grosses demandes de chantier pour lui. Donc on va l'appeler en direct, on va voir un petit peu sa réaction."),
    # ---- l'équipe ----------------------------------------------------------------------------------------------------------
    ("0007", 30.45, 33.00, "Donc là, il y a Ilyas Gauzy, qui est mon associé."),
    ("0007", 43.70, 47.40, "Vous allez voir les résultats qu'on apporte en un jour d'ads à notre client.", 3),        # Ilyas
    ("0007", 49.22, 50.21, "Vous allez voir ça, c'est incroyable.", 1.5),   # Ilyas ; « donc voilà » (50,23-50,52) retiré
    ("0007", 70.00, 74.95, "Bonsoir tout le monde, je me présente, Ahmed, je gère directement le pôle génération de leads, on va dire.", 4),
    ("0007", 78.90, 81.78, "C'est juste devenu facile d'apporter des chantiers maintenant avec", 7),                    # Ahmed
    ("0007", 82.30, 83.86, "un PC et de la Wi-Fi.", 8),                 # « avec un… un PC » : le 1er « un » retiré
    ("0007", 84.20, 86.78, "Allez, let's go, ben écoutez, on va appeler Kalim."),
    # ---- l'appel (0011) -----------------------------------------------------------------------------------------------------
    ("0011", 1.85, 5.30, "Allô ? Oui ? Oui, Kalim, comment tu vas ?"),
    ("0011", 133.95, 136.62, "On a déjà eu deux demandes pour des très beaux travaux."),
    ("0011", 241.30, 244.15, "Donc je voulais voir avec toi si toi, tu pourrais potentiellement te déplacer cette semaine."),
    ("0011", 245.00, 248.72, "Pas de problème, pas de problème. Moi, tu me dis l'heure et l'endroit, moi, j'y vais.", 5),
    ("0011", 248.72, 261.95, "Bah, trop bien. Trop bien, trop bien, trop content qu'on ait pu lancer ça ce matin. Alors juste, il y a la deuxième, Jamila, qui m'a demandé si justement, avant notre point de contact de demain, elle pouvait juste avoir le site web de l'entreprise."),
    ("0011", 268.79, 271.89, "Alors comme je t'ai dit, le site web n'est pas à jour, mais je te l'envoie quand même.", 7),
    ("0011", 272.70, 274.36, "C'est-à-dire qu'il n'est pas à jour ?"),
    ("0011", 275.40, 278.30, "Il n'est pas à jour depuis deux ans.", 6.5),   # coupé avant « parce que je suis en procédure avec… »
    ("0011", 317.40, 319.36, "Ah ouais, non, impossible, on peut pas lui envoyer ça."),   # (« Ah p…, attends » retiré)
    ("0011", 330.55, 333.76, "Là, je vais pas te cacher, c'est obligatoire qu'on refasse quelque chose."),
    ("0011", 351.10, 354.66, "En fait, là, ce qu'on voit sur le site web, ça va tous les faire fuir."),
    ("0011", 465.74, 469.26, "L'entreprise, quand je vais pour la connaître, sa carte d'identité, c'est le site internet."),
    ("0011", 471.02, 471.95, "Et s'il n'est pas bon, bah,"),
    ("0011", 472.70, 474.70, "les personnes, elles vont pas lâcher des dizaines de milliers d'euros."),
    ("0011", 581.00, 584.50, "T'es pas en création d'un vrai site internet, et c'est une étape inévitable."),
    ("0011", 586.36, 587.45, "Si tu veux, nous, on peut te le faire."),
    ("0011", 685.87, 689.48, "En tout cas, on a de l'expérience : ça va nous coûter juste beaucoup plus cher de ne pas le faire."),
    ("0011", 678.97, 681.20, "Bon, je vais le faire, on va le faire du coup.", 3),   # sa réponse vient après (ordre resserré)
    # (retiré le 2026-10-20) « Let's go Kalim, merci beaucoup… aussi tard » (0011 885,40-888,50) : tête hors champ dans le rush, et
    # l'utilisateur refuse en vlog un « b-roll » de la même scène où il est muet sur son téléphone pendant qu'on l'entend parler
    # ---- le bilan (0011) ------------------------------------------------------------------------------------------------------
    ("0011", 897.60, 903.98, "Client content. Lancement des publicités, premier jour, deux chantiers de rénovation qui sont demandés. Magnifique."),
    ("0011", 906.50, 913.10, "Un jour au travail, tranquillement. Client satisfait de plus, on va lui faire son petit site web. Demain, possiblement chantier signé pour la première visite."),   # Ilyas
    ("0011", 916.66, 919.75, "Comme quoi, les ads dans le bâtiment, ça marche. Vous avez la preuve."),                # Ilyas
    ("0011", 930.48, 935.95, "Les gars, notre vraie satisfaction à nous maintenant dans le business, c'est vraiment la satisfaction de nos clients."),
    ("0011", 1007.20, 1012.85, "Chaque jour, on a de nouvelles victoires. On va essayer de documenter de plus en plus de choses ici. Let's go !"),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
KALIM = {"245.0", "268.79", "275.4", "678.97"}   # Kalim au haut-parleur : filtre « téléphone » (passe-bande + débruitage) —
# sans lui, « Bon, je vais le faire, on va le faire du coup » est incompréhensible (Whisper : « je vais faire un balad ») ; avec, net
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
    if str(t[1]) in KALIM: s["pre"] = f"highpass=f=200,lowpass=f=4000,afftdn=nr=10,volume={t[4] + 1}dB"
e["grade"] = G_NUIT
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
