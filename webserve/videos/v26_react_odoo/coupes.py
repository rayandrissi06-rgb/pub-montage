"""Vidéo 26 — script 26 : réaction à l'interview du fondateur milliardaire d'Odoo (reel de yomidenzel : « Ma richesse, c'est la
   société… je me suis même endetté pour racheter des parts… j'irais faire quoi à la plage ? ») — « le point commun de tous les
   entrepreneurs : on commence pour la belle vie et au final on prend du plaisir à faire grossir la société ». Fichier reçu le 04/11 :
   webserve/react vidéo /26 - Fondateur Odoo…, lien travail/react_sources/odoo_fondateur.mp4 (66,0 s, -14,1 LUFS).
   Rush 0071 (paysage 4K, appartement de nuit, assis, téléphone à la main) : le reel joué par le téléphone (rush = reel + 0,188 jusqu'à
   23 s) ; PAUSE : « Ce qu'il dit, ça révèle beaucoup de choses sur la vie de beaucoup d'entrepreneurs » ; reprise (rush = reel + 4,804) ;
   sa réaction à partir de 70,4 s.
   Dérush bout par bout : travail/derush/bouts_0071.txt (seuil -22) ; écoutes isolées : travail/derush/ecoutes_reacts_1105.txt.
   Retiré : « qui touche, je trouve » (redit : « …quelque chose que je trouve qui touche… 95 % des entrepreneurs ») ; « ça… » (faux
   départ avant « ça ne te fait plus rien ») ; la fin « Pourquoi ? On sait pas, parce que c'est un jeu… tu as plus d'équipe, tu as plus
   de… Je sais pas » (RETIRÉE EN ENTIER : elle se perd, et aucun vrai silence ne permet de s'arrêter sur « comme un jeu » ou « d'équipe ») :
   la vidéo finit sur « …tout ce que tu veux, c'est de développer ta société. »
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v26_react_odoo/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, G_REEL, grades

REEL = "webserve/travail/react_sources/odoo_fondateur.mp4"
REEL_A = "[reel] " + "Tu fais quoi d'être milliardaire ? Rien, mais je ne suis pas milliardaire comme les gens pensent. Je n'ai pas des millions sur un compte. Je n'ai même pas un million. J'ai une petite voiture, je n'ai pas de maison, je vis dans la maison de ma femme. Ma richesse, c'est la société. J'ai juste des parts d'Andou, mais comme je ne souhaite pas les vendre, ça ne se transforme pas en cash. Et d'ailleurs, c'est l'inverse. Dans toutes les précédentes opérations, j'ai acheté des parts."   # transcription du reel (travail/derush/reels_1105.txt)
REEL_B = "[reel] " + "J'ai essayé de regrappiller des parts aux investisseurs. Donc tu es all-in dans ta boîte. C'est l'inverse, je me suis même endetté pour racheter des parts de ma boîte. tu as une boîte qui vaut autant, pourquoi tu travailles, pourquoi tu ne vends pas une partie de tes parts, tu lèves un petit peu le pied, tu fais un tour du monde, etc. Est-ce que c'est des choses qui sont passées par ta pensée ou vraiment pas du tout ? Et tu vois, aller craquer un marché, aller péter un Shopify et faire quelque chose de vachement mieux, ou un SAP, à l'époque j'ai fait BorisAP. Avoir des millions d'utilisateurs qui sont contents, c'est génial, c'est excitant. À côté de ça, j'irais faire quoi à la plage ? D'ailleurs, une vacance sur deux, je ne vais pas avec ma famille, ils vivent en tout seul, parce que moi j'aime bien travailler, j'adore ce que je fais. Et donc j'ai rien de mieux Et rien de plus impactant dans le monde que je pourrais faire qu'Odou Odou a vraiment un énorme impact Qu'est-ce que je pourrais faire de mieux que ça ? J'ai rien quoi"
PAUSE = 22.16                                    # instant du reel où il le met en pause (rush 22,99 = fin de « j'ai acheté des parts »)
e = mkedl(VID, [
    ("0071", 0.30, 22.90, REEL_A),
    ("0071", 23.35, 26.62, "Ce qu'il dit, ça révèle beaucoup de choses sur la vie de beaucoup d'entrepreneurs."),
    ("0071", 27.70, 70.30, REEL_B),
    ("0071", 70.40, 78.42, "Alors, lui, c'est un entrepreneur qui a une boîte qui vaut plus d'un milliard. En plus, c'est à l'extrême, il n'a rien à voir avec nous, qui sommes des petites fourmis par rapport à lui."),
    ("0071", 78.95, 81.92, "Mais ça révèle quelque chose que je trouve qui touche"),
    ("0071", 84.15, 86.75, "95 % des entrepreneurs, même plus."),
    ("0071", 86.88, 93.50, "En fait, au début, on commence pour avoir la belle vie, le lifestyle, la liberté géographique, financière, etc. Et en fait, à un moment,"),
    ("0071", 94.62, 98.10, "ça ne te fait plus rien, ça ne t'attire plus, et tout ce que tu veux, c'est de développer ta société."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0071": G_NUIT, "odoo_fondateur": G_REEL})
PRE = "volume=-14.5dB"                           # reel -14,1 LUFS, voix du rush 0071 -28,6 LUFS : même niveau
e["segments"][0].update({"src": REEL, "in": 0.0, "frames": round(PAUSE * 30), "reel": True, "text": REEL_A, "pre": PRE})
e["segments"][2].update({"src": REEL, "in": PAUSE, "frames": round((65.90 - PAUSE) * 30), "reel": True, "text": REEL_B, "pre": PRE})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
