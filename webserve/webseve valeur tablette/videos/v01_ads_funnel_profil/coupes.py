"""Vidéo 01 — les ads -> profil Instagram -> stories / réels / feed / bio -> DM -> YouTube, témoignages, lead magnet -> call -> cash
   (rush caméra 0005 + tablette ScreenRecording 20-21-03, L = 2,33 s).
   Dérush bloc par bloc : travail/derush/blocs_0005.txt ; passages dits bas vérifiés par écoute isolée remontée
   (travail/derush/ecoute_lot1_resultats.txt). Points de coupe = instants RÉELS (mkedl lead=0, tail=0).
   5e valeur = gain (dB) avant le traitement de la voix : il parle plus bas quand il écrit (niveau mesuré par bloc).
   Retiré : bruits avant l'accroche ; « d'accord ? » après « à ta bio » ; un marmonnement incompréhensible (154 s).
   Gardé entier : « … ils ont répondu à un (pardon) de tes appels à l'action… » (le « pardon » n'a pas de raccord propre) ; la fin
   murmurée inachevée « l'appel à l'action de ta bio ou d'un… » est retirée en entier (incompréhensible).
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v01_ads_funnel_profil/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0005", 16.59, 24.20, "Dans cette vidéo, je vais te montrer exactement comment les ads peuvent ajouter 25 000 euros par mois de cash collecté à ton business. Et ça, dès le premier mois où tu le mets en place."),
    ("0005", 24.93, 36.71, "D'ailleurs, si ton business est à moins de 30 000 euros par mois et que tu cherches ce que tu peux faire dans les trois prochains jours pour aller débloquer ce palier, commente FAST sous ce réel, je vais t'envoyer une vidéo qui va tout te détailler en privé."),
    ("0005", 36.95, 49.23, "Donc les ads sont la clé de 99 % des business qui stagnent en dessous des 30 000 euros par mois. Je vais te montrer une seule manière dont elles peuvent t'emmener à ce stade. Il y a évidemment plein d'autres manières, on pourra en discuter en message."),
    ("0005", 49.53, 57.20, "Donc ton but, ça va être de run des ads qui vont emmener vers ton profil Instagram, c'est un funnel profil."),
    ("0005", 57.59, 63.79, "L'idée, c'est que tu vas avoir, en payant des ads, des centaines, voire des milliers de personnes qui vont arriver sur ton profil, et donc une grande partie qui vont s'abonner."),
    ("0005", 63.99, 67.34, "Ceux qui vont s'abonner vont être exposés à ton contenu tous les jours."),
    ("0005", 67.63, 70.33, "D'accord ? Ils vont être exposés à tes stories,", 8),
    ("0005", 70.48, 73.72, "à tes réels que tu vas mettre sur ton compte normal, donc pas tes réels ads,"),
    ("0005", 74.00, 76.96, "à ton feed aussi,", 4),
    ("0005", 77.21, 78.64, "ton feed doit être optimisé,", 5),
    ("0005", 78.90, 79.85, "à ta bio,", 3),                                   # « d'accord ? » (80,0) retiré
    ("0005", 81.27, 82.50, "qui est très importante.", 5),
    ("0005", 83.11, 106.87, "Et donc tu dois absolument savoir comment utiliser tous ces outils que je viens de citer pour convertir au maximum tes prospects. Ça doit les réchauffer et ça doit te mettre en avant comme l'option première et la plus logique justement à payer pour qu'ils atteignent leur objectif, et en fonction de ta promesse. Une fois qu'ils ont vu tout ça, ton but, ça va être de glisser en DM."),
    ("0005", 107.04, 110.54, "Et ça, de plusieurs manières : c'est soit toi, soit eux"),
    ("0005", 110.79, 111.64, "qui vont glisser en DM.", 9),
    ("0005", 111.96, 123.19, "Si c'est toi, c'est dans un objectif évidemment de les emmener en call. Et si c'est eux, c'est parce qu'ils ont répondu à un de tes appels à l'action : soit ils veulent un lead magnet, soit ils ont répondu à un appel à l'action direct,"),
    # ("0005", 123.35, 126.45, "l'appel à l'action de ta bio ou d'un…", 5),   # RETIRÉ (relecture 2026-10-20) : murmuré, inachevé,
    #   incompréhensible même remonté (« la paléoréaction métabio… ») ; la phrase « …un appel à l'action direct. » est complète
    ("0005", 126.55, 127.96, "Quoi qu'il arrive, dans"),                     # « l'appel à l'action de ta bio ou d'un… » (123,4-126,4) retiré
    ("0005", 128.21, 128.85, "les DM,", 6),
    ("0005", 129.01, 130.78, "ton but, ça va être de les réchauffer,", 4),
    ("0005", 130.86, 138.47, "ça va être de faire en sorte qu'ils aient confiance en toi, pour que derrière on les récupère en call et que là, on ait des gens qui sont déjà prêts à payer. Comment tu vas faire ça ?"),
    ("0005", 138.84, 140.08, "Grâce à", 9),
    ("0005", 141.28, 141.96, "YouTube.", 10),
    ("0005", 143.30, 144.51, "Tu vois, par exemple,", 6),
    ("0005", 144.96, 150.22, "tu vas les envoyer sur des contenus témoignages."),
    ("0005", 156.66, 160.22, "Tu vas par exemple leur envoyer des lead magnets"),   # marmonnement (154-155 s) retiré
    ("0005", 161.42, 163.54, "sous différentes formes, ça peut être des vidéos, des documents, peu importe.", 5),
    ("0005", 164.16, 167.48, "À ce moment-là, tu vas pouvoir glisser en call de vente,", 2),
    ("0005", 169.64, 173.31, "en faisant un appel à l'action très facile. Et c'est là que se trouve", 4),
    ("0005", 173.49, 174.09, "le cash.", 12),                               # dit tout bas (-17 dB)
    ("0005", 174.20, 180.27, "Et c'est une seule manière d'ajouter 25, 30, 40 000 euros par mois à ton business."),
    ("0005", 180.40, 188.88, "Avec les ads, il y a encore évidemment plein d'autres manières et plein d'autres funnels. Si jamais, encore une fois, tu veux débloquer ce palier de 30 000 euros par mois"),
    ("0005", 190.36, 198.22, "grâce aux ads en partie, et grâce à d'autres systèmes, commente FAST sous ce réel et je vais t'envoyer exactement la vidéo dont tu as besoin."),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
