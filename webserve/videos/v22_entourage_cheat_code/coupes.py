"""Vidéo 22 — script 22 : « Le fait d'être entouré de gars comme Matis Clouet, Mickael Wu, mon associé… c'est un CHEAT CODE… toi aussi tu
   peux avoir cet entourage du jour au lendemain, je vais te montrer comment » + la méthode (improvisée) : un compte Instagram et un
   YouTube, suivre les 5 plus gros acteurs, activer les suggestions, aller dans leurs abonnements, consommer leur contenu tous les jours.
   Rush 0067 (paysage 4K, appartement de nuit, assis face caméra). Dérush bout par bout : travail/derush/bouts_0067.txt (seuil -23) ;
   méthode retranscrite par fenêtres calées sur les pauses (travail/derush/ecoutes_1102e.txt).
   Noms : orthographe du script (« matis clouet, mickael wu ») -> word_fixes.json.
   Retiré : l'accroche ×6 (gardée : 30,9-39,9 s, complète) ; « C'est un cheat code. / C'est littéralement un cheat code et avec un
   entourage comme ça, c'est… » ; « Et tu dis… / Et… / Et tu ne le sais pas. » ×2 ; « sont… donc… » (« les réseaux sociaux | ce sont tes
   meilleurs amis ») ; « Et qui… » (156,3 s) ; « Et… / Et ce que tu… » (164,6-166 s) ; « d'être… et… » (« le fait | d'être submergé »,
   coupe dans la fermeture du « d ») ; « Ça… / C'est… » (180,5 s) ; « plus puissant, pardon » (192,9-193,8 s ;
   le 1er « plus puissant » est gardé d'un seul tenant : couper « encore | puissant » faisait perdre « plus », vu au contrôle du texte complet) ; « Et tu peux aller voir les vidéos de tous les acteurs
   justement de ta chaîne » (redit juste après : gardée la 2e).
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v22_entourage_cheat_code/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, grades     # étalonnage retenu, version « nuit » (LED chaudes)

e = mkedl(VID, [
    ("0067", 30.77, 40.06, "Le fait d'être entouré de gars comme Matis Clouet, d'échanger avec Mickael Wu, mon associé, et tous mes autres potes qui font tous globalement entre 50 et 500 000 euros par mois,"),
    ("0067", 55.05, 60.13, "c'est littéralement un cheat code, et avec un entourage comme ça, ça devient très facile de faire des millions d'euros par an."),
    ("0067", 66.07, 70.58, "Et tu ne le sais pas encore, mais toi aussi tu peux avoir un entourage comme ça du jour au lendemain. Je vais te montrer exactement comment."),
    ("0067", 79.72, 92.34, "En passant par les réseaux sociaux. En fait, on a trop l'impression que notre entourage, c'est les gens avec qui on reste dans la vraie vie. Si t'as pas encore la chance de pouvoir côtoyer des personnes comme ça dans la vraie vie, les réseaux sociaux,"),
    ("0067", 94.48, 107.75, "ce sont tes meilleurs amis. Alors, je vais t'expliquer comment tu vas faire. Tu vas prendre un compte Instagram, ok, dans un premier temps, et un YouTube. Tu vas recréer un compte Instagram de nouveau, ok ? Tu vas aller"),
    ("0067", 108.98, 135.55, "follow les 5 plus gros acteurs de ton marché, et ça, peu importe. Tu veux réussir dans le business, tu prends les 5 plus gros acteurs dans ton business model. Tu veux réussir dans le sport, tu prends les 5 plus grosses figures d'autorité dans ton sport, qui partagent de la valeur, etc. Et sur chacun de leurs comptes, tu actives les suggestions sur Instagram, ok. Et donc, de ces cinq comptes, tu vas pouvoir en tirer"),
    ("0067", 138.85, 155.55, "plein, plein, plein de comptes. Donc tu vas littéralement pouvoir passer de 5 comptes à une cinquantaine, ok ? Et sur ces 50 comptes, tu vas aller dans leurs abonnements, et encore une fois chercher justement des gens qui te donnent de la valeur"),
    ("0067", 156.73, 164.45, "et qui sont beaucoup plus loin que toi sur la chose que tu vises, ok ? Et tu vas commencer à consommer leur contenu tous les jours, forcément, vu que tu t'es abonné à eux."),
    ("0067", 166.78, 174.35, "Et tu es énormément impacté par ce que tu penses et ce que tu entends. Et ce que tu entends devient ce que tu penses, et ce que tu penses devient ce que tu aimes. Donc littéralement, le fait"),
    ("0067", 176.08, 180.30, "d'être submergé de pensées, de paroles de gens comme ça tous les jours sur ton téléphone,"),
    ("0067", 181.57, 186.10, "ça te donne exactement le même pouvoir que si tu avais un entourage de mecs comme ça."),
    ("0067", 187.32, 192.62, "Sur YouTube, tu vas me faire exactement la même chose. Et là, c'est encore plus puissant,"),
    ("0067", 194.08, 206.80, "parce que c'est un format long, d'accord ? Donc sur Instagram, un mec va pouvoir te donner 2 minutes de valeur, sur YouTube il va pouvoir t'en donner 30 minutes, ok ? Sur une seule vidéo."),
    ("0067", 211.73, 216.20, "Et tu peux aller voir les vidéos de tous les acteurs de ton domaine que tu as pu trouver."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0067": G_NUIT})
e["tablettes"] = {"0067": {"src": "webserve/rush/ScreenRecording_11-02-2026 23-39-54_1.mp4", "L": 78.8}}   # format tablette : calage vérifié (travail/sync/calage.json, 04/11)
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
