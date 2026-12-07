"""Vidéo 09 — script 9 : « Est-ce que l'argent rend heureux ? » (le script dit « Copier » la vidéo « L'argent rend t'il heureux »
   de webserve/react vidéo/ : même idée, dite par Reis — ce n'est pas une réaction).
   Rush 0049 (paysage 4K, hall de l'hôtel Fairmont à Monaco, de jour, assis face caméra). « Je m'assois pour le hook » (19,7 s), puis
   la prise : aucun clap ni bruit avant l'accroche (22,6 s).
   Dérush bout par bout : travail/derush/bouts_0049.txt ; écoutes isolées : travail/derush/ecoutes_v09_v10.txt.
   Points de coupe = instants RÉELS dans un vrai silence (mkedl lead=0, tail=0), vérifiés au profil (kit_ws/profil_coupe.py).
   Retiré (faux départs et reprises) : les 3 premières accroches ; « L'autre, t'en as tous les… » ; « Le moment où t'as… » ×4 ;
   « C'est… » et « C'est tout ce qui… » (redit juste après) ; « Donc je… / Donc la même ressource… » ; « En fait, ça te permet
   juste… » ×3 ; la 1re « En fait, exactement les mêmes choses que tu ferais… » ; « Et t'es pas… ».
   APRÈS le resserrage (seuil -13) : bords des morceaux remis aux coupes vérifiées (webserve/kit_ws/restaurer_bords.py), dont le début
   de « c'est tout ce qu'il me faut » (51,65 : le resserrage avait rogné le « c' » soufflé). Ne pas relancer coupes.py sans les refaire.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v09_argent_heureux/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, grades     # étalonnage retenu « entre standard et naturel »

e = mkedl(VID, [
    ("0049", 22.45, 29.15, "Est-ce que l'argent rend heureux ? Je peux répondre maintenant parce que j'en ai. En fait, l'argent, c'est comme l'eau."),
    ("0049", 41.50, 45.79, "Le moment où t'as hyper soif et qu'il n'y a pas d'eau à côté de toi, tu penses qu'à ça, tu dis donnez-moi de l'eau,"),
    ("0049", 51.65, 64.45, "c'est tout ce qu'il me faut pour être heureux à l'instant T, parce que t'en manques, littéralement. Là, aujourd'hui, tu regardes ma vidéo, t'as de l'eau, il y en a partout à côté de toi, et donc t'es pas en train de conscientiser à quel point t'as de la chance d'avoir de l'eau. T'as juste de l'eau et t'en bois et c'est ok."),
    ("0049", 70.45, 87.60, "Donc la même ressource n'a pas du tout la même valeur en fonction du contexte. L'argent, c'est exactement pareil. Le jour où t'en as pas, c'est la fin du monde, tu penses qu'à ça, et tu pourras jamais être heureux tant que t'en as pas. Le jour où t'en as, c'est pas le fait d'en avoir qui te rend heureux. Toi, c'est pas le fait d'avoir de l'eau tous les jours et de pouvoir boire qui te rend heureux."),
    ("0049", 96.90, 111.65, "En fait, ça te permet juste de ne plus y penser, et que ton espace mental soit libéré pour, en fait, apprécier ce que tu vas faire au quotidien. Les choses simples, d'accord ? Ton petit déjeuner, la petite balade que tu vas te faire le matin, le café que tu vas te boire à 13 heures, etc."),
    ("0049", 116.50, 122.95, "En fait, exactement les mêmes choses que tu ferais sans avoir d'argent, tu commences à les apprécier, parce qu'en fait, t'as cet espace dans ta tête qui est libéré."),
    ("0049", 126.85, 132.30, "Et tes pensées ne sont pas brouillées par le fait qu'il te faut absolument de l'argent, sinon là je vais mourir de faim. Tu vois ce que je veux dire ?"),
], lead=0.0, tail=0.0)
e["grade"] = G_JOUR
e["grades"] = grades({"0049": G_JOUR})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
