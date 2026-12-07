"""Vidéo 06 — coût d'inaction vs situation rêvée : le « gap » (rush caméra 0010 + tablette ScreenRecording 20-59-24, L = 0,65 s).
   Dérush bloc par bloc : travail/derush/blocs_0010.txt ; coupes au creux du son (kit_tab/creux.py, profil.py), vérifiées à
   l'écoute isolée (travail/derush/ecoute_lot3_resultats.txt). Points de coupe = instants RÉELS. 5e valeur = gain (dB) : il parle
   bas en écrivant (blocs à -6 / -13 dB).
   Retiré : « et ça pour une seule raison parce que… Non… Et ça parce qu'il y a… » (repris) ; « Et si tu veux d'ailleurs que je
   t'apprête… Et si tu veux… » (repris) ; « ok » ; le 1er « dépendre » ; « Le coût d'inaction » isolé + 1re tentative « tu vas le
   mesurer avec des questions dans le sens… » + « Oui » ; « si on parle en temps de… » ; « Ok » ; « C'est parti / C'est… » (2 fois) ;
   la phrase entière « Tu veux ses sensations personnelles… si aujourd'hui tu avais pas… tu n'avais pas perdu ce que tu as perdu »
   (bafouillée, « tu » collé à « n'avais » : impossible à raccorder proprement ; la question est déjà posée juste avant) ; « Non » ; « Et tout, et au contraire… » (repris).
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v06_cout_inaction/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0010", 10.73, 18.59, "Je suis le seul qu'on voit en direct closer des deals entre 5 et 15 000 euros avec des patrons d'entreprises qui ont des entreprises physiques."),
    ("0010", 23.21, 27.47, "Et ça parce qu'il y a une chose que je mets en place dans mes appels de vente que personne d'autre ne met en place."),
    ("0010", 30.68, 42.07, "Et si tu veux d'ailleurs que je t'accompagne à dépasser le stade des 50 000 euros par mois avec ton agence de service, commente FAST sous cette vidéo. Je vais t'envoyer une vidéo qui va te donner absolument tout ce dont tu as besoin."),
    ("0010", 48.01, 62.54, "Il y a deux choses principalement que tu dois faire lors de tes appels de vente quand tu es face à un dirigeant, ou même si c'est du B2C, c'est la même chose. Un, calculer le coût d'inaction. Et surtout, le mettre en opposition."),
    ("0010", 64.20, 65.45, "Créer ce qu'on appelle le gap"),
    ("0010", 65.83, 66.52, "VS", 5),
    ("0010", 67.44, 68.59, "la situation", 2),
    ("0010", 68.89, 69.46, "rêvée.", 9),
    ("0010", 69.69, 71.23, "Je vais t'expliquer exactement", 4),
    ("0010", 72.15, 74.77, "en quoi ça correspond et comment tu peux le faire"),
    ("0010", 74.88, 75.48, "en pratique.", 7),                          # « ok » retiré
    ("0010", 77.80, 81.75, "Le cash que tu vas collecter sur tes appels de vente va directement"),
    ("0010", 87.52, 95.99, "dépendre du gap que tu arrives à mettre entre les deux, l'espace que tu arrives à créer entre le coût d'inaction et la situation rêvée."),   # 1er « dépendre » retiré
    ("0010", 101.26, 107.28, "Comment tu vas matérialiser le gap entre les deux par des questions ?"),
    ("0010", 117.10, 120.07, "Le coût d'inaction, tu vas le mesurer avec des questions, typiquement :"),
    ("0010", 120.45, 122.45, "qu'est-ce que tu as l'impression d'avoir perdu,", 4),
    ("0010", 123.75, 124.93, "si on parle en termes de chiffres,", 6),     # « si on parle en temps de… » retiré
    ("0010", 125.53, 127.35, "sur les 6 à 12 derniers mois,", 2),
    ("0010", 127.55, 132.52, "en ne mettant pas de solution en place pour régler ton problème ? Et ça, c'est valable pour peu importe ce que tu vends."),
    ("0010", 133.19, 135.33, "Et là, la personne va commencer à se libérer, à dire :", 6),
    ("0010", 135.47, 137.96, "j'aurais pu perdre 10 kilos, j'aurais pu perdre 15 kilos,", 9),
    ("0010", 138.16, 142.35, "on va dire : j'aurais pu gagner entre 50 et 100 000 euros de chiffre d'affaires,", 5),
    ("0010", 142.45, 144.18, "entre 100 et 150 000 euros de chiffre d'affaires.", 8),
    ("0010", 145.07, 147.79, "Là, tu as le coût d'inaction. C'est bon, tu l'as."),   # « Ok » retiré
    ("0010", 147.96, 152.30, "Ton but, directement, c'est de venir le mettre en opposition avec la situation rêvée et poser la question :", 2),
    ("0010", 152.75, 154.73, "qu'est-ce que ça aurait changé pour toi ?", 4),
    ("0010", 168.77, 171.38, "Et là, la personne va commencer à déballer, et c'est à toi de toujours venir", 4),
    ("0010", 171.58, 172.56, "creuser, creuser.", 8),
    ("0010", 173.19, 178.43, "Comment tu vas encore une fois mesurer le coût d'inaction ? Tu vas mesurer le coût d'inaction futur.", 2),
    ("0010", 178.98, 180.91, "D'accord ? Et si aujourd'hui on ne change rien,", 4),
    ("0010", 181.48, 183.50, "à quoi ressemble ta situation dans 12 mois ?", 4),   # « C'est parti » retiré
    ("0010", 188.69, 192.41, "La personne va te répondre et tu vas chercher à creuser encore. D'accord ? Et qu'est-ce que ça te ferait à toi ?", 6),
    ("0010", 193.50, 194.67, "D'accord, et là je veux que tu sois à l'écoute.", 4),
    ("0010", 195.14, 197.66, "Et au contraire, comment tu vas venir soulever la situation rêvée ?", 6),
    ("0010", 197.93, 199.32, "Tu vas venir poser la question inverse.", 7),
    ("0010", 209.58, 217.68, "En fait, il faut que, dans le minimum de laps de temps, il ait parlé de la pire situation, de sa situation d'aujourd'hui, de son coût d'inaction, et de sa situation rêvée."),
    ("0010", 218.30, 225.31, "Ton produit, ta solution vient se placer en gap, en pont entre les deux. Et tu vas venir juste lui ressortir tout ce qu'il t'a dit", 1),
    ("0010", 225.44, 229.90, "lors de cette phase de découverte, hop, le donner sur un plateau d'argent, et lui dire,", 3),
    ("0010", 230.99, 236.06, "en lui présentant pourquoi ta solution, ce que tu vends, peut l'emmener à sa situation rêvée.", 2),
    ("0010", 236.31, 250.95, "Et derrière, tu vas collecter juste beaucoup plus de cash, parce que tu auras des clients, parce que tu auras des prospects qui seront engagés émotionnellement, OK, sur leur transformation. Et non plus, c'est plus juste une envie, c'est plus une résolution."),
    ("0010", 251.53, 259.15, "Ça devient une nécessité, il faut absolument qu'ils changent, parce qu'ils ont conscientisé, tu les as aidés à conscientiser tout ce que ça allait changer pour eux,", 1),   # « Non » retiré
    ("0010", 262.17, 265.22, "et au contraire, tout ce que ça allait leur coûter de ne pas mettre ça en place."),   # « Et tout, et au contraire… » (repris) retiré
    ("0010", 265.43, 278.07, "Donc commente FAST encore une fois sous ce réel si tu veux que je t'accompagne à dépasser le stade des 50 000 euros par mois, avec tout ce qui m'a permis à moi de passer aujourd'hui mon agence à 6 chiffres par mois, à plus de 100 000 euros de cash collecté."),
    ("0010", 278.65, 285.40, "Et encore une fois, je suis le seul qui montre les preuves et qui close du très très très high ticket en B2B corpo."),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
