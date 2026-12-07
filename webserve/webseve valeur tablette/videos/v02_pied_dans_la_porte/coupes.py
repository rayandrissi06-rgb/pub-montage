"""Vidéo 02 — l'offre « pied dans la porte » (rush caméra 0006 + tablette ScreenRecording 20-28-35, L = 3,05 s).
   Dérush bloc par bloc : travail/derush/blocs_0006.txt ; coupes au creux du son (kit_tab/profil.py), vérifiées à l'écoute isolée
   (travail/derush/ecoute_lot1_resultats.txt). Points de coupe = instants RÉELS (mkedl lead=0, tail=0). 5e valeur = gain (dB).
   Accroche : 4e prise (« Si tu sens que tu as un produit exceptionnel… ») — les trois premières sont abandonnées par Reis lui-même
   (« on va refaire parce que c'est bizarre », « attends »).
   Retiré : « Hop » (entre « etc. » et « C'est logique… », phrases gardées entières) ; « elle a… » (« Une offre pied dans la porte, elle… doit remplir ») ; le 1er « mais »
   (« mais… mais de très court terme ») ; « Peu importe. Que ce soit 5000 euros pour 3 mois » (redit) ; « du nombre » (« du… nombre,
   du temps ») ; le 1er « tu auras collecté… » et 7 s d'hésitation.
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v02_pied_dans_la_porte/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0006", 126.04, 149.47, "Si tu sens que tu as un produit exceptionnel, que tu délivres extrêmement bien tes clients, qu'ils ont des résultats très satisfaisants, mais que tu as du mal à collecter beaucoup de cash et à dépasser le stade des 30 à 50 000 euros par mois, je vais te donner tout de suite une solution que tu peux appliquer maintenant, à la fin de cette vidéo, qui va te permettre de collecter énormément de cash dès demain. OK ? C'est tout simplement le fait de faire une offre pied dans la porte."),
    ("0006", 149.99, 153.11, "Là tu te dis : oui, d'accord, mais c'est logique, etc."),
    ("0006", 154.54, 159.86, "C'est logique, ça permet de faciliter l'entrée à mon client. Écoute-moi bien jusqu'à la fin, tu vas comprendre."),   # « Hop » retiré
    ("0006", 160.28, 161.38, "Une offre pied dans la porte, elle"),
    ("0006", 162.10, 163.64, "doit remplir deux critères."),             # « a… elle » retiré
    ("0006", 163.78, 172.40, "Premier critère, c'est une offre qui n'est pas chère par rapport à tes offres de base, pour que ce soit facile pour le client d'entrer. Et c'est une offre qui est valable sur le court terme,"),
    ("0006", 172.80, 174.62, "mais de très court terme, d'accord ?"),    # 1er « mais » retiré
    ("0006", 175.42, 178.85, "Je vais te donner un exemple. Admettons que, de base, ton offre"),
    ("0006", 179.44, 180.65, "soit à 5000 euros", 3),
    ("0006", 181.32, 182.86, "pour 3 mois.", 3),
    ("0006", 183.27, 184.20, "Peu importe ce que tu vends,"),
    ("0006", 184.43, 186.07, "que ce soit du done with you, du done for you.", 4),
    ("0006", 193.53, 196.84, "Tu vas faire une offre pied dans la porte qui va coûter par exemple"),   # « Peu importe. Que ce soit 5000 euros pour 3 mois » (redit) retiré
    ("0006", 197.30, 199.12, "690 euros"),
    ("0006", 199.81, 203.26, "et qui va être sur deux semaines.", 3),
    ("0006", 212.19, 227.49, "Il faut que la durée de ton offre pied dans la porte, donc ici je dis deux semaines, dépende exactement du nombre, du temps qu'il te faut pour à 100 % bien délivrer un client, et qu'il soit déjà satisfait et qu'il veuille travailler plus avec toi. À la fin"),   # gardé entier : « du nombre, du temps »
    ("0006", 227.76, 239.09, "de ces deux semaines, avec ton offre pied dans la porte, ton client est normalement ultra satisfait et tu peux maintenant le charger pour ton offre à trois mois, mais en montant le prix, OK ? Ce ne sera plus 5000 euros, mais"),
    ("0006", 239.23, 240.23, "6000 euros", 6),
    ("0006", 240.34, 244.87, "sur trois mois, en plus du prix de ce que tu as pris justement pour ton offre pied dans la porte."),
    ("0006", 245.16, 249.20, "À la fin, sur trois mois et deux semaines,", 2),
    ("0006", 260.53, 268.46, "tu auras collecté 6690 euros au lieu de 5000.", 3),   # 1er « tu auras collecté… » + hésitation retirés
    ("0006", 268.73, 278.53, "Et en plus de ça, tu auras fait rentrer tes clients beaucoup plus facilement chez toi. D'accord ? Ils vont s'engager pour deux semaines avec un prix qui est absolument ridicule. C'est très facile pour eux d'entrer."),
    ("0006", 278.66, 289.08, "Si tu es bloqué en dessous des 50 000 euros par mois, commente FAST sous ce réel. Je vais t'envoyer une vidéo qui va te dire exactement ce que tu dois mettre en place pendant les prochains jours pour aller débloquer ces paliers."),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
