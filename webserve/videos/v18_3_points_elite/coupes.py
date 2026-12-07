"""Vidéo 18 — script 18 (copie du reel de hanskadss ; tournage du 02/11) : « J'ai passé les 4 dernières années de ma vie à faire ce que personne n'a fait…
   les 3 points sur lesquels mon parcours a détruit mes croyances » (vitesse d'exécution / les inputs / le plus fainéant gagne).
   Rush 0063 (paysage 4K, appartement de nuit, assis face caméra). Dérush bout par bout : travail/derush/bouts_0063.txt (seuil -22).
   Retiré : « Je vais essayer de cadrer la… », « J'ai passé… » ×5 ; « Et je vais t'expliquer exactement les trois points sur… » ×2 ;
   « Le premier point… » ×3 ; « Parce que 90 % du temps, » (1re) ; « Sauf que… » ×2 (dont « les lits te vuent ») ; « Deuxième point,
   j'ai… » ×2 ; « Dans la quête d'(énormes) objectifs » ×2 ; « Au contraire. » ; « Troisi… » ; « Celui qui… » ×3 ; « que tu trouveras
   toujours… » ; « Et au cumul, tu prends la… / tu prendras une… » ; « Abonne-toi ! / à votre doigt… / Abonne-toi à mon compte Insta,
   avant de… » ; « Je vais… / Et je vais être vulnérable. » (58-60,4 s).
   « Et je vais être vulnérable et honnête sur ce qu'il me manque pour passer à 300 000 euros par mois » : gardée (elle est dans le
   script 18, copié du reel), même si la suite ne revient pas dessus.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v18_3_points_elite/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0063", 20.04, 38.60, "J'ai passé les 4 dernières années de ma vie à faire ce que personne n'a fait. J'ai réussi le concours le plus prestigieux de France, le concours de première année de médecine, et j'ai continué jusqu'à être aujourd'hui en quatrième année. Et en parallèle, j'ai construit une agence de service en B2B, donc je vends des services à des entreprises, et je fais entre 90 et 120 000 euros par mois, tous les mois, depuis plus de 7 mois."),
    ("0063", 48.77, 52.88, "Et je vais t'expliquer exactement les trois points sur lesquels mon parcours a détruit mes croyances."),
    ("0063", 61.02, 64.85, "Et je vais être vulnérable et honnête sur ce qu'il me manque pour passer à 300 000 euros par mois."),
    ("0063", 77.31, 83.57, "Le premier point, c'est que la différence entre la version moyenne de moi-même et la version ultra élitiste de moi-même, c'est la vitesse d'exécution."),
    ("0063", 94.55, 98.45, "Parce que 90 % du temps, tu sais exactement ce que tu dois faire pour arriver à ton objectif,"),
    ("0063", 102.79, 105.34, "sauf que ce que tu fais en une semaine, l'élite le fait en un jour."),
    ("0063", 111.69, 115.93, "Et moi, j'ai senti cette différence en traînant avec des gars de mon âge qui faisaient trois fois plus d'argent que moi."),
    ("0063", 136.37, 140.54, "Deuxième point, j'ai dû apprendre à arrêter de me concentrer sur l'output, sur le résultat."),
    ("0063", 146.39, 161.34, "Quand tu es dans la quête d'un énorme objectif, il y a forcément des hauts et des bas, c'est inévitable. Et te concentrer uniquement sur l'output, sur le résultat, c'est la meilleure manière de diminuer la cadence quand tout va bien et au contraire de déprimer quand tout va mal."),
    ("0063", 173.21, 180.40, "Au contraire, te concentrer uniquement sur les inputs, donc sur les actions que tu mets en place pour arriver à ton objectif, te garantit de faire partie de l'élite à terme."),
    ("0063", 188.63, 191.58, "Enfin, troisième et dernier point, celui-là c'est le plus important d'ailleurs."),
    ("0063", 207.85, 213.58, "Celui qui gagne est toujours le plus fainéant. Tu dois tellement refuser de passer 20 heures sur une tâche"),
    ("0063", 215.36, 218.29, "que tu trouveras toujours un moyen de le faire en deux heures."),
    ("0063", 226.22, 228.95, "Et au cumul, tu prendras une avance que personne ne pourra rattraper."),
    ("0063", 239.78, 243.20, "Abonne-toi à mon compte Insta si tu as une agence qui vend des services en ligne,"),
    ("0063", 244.51, 246.20, "tu vas apprendre pas mal de choses."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0063": G_NUIT})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
