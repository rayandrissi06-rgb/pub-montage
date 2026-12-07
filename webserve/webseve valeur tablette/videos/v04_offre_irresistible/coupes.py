"""Vidéo 04 — les 4 leviers d'une offre irrésistible : temps, effort, pied dans la porte, garantie
   (rush caméra 0008 + tablette ScreenRecording 20-39-32, L = 4,5 s).
   Dérush bloc par bloc : travail/derush/blocs_0008.txt ; coupes au creux du son (kit_tab/profil.py), vérifiées à l'écoute isolée
   (travail/derush/ecoute_lot1_resultats.txt, ecoute_lot2_resultats.txt). Points de coupe = instants RÉELS. 5e valeur = gain (dB).
   Retiré : « que tu as une… » (redit : « tu as la sensation ») ; « Le temps. D'accord ? » (redit) ; « Ou encore plus » (corrigé en
   « ou encore mieux ») ; « Ok. que » ; « C'est un exemple, ok ? » ; « Je ne cesserai… » (1re prise) ; « dix fois moins cher » (redit) ;
   « les rendre… » (redit : « les rendre dépendants »).
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v04_offre_irresistible/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0008", 6.58, 28.95, "La plupart d'entre vous qui sont bloqués en dessous des 50 000 euros par mois, ce n'est pas parce que vous n'êtes pas bons en vente, ce n'est pas parce que vous n'êtes pas bons en contenu, en ads ou peu importe. La plupart du temps, c'est une question d'offre. Et même si tu fais aujourd'hui 20, 30, 40 000 euros par mois, très souvent, ton offre est le point bloquant. Je vais t'expliquer exactement comment tu vas pouvoir designer la meilleure offre qui va te permettre de dépasser le stade des 50 000 euros par mois."),
    ("0008", 30.09, 57.49, "Qu'est-ce qu'une bonne offre ? Déjà, une offre irrésistible, selon la définition d'Hormozi, c'est une offre à laquelle tu te sentirais toi-même justement stupide de dire non. Est-ce que tu te sentirais fondamentalement stupide, sans connaître les détails de ton produit et les résultats qu'il apporte dans les moindres détails, de la refuser ? Si la réponse est non, c'est que ton offre n'est pas encore irrésistible. Je vais te donner des leviers qui vont te permettre de la rendre plus irrésistible. Donc écoute bien jusqu'à la fin, parce que c'est l'ensemble de ces leviers qui vont te permettre justement d'avoir la meilleure offre du marché."),
    ("0008", 57.59, 60.785, "Et si d'ailleurs tu es bloqué en dessous des 50 000 euros par mois et"),   # vrai silence ; « qu'il te manque… pour y arriver, que tu as une… » (collé au faux départ) retiré
    ("0008", 63.58, 73.63, "tu as la sensation que c'est quelques petites informations qui te manquent, commente FAST sous ce réel. Je vais t'envoyer une vidéo qui va te donner absolument tout ce dont tu as besoin pour dépasser ce cap des 50 000 euros par mois."),   # « que tu as une… » retiré
    ("0008", 74.03, 79.06, "Donc le premier levier que tu vas avoir sur ton offre pour la rendre meilleure,"),
    ("0008", 81.71, 85.82, "c'est tout simplement de réduire le temps, d'accord ?", 4),
    ("0008", 92.36, 104.26, "Le temps pour arriver à ta promesse. Par exemple, admettons que ta promesse, ce soit de perdre 15 kilos en 3 mois. Non, là, tu vas venir changer ta promesse et parler d'une perte de 10 kilos sur deux mois."),   # « Le temps. D'accord ? » (redit) retiré
    ("0008", 105.96, 117.73, "Ou encore mieux, de 5 kilos sur un mois. Réduire le temps de transformation. Il vaut mieux que la transformation soit moins impressionnante, et ça peu importe ce que tu vends, et que la temporalité soit réduite. Les personnes veulent des résultats rapides."),   # « Ou encore plus » retiré
    ("0008", 117.95, 120.16, "Ensuite, tu vas diminuer", 3),
    ("0008", 121.25, 122.29, "le nombre d'efforts", 3),                      # « Ok. que » retiré
    ("0008", 126.20, 129.14, "que tes clients vont devoir mettre pour atteindre ta promesse."),
    ("0008", 129.32, 139.80, "Donc ça passe typiquement par un without. Dans ton offre, en une phrase, il faut qu'il y ait le mot « sans », et la fin de la phrase. Par exemple :", 1),
    ("0008", 140.37, 146.75, "je vais t'aider à perdre 5 kilos en un mois sans régime intensif et privatif."),   # « C'est un exemple, ok ? » retiré
    ("0008", 148.99, 153.66, "Troisième levier que tu vas avoir, c'est d'avoir un"),
    ("0008", 153.96, 154.50, "pied", 10),
    ("0008", 154.82, 155.42, "dans la porte.", 8),
    ("0008", 160.76, 165.78, "Je ne cesserai de le répéter. Mais si par exemple tu as une offre"),   # 1re prise « Je ne cesserai… » retirée
    ("0008", 166.00, 167.25, "qui est sur trois mois,", 3),
    ("0008", 167.48, 170.96, "je veux absolument que tu fasses une offre qui est sur deux semaines", 2),
    ("0008", 171.99, 172.87, "et qui est", 6),
    ("0008", 173.34, 174.68, "dix fois moins chère.", 3),                    # « dix fois moins cher » redit (178,9) retiré
    ("0008", 181.34, 189.08, "Elle va te permettre, dans un second temps, évidemment, quand les personnes ne peuvent pas s'engager sur ta première offre, elle va te permettre de récupérer tous les prospects qui sont dubitatifs", 2),
    ("0008", 189.16, 199.34, "sur ton offre, qui ont peur de s'engager sur les trois mois avec la somme que ça implique. Et si tu es sûr de pouvoir apporter des résultats en deux semaines, tu vas faire une offre sur deux semaines qui est très peu chère et qui va"),
    ("0008", 201.80, 210.58, "les rendre dépendants de toi, et qui va les emmener du coup à prendre ton offre qui est par exemple sur 3, 4, 5 mois, et celle-ci qui est high ticket, qui va vraiment t'apporter de l'argent."),   # 1er « les rendre… » retiré
    ("0008", 218.18, 222.36, "Quatrième levier : je veux que tu mettes absolument en place une garantie."),
    ("0008", 222.69, 234.25, "Et ça, peu importe comment, il y a mille et une manières de mettre en place une garantie. Si tu veux que je te donne des exemples, et ce qui est le plus pertinent par rapport à ce que tu vends et ta promesse, les meilleures garanties que tu pourras mettre en place et qui vont séduire ton avatar client,", 4),
    ("0008", 234.45, 238.53, "commente FAST encore une fois sous ce réel, je me ferai un plaisir de faire ça en appel avec toi.", 2),
    ("0008", 241.69, 250.43, "Une fois que tu as mis tout ça en place, c'est déjà un x2 sur ton chiffre d'affaires, si ton offre était le problème."),
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
for s, t in zip(e["segments"], T):
    if len(t) > 4: s["pre"] = f"volume={t[4]}dB"
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
