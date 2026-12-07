"""Vidéo 03 — « upsell dès l'onboarding » (rush caméra 0007 + tablette ScreenRecording 20-35-59, L = 3,02 s).
   Dérush bloc par bloc : travail/derush/blocs_0007.txt ; points de coupe au creux du son (kit_tab/creux.py, kit_tab/profil.py).
   Points de coupe = instants RÉELS (mkedl lead=0, tail=0).
   Retiré : faux départ « Je vais te… Donc… » (4-6 s) ; « ok » après « onboardes » ; « Il t'aura payé 4000 (euros) » (redit) ;
   le 1er « le délivrer » (redit pendant qu'il écrit : on garde celui qui tombe pendant l'écriture) ; « Ok » (61,7) ; le 3 s
   d'hésitation avant « ou quoi que ce soit d'autre » ; « c'est que quand tu vas l'onboard… » (redit : « Quand tu onboardes… ») ;
   « Parce qu'en fait… » (redit) ; « et… » après « changer » (redit : « Et il est ») ; « et lui… » (faux départ) ;
   « C'est un exemple » (marmonné, -13 dB) ; « ok ? » final.
   V3 (2026-10-20, retours : reprise à 0:58, fins de mots coupées à 1:10 et 1:30) : toutes les coupes au VRAI silence (≤ -30 dB,
   kit_tab/controle_coupes.py), raccords testés montés (kit_tab/raccord.py) ; « …de changer » et « …l'upsell et… » gardés jusqu'au
   silence ; « Parce qu'en fait, c'est un… en fait, c'est un mécanisme » -> « En fait, c'est un mécanisme » ; « ok ? » final muet.
   Lancer depuis la racine du projet :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v03_upsell_onboarding/coupes.py" """
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from mkedl import mkedl
from grades import G_NUIT
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
PROJ = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."), ROOT)

T = [
    ("0007", 9.85, 32.95, "Il y a une chose que tu pourrais mettre en place dès demain dans ton business high ticket qui va te permettre de collecter deux fois plus d'argent sans aucun effort supplémentaire. Et c'est quelque chose qui n'est pas connu en France, c'est très réputé aux States et ce n'est pas encore arrivé jusqu'ici, c'est pour ça que personne ne te le dit. Et c'est quelque chose d'absolument incroyable qui m'a permis de doubler mon chiffre d'affaires sur les sept derniers jours. Je vais te montrer exactement en quoi ça consiste."),
    ("0007", 33.22, 34.95, "Tout simplement, quand tu onboardes"),          # « ok » (35,04-35,36) retiré
    ("0007", 35.84, 36.87, "un nouveau client,"),
    ("0007", 37.65, 42.15, "donc il t'aura payé, admettons que tu as une offre sur trois mois qui est à 4000 euros."),   # « Il t'aura payé 4000 » (redit) retiré
    ("0007", 45.56, 48.47, "Habituellement, ce que tu vas essayer de faire pour l'instant, c'est"),
    ("0007", 52.72, 53.57, "le délivrer,"),                               # le 2e « le délivrer » : il l'écrit au même moment
    ("0007", 54.83, 57.40, "avoir de bons résultats sur les trois mois."),
    ("0007", 57.70, 61.53, "Et quand les trois mois seront terminés, tu vas essayer de l'upsell."),
    ("0007", 62.36, 65.03, "Seulement à ce moment-là, tu vas essayer de lui vendre des services supplémentaires"),
    ("0007", 68.61, 69.57, "ou quoi que ce soit d'autre."),
    ("0007", 70.17, 73.565, "Maintenant, ce que je veux que tu changes dès aujourd'hui dans ton business, c'est que"),   # V3 : jusqu'au vrai silence (73,13 rognait « business »)   # creux à 73,13 (-28 dB)
    ("0007", 75.05, 83.67, "quand tu onboardes ton client à 4000 euros, je veux que le jour de l'onboarding, le jour même, tu l'upsell avant même de commencer à délivrer."),
    ("0007", 83.99, 84.64, "Pourquoi ?"),                                 # « Pourquoi » 84,06-84,58 ; « Parce qu'en fait… » (84,74) redit
    ("0007", 88.25, 91.91, "En fait, c'est un mécanisme humain et psychologique qu'on a à peu près tous."),   # V3 : « Parce qu'en fait, c'est un… » (repris) retiré
    ("0007", 95.22, 103.60, "C'est que quand on prend une grande décision dans notre vie, on a envie de la prendre bien et ça jusqu'au bout. Donc quand ton client va te payer 4000 euros, c'est qu'il a pris la décision de changer"),   # creux 103,14 avant « et… »
    ("0007", 104.98, 110.26, "et il est plus déterminé que jamais à atteindre ta promesse, ce que tu promets à tes clients."),
    ("0007", 110.37, 126.38, "Donc c'est le moment où il est le plus enclin à payer. C'est comme par exemple quand tu vas faire un marathon et que tu commences à acheter les meilleures chaussures, la meilleure gourde, tous les équipements qui vont avec, alors que tu n'as jamais acheté rien de tout ça sur les dix dernières années. Donc tu vas pouvoir l'upsell"),   # creux 125,90 avant « et lui… »
    ("0007", 128.63, 133.68, "en lui mettant en face de lui des problèmes qu'il va rencontrer en travaillant sur ton offre à 4000 euros."),
    ("0007", 133.80, 140.13, "OK d'accord, tu vas travailler sur mon offre à 4000 €, tu auras plus de leads, plus de calls, mais tu auras un problème si tu n'as pas un bon process de nurturing."),
    ("0007", 140.22, 143.05, "Donc on va pouvoir te mettre pour 1000 euros"),
    ("0007", 143.16, 147.51, "pour te créer nous-mêmes ta séquence de nurturing et de relance sur tes leads."),
    ("0007", 148.41, 153.12, "Boom ! Tu transformes ton panier moyen de 4000 euros à 6000"),
    ("0007", 153.43, 157.51, "avant même d'avoir commencé à délivrer tes clients. Et rien ne t'empêche de les upsell"),
    ("0007", 157.92, 160.65, "après les avoir délivrés pendant quelques mois."),   # « ok ? » (160,08) retiré
]
e = mkedl(VID, [t[:4] for t in T], lead=0.0, tail=0.0)
cal = json.load(open(f"{PROJ}/travail/sync/calage.json"))
e["tablettes"] = {n: {"src": f"{PROJ}/{cal[n]['tab']}", "L": cal[n]["L"]} for n in {t[0] for t in T}}
e["grade"] = G_NUIT
e["grades"] = {n: G_NUIT for n in {t[0] for t in T}}
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
