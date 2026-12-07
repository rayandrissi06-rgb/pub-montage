"""Vidéo 21 — script 21 : réaction au reel de hamzayacoubii_ (« Pourquoi tu te bats ? » : un jeune à 15 000 €/mois se fait reprendre
   par plus fort que lui) — « l'image parfaite de la force de l'entourage ». Fichier reçu le 04/11 : webserve/react vidéo /21 - Pourquoi
   tu te bats…, lien travail/react_sources/hamza_pourquoi_tu_te_bats.mp4 (64,6 s, -14,4 LUFS).
   Rush 0066 (paysage 4K, appartement de nuit, assis, téléphone à la main) : le reel joué par le téléphone (rush = reel + 0,636 jusqu'à
   24,6 s) ; il le met en PAUSE pour dire « Pour tous ceux qui sont dans la même situation que lui… regardez-la jusqu'à la fin », puis le
   relance (rush = reel + 6,025) ; sa réaction à partir de 72,4 s.
   Dérush bout par bout : travail/derush/bouts_0066.txt (seuil -22) ; écoutes isolées : travail/derush/ecoutes_reacts_1105.txt.
   Retiré : « Là, les gars, et… » (1re prise, la 2e repart à 73,65) ; « je sais pas quel âge il a là, il doit avoir… » (redit : on
   garde « …il ne sait pas quel âge il a, il doit avoir… » + « peut-être 19 ans » après le vrai silence de 81,64) ; « par… » (93,4,
   abandonné) ; « Il est en train de… » (103,5, abandonné) ; « Donc si… » ; « il est blâmé pour faire uniquement 15 000 euros par mois
   et du coup forcément beaucoup plus tiré vers… » (ABANDONNÉ et redit aussitôt « Il est forcément du coup beaucoup plus tiré vers le
   haut » ; aucun vrai silence après « par mois » pour garder le début : retiré en entier) ; « Dans énormément de cas, la différence
   entre votre situation de maintenant et la différence… » (1re prise) ; « Non et non mais non ».
   Lancer depuis la racine :  KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v21_react_entourage/coupes.py"""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from mkedl import mkedl
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
from grades import G_NUIT, G_REEL, grades

REEL = "webserve/travail/react_sources/hamza_pourquoi_tu_te_bats.mp4"
REEL_A = "[reel] " + "Pourquoi tu te branles ? Je sais pas justement, je sais pas C'est une question... La première fois quand je t'ai pris un appel de closing et que je t'ai closé pour la première fois Je t'ai demandé pourquoi je te branlais, tu m'as dit je sais pas, je t'ai dit on va faire la réponse ensemble aujourd'hui Pourquoi t'en as envie de te branler ? T'as fait un peu d'argent c'est bon t'es chill ? Non, en vrai je vais te dire Tu vois quand je t'ai rencontré j'avais une vraie raison de faire de l'argent Je pensais à ma mère, j'allais quitter les cours donc dans ma tête c'était fini, j'avais plus de fil et de sécurité, c'était fini Là je pense plus à rien, genre vraiment plus à rien du tout C'est-à-dire ? Je sais même pas pourquoi je fais de l'argent. Alors je te jure. T'as pas de vision ?"   # transcription du reel (travail/derush/reels_1105.txt)
REEL_B = "[reel] " + "Non. T'es vide de l'intérieur ? Ouais, dans ma tête c'est ça. Mais juste là, j'ai l'impression d'avoir vécu toute ma vie à travers le rêve des autres. Tu vois, tu sais, de voir des influences avec des lambeaux, des trucs et tout, des hôtels. Moi ça, ça me drive pas, je m'en fous en vrai. Genre je te jure, je m'en fous. Qu'est-ce qui te drive ? Je sais pas justement. Je sais pas. Est-ce que t'as médité sur la question déjà ? Ouais j'ai essayé mais ça a jamais mené à rien en fait. Je sais pas ce qui me drive, tu sais, je n'ai pas la réponse, je vais claquer des doigts, c'est bon. Mais de toute façon, tu as médité profondément sur le 100 et sur la question, qui est quand même lourde de sens aujourd'hui. Que tu penses que pour être sur un vrai step, un 100, 200, 300, 1 million par mois, que tu penses qu'il ne faut pas quelque chose de profond par lequel tu es driveé pour aller chercher ces résultats-là ? Je pense que si, en même temps, je pense que non. Parce que là, je fais de l'argent et moi, je trouve ça juste stylé de faire de l'argent, tu sais, c'est juste la perve de l'avoir fait. Je m'en fous de ton argent, je te jure, je m'en fous."
PAUSE = 24.08                                    # instant du reel où il le met en pause (rush 24,56 = fin de « t'as pas de vision »)
e = mkedl(VID, [
    ("0066", 0.70, 24.50, REEL_A),               # remplacé par le reel 0 -> PAUSE
    ("0066", 24.95, 29.60, "Pour tous ceux qui sont dans la même situation que lui, c'est une leçon énorme cette vidéo, regardez-la jusqu'à la fin."),
    ("0066", 30.10, 70.50, REEL_B),              # remplacé par le reel PAUSE -> fin
    ("0066", 73.60, 76.75, "Là, les gars, c'est l'image parfaite de la force de l'entourage."),
    ("0066", 77.10, 79.98, "C'est-à-dire qu'en fait, il est hyper jeune, il ne sait pas quel âge il a, il doit avoir"),
    ("0066", 81.64, 84.75, "peut-être 19 ans, et il fait 15 000 euros par mois."),
    ("0066", 84.93, 89.57, "En soi, par rapport au Français moyen, il est dans le top 0,05 %."),
    ("0066", 89.84, 93.03, "Et là, il est en train de se prendre une leçon de morale, justement,"),
    ("0066", 96.62, 98.36, "par quelqu'un qui est bien au-dessus de lui."),
    ("0066", 104.87, 111.20, "Il est en train de littéralement se faire engueuler parce qu'il ne travaille pas assez. Alors qu'il travaille peut-être plus que 95 % des Français."),
    ("0066", 112.76, 130.70, "Donc la même personne qui fait 15 000 euros par mois et qui a dans son entourage que des gens qui font 2000, 3000 euros par mois, il se sent comme le roi du monde. Il est acclamé, et justement, ça l'emmène à rester là où il est. La même version de cette personne qui fait 15 000 euros par mois, qui est entourée que par des gens qui font beaucoup plus que lui, et qui du coup, niveau mindset, sont beaucoup, beaucoup plus loin que lui,"),
    ("0066", 137.07, 139.02, "il est forcément du coup beaucoup plus tiré vers le haut."),
    ("0066", 147.24, 152.50, "Dans énormément de cas, la différence entre ta situation de maintenant et ta situation de toi qui fait 3-4 fois plus d'argent, c'est l'entourage."),
    ("0066", 154.23, 155.85, "Dans énormément de cas, et je le vois tous les jours."),
], lead=0.0, tail=0.0)
e["grade"] = G_NUIT
e["grades"] = grades({"0066": G_NUIT, "hamza_pourquoi_tu_te_bats": G_REEL})
PRE = "volume=-11.9dB"                           # reel -14,4 LUFS, voix du rush 0066 -26,3 LUFS : même niveau
e["segments"][0].update({"src": REEL, "in": 0.0, "frames": round(PAUSE * 30), "reel": True, "text": REEL_A, "pre": PRE})
e["segments"][2].update({"src": REEL, "in": PAUSE, "frames": round((64.55 - PAUSE) * 30), "reel": True, "text": REEL_B, "pre": PRE})
json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
