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
    # v4 (2026-10-20) : mêmes phrases que la v3 livrée, mais toutes les coupes au VRAI silence (règle du 2026-10-20,
    # webserve/kit_ws/controle_coupes.py) ; la présentation d'Ilyas (v3) est intégrée ici (plus besoin d'inserer_ilyas.py).
    # Phrases entières : début / fin jamais coupés ; seuls silences, reprises, faux départs et mots parasites partent.
    # ---- intro (0007, Reis face caméra, terrasse du Nobu) -------------------------------------------------------------------
    ("0007", 0.40, 4.30, "Salut à tous, j'espère que vous allez bien. On est à Monaco, au Nobu,"),   # « On est » collé à « bien »
    ("0007", 4.30, 7.10, "un des meilleurs restaurants pour ceux qui connaissent.", 10),   # dit en filmant la vue (micro tourné)
    ("0007", 7.75, 17.52, "Et on va appeler un de nos clients qu'on vient de signer très récemment. Il a une entreprise de rénovation et d'électricité générale. On a lancé ses campagnes publicitaires"),
    ("0007", 18.92, 19.33, "aujourd'hui,"),                       # « hier, non » (faux départ), « On les a lancées aujourd'hui » (reprise)
    ("0007", 21.55, 29.70, "et on a déjà deux grosses demandes de chantier pour lui. Donc on va l'appeler en direct, voir un petit peu sa réaction, lui annoncer un petit peu tout ça. Donc je suis avec mon équipe, je vais vous les présenter un petit peu."),
    # ---- l'équipe : Ilyas puis Ahmed ----------------------------------------------------------------------------------------
    ("0007", 30.45, 33.64, "Donc là, il y a Ilyas Gauzy, qui est mon associé, je te laisse te présenter."),
    ("0007", 33.64, 36.20, "Bonjour à tous, je suis l'associé, je suis Ilyas Gauzy.", 3),
    ("0007", 43.70, 47.40, "Vous allez voir les résultats qu'on apporte en un jour d'ads à notre client,", 3),
    ("0007", 47.79, 50.70, "Kalim, il s'appelle, en l'occurrence. Vous allez voir ça, c'est incroyable, donc voilà.", 2.5),
    ("0007", 70.00, 74.98, "Bonsoir tout le monde, je me présente, Ahmed, je gère directement le pôle génération de leads, on va dire.", 4),
    ("0007", 74.98, 81.78, "Et du coup, avec plusieurs années d'expérience dans ce domaine-là, c'est juste devenu facile d'apporter des chantiers maintenant avec", 7),
    ("0007", 82.30, 83.86, "un PC et de la Wi-Fi.", 8),                 # faux départ « un… » retiré (vrais silences de part et d'autre)
    ("0007", 84.20, 86.78, "Allez, let's go, ben écoutez, on va appeler Kalim."),
    # ---- l'appel (0011) -----------------------------------------------------------------------------------------------------
    ("0011", 1.85, 5.36, "Allô ? Oui ? Oui, Kalim, comment tu vas ?"),
    ("0011", 225.84, 237.05, "Ok, donc ça, c'est top. Je voulais voir avec toi si tu pouvais te déplacer, toi, dans la semaine potentiellement, justement, parce qu'en fait, là, on a lancé déjà, le premier jour, on a eu deux demandes, donc c'est un très beau début."),   # « Je » collé à « top » : la phrase d'avant est gardée
    ("0011", 244.80, 248.72, "Pas de problème, pas de problème. Moi, tu me dis l'heure et l'endroit, moi, j'y vais.", 5),
    ("0011", 248.72, 261.95, "Bah, trop bien. Trop bien, trop bien, trop content qu'on ait pu lancer ça ce matin. Alors juste, il y a la deuxième, du coup, Jamila, qui m'a demandé si, justement, avant notre point de contact de demain, elle pouvait juste avoir le site web de l'entreprise."),
    ("0011", 268.70, 272.03, "Alors, comme je t'ai dit, le site web n'est pas à jour, mais je te l'envoie quand même.", 7),
    ("0011", 317.40, 319.46, "Ah ouais, non, impossible, on peut pas lui envoyer ça."),
    ("0011", 328.95, 333.85, "Ouais, ça, on va pas pouvoir l'envoyer. En fait, là, je vais pas te cacher, c'est obligatoire qu'on refasse quelque chose,"),   # « En fait » collé à « l'envoyer »
    ("0011", 334.34, 336.90, "parce qu'en fait, ça, on l'a remarqué sur plein de clients."),   # pause retirée (petit bruit « p… »)
    # (retirée en entier : « En fait, là, ce qu'on voit sur le site web, ça va tous les faire fuir » — « fuir » collé à « Vraiment… »)
    ("0011", 461.56, 469.33, "Et du coup, quand on demande aux prospects pourquoi ils n'ont pas signé, c'est toujours parce que, voilà, l'entreprise, quand je vais pour la connaître, sa carte d'identité, c'est le site internet,"),
    ("0011", 470.98, 474.95, "et s'il n'est pas bon, bah, les personnes, elles vont pas lâcher des dizaines de milliers d'euros, quoi."),   # « et j'arrive et… » retiré
    ("0011", 578.85, 587.55, "Parce qu'après, si un site internet, si t'as pas… t'es pas en création d'un vrai site internet et que c'est une étape inévitable, ça, c'est même pas discutable, si tu veux, nous, on peut te le faire."),   # faux départ gardé (« si » collé à « un »)
    ("0011", 678.90, 681.20, "Bon, je vais le faire, on va le faire du coup.", 3),
    # ---- le bilan (0011) ------------------------------------------------------------------------------------------------------
    ("0011", 897.60, 903.98, "Client content. Lancement des publicités, premier jour, deux chantiers de rénovation qui sont demandés. Magnifique."),
    ("0011", 906.50, 913.22, "Un jour au travail, tranquillement. Client satisfait de plus, on va lui faire son petit site web. Demain, possiblement chantier signé pour la première visite."),   # Ilyas
    ("0011", 914.36, 919.85, "24 heures après le lancement des campagnes, comme quoi, les ads dans le bâtiment, ça marche. Vous avez la preuve."),   # Ilyas ; « Et en… » (faux départ) retiré
    ("0011", 1007.20, 1012.85, "Chaque jour, on a de nouvelles victoires. On va essayer de documenter de plus en plus de choses ici. Let's go !"),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
KALIM = {"244.8", "268.7", "678.9"}   # Kalim au haut-parleur : filtre « téléphone » (passe-bande + débruitage) —
# sans lui, « Bon, je vais le faire, on va le faire du coup » est incompréhensible (Whisper : « je vais faire un balad ») ; avec, net
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
    if str(t[1]) in KALIM: s["pre"] = f"highpass=f=200,lowpass=f=4000,afftdn=nr=10,volume={t[4] + 1}dB"
e["grade"] = G_NUIT
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
