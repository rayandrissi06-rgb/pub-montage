"""Vidéo 07 — LTV / CAC, le speed to lead (rush caméra 0011 + tablette ScreenRecording 21-14-07, L = 2,0 s).
   Dérush bloc par bloc : travail/derush/blocs_0011.txt ; points de coupe au creux du son (kit_tab/profil.py) et vérifiés par
   écoute isolée (kit_tab/ecoute.py). Points de coupe = instants RÉELS (mkedl lead=0, tail=0).
   5e valeur = gain (dB) avant le traitement de la voix : passages dits plus bas (il regarde l'iPad), niveau mesuré par bloc.
   Retiré : « Admettons que… » (faux départ) ; « Par exemple, » ; « d'accord ? » ; « 500 euros de frais de montage » (redit) ;
   « Donc… » + 3 s d'hésitation ; « Donc le mois » (marmonné) ; le 2e « à 500 euros » ; « Pour le… » (redit) ; le 1er « sans » de
   « sans… sans rien changer » ; « Et je t'en… » (redit).
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v07_cac_speed_to_lead/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0011", 5.86, 24.64, "Il y a une chose qui va te permettre d'acquérir tes clients cinq fois moins cher, c'est ce que j'ai mis moi-même en place pour mon agence en B2B. Je suis le seul qui montre encore une fois que j'encaisse des deals entre 5 et 15 000 euros sur des clients qui ont des entreprises physiques. Donc niveau crédibilité, je suis au max, et je vais vous expliquer exactement comment je fais."),
    ("0011", 24.75, 35.32, "Tout simplement, il y a deux variables que tu dois connaître dans ton business : la LTV, combien un client te rapporte en moyenne, en euros, il faut que ce soit extrêmement précis."),
    ("0011", 39.17, 45.95, "C'est quelque chose que tu dois absolument traquer. Et ton CAC, ton coût d'acquisition client : combien ça te coûte d'avoir un client ?"),   # « Admettons que… » (46,2) retiré
    ("0011", 48.21, 50.71, "Par exemple, je vais te donner un exemple de"),     # phrase entière (« Par exemple, » gardé : couper avant « je » était dans la voix)
    ("0011", 51.04, 52.74, "comment calculer ton coût d'acquisition client."),
    ("0011", 52.87, 58.81, "Admettons que tu aies 500 euros de frais de montage dans le mois, d'accord ?"),   # jusqu'au vrai silence (« mois » collé à « d'accord »)
    ("0011", 61.06, 64.09, "Admettons que tu mettes 1500 euros"),           # « 500 euros de frais de montage » (redit) retiré
    ("0011", 66.46, 68.06, "en ads tous les mois."),
    ("0011", 71.44, 73.92, "Donc tu as dépensé 2000 euros."),               # « Donc… » + 3 s retirés
    ("0011", 74.35, 77.77, "Et admettons que tu as eu quatre clients, tu as signé quatre clients.", 2),
    ("0011", 79.86, 87.11, "Eh bien tu vas faire juste 2000 divisé par 4, et tu auras ton coût d'acquisition client qui sera de 500 €.", 6),   # « Donc le mois » (78,8) retiré ; dit bas (-6 / -11 dB)
    ("0011", 87.37, 89.99, "Donc tu sais que tu dois payer 500 euros pour avoir un client."),
    ("0011", 90.20, 94.07, "Ensuite, c'est pour ça que tu dois absolument connaître ta LTV, parce que tu dois savoir combien un client te rapporte.", 4),
    ("0011", 94.19, 103.78, "Si un client te rapporte en moyenne, par exemple, 2000 €, tu sais que c'est rentable : tu payes 500 euros pour avoir un client à 2000 euros. Ça, c'est un rapport que tout le monde doit connaître.", 3),
    ("0011", 107.42, 125.46, "Donc il y a plusieurs moyens d'augmenter la LTV. Ça, évidemment, si tu veux savoir, je ne peux pas le traiter dans cette vidéo : commente FAST sous cette vidéo, je vais t'envoyer une vidéo qui va te dire exactement comment tu vas pouvoir augmenter ta LTV sur chaque client, et ça très très facilement, c'est la partie la plus facile du travail. Et comment diminuer ton CAC."),
    ("0011", 125.68, 131.38, "Tu veux absolument diminuer ton coût d'acquisition, donc là il faut que ce soit le moins cher possible. Donc comment tu vas faire ?"),
    ("0011", 131.50, 134.92, "Il y a un seul levier qui permet de diviser par deux, et c'est"),
    ("0011", 135.26, 137.24, "le speed to lead.", 8),                       # dit tout bas (-13 dB)
    ("0011", 137.42, 138.44, "Et je sais que tu le sais.", 3),
    ("0011", 138.92, 160.22, "Mais est-ce que tu le mets réellement en place dans ton business ? Est-ce que quand un lead rentre dans ton écosystème, que ce soit par message, est-ce qu'il y a un setter message, un setter, qui lui répond en moins de 60 secondes ? Est-ce que quand il rentre à travers des ads, il y a un setter call qui le contacte en moins de 60 secondes ? Si ce n'est pas en place dans ton business, tu es littéralement en train d'augmenter ton CAC de x5 pour rien."),
    ("0011", 160.87, 162.44, "Mettre en place ce speed to lead,"),
    ("0011", 162.63, 164.99, "ton CAC qui était par exemple à 500", 3),
    ("0011", 167.44, 169.59, "va drastiquement diminuer", 6),            # le 2e « à 500 euros » (166,5) retiré
    ("0011", 169.90, 171.91, "et va passer par exemple à 150 euros.", 6),
    ("0011", 172.27, 175.80, "Donc tu as exactement la même LTV, tu n'as rien changé encore sur ça."),
    ("0011", 176.05, 179.60, "Mais pour l'acquisition, tu payes 150 euros.", 3),
    ("0011", 181.68, 188.45, "Pour le même investissement que tu as mis dans ton business, qui était de 2000 euros, tu vas avoir beaucoup plus de clients, tu vas gagner beaucoup plus d'argent, sans rien dépenser en plus"),   # « Pour le… » (179,9) retiré
    ("0011", 188.98, 196.22, "sans rien changer sur la LTV de tes clients. Si tu veux que je te montre exactement comment tu peux faire pour ton business, encore une fois, commente FAST sous cette vidéo."),   # 1er « sans » retiré
    ("0011", 199.08, 202.76, "Et je t'enverrai la ressource complète qui va te permettre d'y arriver."),   # « Et je t'en… » retiré
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
