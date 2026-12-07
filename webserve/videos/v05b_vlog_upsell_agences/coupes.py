"""Vidéo 05b — même vlog que la 05 (rushes 0007, 0009, 0011 : l'appel à Kalim au Nobu), version pour le compte « agences » de Reis
   (il coache des patrons d'agence pour scaler) : on met en avant l'UPSELL — Reis vend à son client un site web (son site est trop vieux,
   « ça va tous les faire fuir »), question de closing, le prix (2 500 € -> 1 397 € pour les clients), et le moment où Kalim accepte
   (ding d'argent + « +1 397 € » animé, plan.py). Pas de présentation d'équipe (version BTP = vidéo 05).
   Règles appliquées : phrases entières (début / fin jamais coupés ; seuls silences, reprises, faux départs partent), coupes au VRAI
   silence (kit_ws/controle_coupes.py), pas de « b-roll » de la même scène où Reis est muet sur son téléphone pendant qu'on l'entend.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v05b_vlog_upsell_agences/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades

# 5e valeur = gain (dB) appliqué avant le traitement de la voix ; KALIM = voix au haut-parleur du téléphone (filtre passe-bande)
T = [
    # ---- intro (0007) -----------------------------------------------------------------------------------------------------------
    ("0007", 0.40, 4.30, "Salut à tous, j'espère que vous allez bien. On est à Monaco, au Nobu,"),   # « On est » collé à « bien » : départ au vrai silence
    ("0007", 4.30, 7.10, "un des meilleurs restaurants pour ceux qui connaissent.", 10),   # dit en filmant la vue (micro tourné)
    ("0007", 7.75, 17.52, "Et on va appeler un de nos clients qu'on vient de signer très récemment. Il a une entreprise de rénovation et d'électricité générale. On a lancé ses campagnes publicitaires"),
    ("0007", 18.92, 19.33, "aujourd'hui,"),                       # « hier, non » (faux départ), « On les a lancées aujourd'hui » (reprise)
    ("0007", 21.55, 27.11, "et on a déjà deux grosses demandes de chantier pour lui. Donc on va l'appeler en direct, voir un petit peu sa réaction, lui annoncer un petit peu tout ça."),
    ("0007", 84.20, 86.78, "Allez, let's go, ben écoutez, on va appeler Kalim."),
    # ---- l'appel (0011) ---------------------------------------------------------------------------------------------------------
    ("0011", 1.85, 5.36, "Allô ? Oui ? Oui, Kalim, comment tu vas ?"),
    ("0011", 252.55, 261.95, "Alors juste, il y a la deuxième, du coup, Jamila, qui m'a demandé si, justement, avant notre point de contact de demain, elle pouvait juste avoir le site web de l'entreprise."),
    ("0011", 268.70, 272.03, "Alors, comme je t'ai dit, le site web n'est pas à jour, mais je te l'envoie quand même.", 7, "KALIM"),
    ("0011", 317.40, 319.46, "Ah ouais, non, impossible, on peut pas lui envoyer ça."),
    ("0011", 328.95, 333.85, "Ça, on va pas pouvoir l'envoyer. En fait, là, je vais pas te cacher, c'est obligatoire qu'on refasse quelque chose,"),   # « En fait » collé à « l'envoyer » : phrase d'avant gardée
    ("0011", 334.34, 336.90, "parce qu'en fait, ça, on l'a remarqué sur plein de clients."),   # pause retirée (petit bruit « p… »)
    # (retirée en entier : « En fait, là, ce qu'on voit sur le site web, ça va tous les faire fuir » — « fuir » est collé à « Vraiment,
    # on a l'expérience… donc ça on va pas pouvoir le… renvoyer. Tu n'en as pas un autre… » : aucun vrai silence pour finir)
    ("0011", 461.56, 469.33, "Et du coup, quand on demande aux prospects pourquoi ils n'ont pas signé, c'est toujours parce que, voilà, l'entreprise, quand je vais pour la connaître, sa carte d'identité, c'est le site internet,"),
    ("0011", 470.98, 474.95, "et s'il n'est pas bon, bah, les personnes, elles vont pas lâcher des dizaines de milliers d'euros, quoi."),   # « et j'arrive et… » retiré
    ("0011", 578.85, 597.10, "Parce qu'après, si un site internet, si t'as pas… t'es pas en création d'un vrai site internet et que c'est une étape inévitable, ça, c'est même pas discutable, si tu veux, nous, on peut te le faire. Mais est-ce que toi, tu veux faire ça maintenant, ou tu préfères pas faire ça maintenant, malgré que ça risque de nous coûter des travaux, dont là, peut-être, un premier demain, qu'est-ce que tu préfères faire ?"),
    # (le faux départ « si un site internet, si t'as pas… » est GARDÉ : « si » est collé à « un » — pas de vrai silence pour couper)
    ("0011", 597.10, 601.45, "J'imagine que vous, vous avez une équipe pour ça, tu as des designers, tu as des trucs pour ça.", 7, "KALIM"),
    ("0011", 601.45, 602.88, "Ouais, exactement."),
    ("0011", 604.20, 607.30, "Et c'est combien, du coup, pour la création ?", 7, "KALIM"),
    ("0011", 638.10, 651.25, "Normalement, le site classique, justement par des vrais développeurs, etc., c'est 2 500 euros, ça, c'est le prix qu'ils nous font pour les gens qui veulent des sites comme ça. En fait, quand on travaille déjà avec quelqu'un, ils nous les laissent à 1 397 euros."),
    ("0011", 671.30, 672.86, "Comme tu préfères faire."),
    ("0011", 678.90, 681.20, "Bon, je vais le faire, on va le faire du coup.", 3, "KALIM"),    # <- DING « +1 397 € »
    # ---- le bilan (0011) --------------------------------------------------------------------------------------------------------
    ("0011", 897.60, 903.95, "Client content. Lancement des publicités, premier jour, deux chantiers de rénovation qui sont demandés. Magnifique."),
    ("0011", 906.50, 913.22, "Un jour au travail, tranquillement. Client satisfait de plus, on va lui faire son petit site web. Demain, possiblement chantier signé pour la première visite."),   # Ilyas
    ("0011", 975.30, 981.82, "On n'a pas de gêne, on travaille ensemble, on a des commissions sur les chantiers, donc on se donne à fond pour que nos clients signent, c'est pour ça qu'on arrive à bien avancer ensemble."),
    ("0011", 1007.20, 1012.85, "Chaque jour, on a de nouvelles victoires. On va essayer de documenter de plus en plus de choses ici. Let's go !"),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    g = t[4] if len(t) > 4 else 0
    if len(t) > 5 and t[5] == "KALIM": s["pre"] = f"highpass=f=200,lowpass=f=4000,afftdn=nr=10,volume={g + 1}dB"
    elif g: s["pre"] = f"volume={g}dB"
e["grade"] = G_NUIT
e["grades"] = grades()
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
