"""Vidéo 06 — script 6 : réaction au reel « Fais-toi plaisir » (fichier dans webserve/react vidéo/, lien travail/react_sources/fais_toi_plaisir.mp4).
   Rush 0044 (vertical 1728×3072, hall de l'hôtel Fairmont à Monaco, de jour, assis, téléphone orange) : 4,4-35,4 s = le reel joué par
   son téléphone (rush = reel + 4,408 s, corrélation du son : webserve/kit_ws/synchro_son.py), puis sa réaction (plusieurs reprises).
   Dérush bout par bout : travail/derush/bouts_0044.txt ; écoutes isolées : travail/derush/ecoutes_v06.txt.
   Points de coupe = instants RÉELS dans un vrai silence (mkedl lead=0, tail=0), vérifiés au profil (kit_ws/profil_coupe.py).
   Retiré (faux départs et reprises) : « Les amis, les amis… » ×7 et la 1re prise de la 1re phrase ; « La manière de… / En fait, la
   manière… / … va dire… C'est mort » ; « La seule chose qui… » ×2 ; « Je vous dis… mais Reis » ; « c'est facile pour toi » (redit en
   entier juste après : on garde « C'est facile pour toi dans ton esprit… ») ; « En fait, tu vas te retrouver… » ×2.
   Gardé tel quel : « Et la raison sur un point » (= « Et il a raison sur un point ») ; « c'est ton niveau de revenu » (le script dit
   « d'augmenter ton niveau de revenu »).
   APRÈS le resserrage (seuil -16), bornes retouchées avec webserve/kit_ws/ajuster_bornes.py (ne pas relancer coupes.py sans les refaire) :
   90,30 (fin de « revenu ») ; 126,34 ; « concentres | sur » remis d'un seul tenant (127,05) ; « Et ce qu'il décrit » (74,40) ; fin 151,89.
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v06_react_fais_toi_plaisir/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_JOUR, G_REEL, grades     # étalonnage retenu « entre standard et naturel »

REEL = "webserve/travail/react_sources/fais_toi_plaisir.mp4"
e = mkedl(VID, [
    ("0044", 4.70, 34.85, "Fais-toi plaisir, achète des vêtements, achète des parfums. Demain tu vas mourir, tu vas tout laisser ici. Pas me dire, ouais moi je mets de côté. Ouais, mets de côté, mais investis, investis. Fais de l'argent pour ramener plus d'argent. Fais rentrer plus d'argent que ce que tu dépenses. Combien ? 2000, fais rentrer 4. Tu dépenses 4, fais rentrer 8. C'est comme ça la vie. Pas me dire, ouais je mets de côté les 500 euros, tu mets de côté. Non, moi je préfère les dépenser pour mon état psychologique. Hammam, salle de sport, vêtements, tout. Je dépense tout, oui. Je me fais plaisir. Parce que je ne sais pas quand je vais mourir, c'est tout, voilà, droit au but."),   # remplacé ci-dessous par le reel lui-même
    ("0044", 52.70, 56.33, "Les amis, ce qu'il vient de dire là, c'est très important que vous l'appliquiez, mais pas pour les raisons que vous pensez."),
    ("0044", 69.60, 81.45, "En fait, la manière dont vous voyez l'argent va directement impacter à quel point votre poche sera remplie. Et ce qu'il décrit là, c'est une mentalité d'abondance. Et il a raison sur un point, c'est qu'économiser de l'argent ne changera absolument rien à ta situation financière."),
    ("0044", 87.95, 90.32, "La seule chose qui peut changer la donne, c'est ton niveau de revenu."),
    ("0044", 109.58, 117.92, "Tu vas me dire, oui mais Reis, en quoi dépenser plus d'argent, ça va me faire en gagner plus ? Parce qu'en fait, quand tu rentres dans cette mentalité d'abondance, à ce moment-là, l'argent, c'est plus une ressource rare pour toi."),
    ("0044", 120.85, 128.75, "C'est facile pour toi dans ton esprit de le faire rentrer, de le faire sortir. Ce n'est pas grave de le faire sortir, parce que tu te concentres sur ce qui le fait rentrer en volume."),
    ("0044", 146.25, 151.90, "En fait, tu vas te retrouver obligé d'aligner tes finances avec ta mentalité pour ne pas mourir de faim, tout simplement."),
], lead=0.0, tail=0.0)
e["grade"] = G_JOUR
e["grades"] = grades({"0044": G_JOUR, "fais_toi_plaisir": G_REEL})
# 1er morceau = le reel lui-même (image + son propre) : de 0,30 s (« Fais-toi plaisir » à 0,40) à 30,45 s (« …droit au but » finit à 30,32)
e["segments"][0].update({"src": REEL, "in": 0.30, "frames": round((30.45 - 0.30) * 30), "reel": True,
                         "text": "[reel] " + e["segments"][0]["text"],
                         "pre": "volume=3.5dB"})       # reel -14,3 LUFS, rush 0044 -10,6 LUFS : même niveau que sa voix
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
