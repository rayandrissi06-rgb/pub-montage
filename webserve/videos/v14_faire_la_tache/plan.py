"""Vidéo 14 — script 14 : « Te préparer à faire la tâche, c'est pas faire la tâche… La seule façon de faire cette tâche, c'est de
   faire cette tâche ». Style webserve : bande 4:3 sur noir, un mot à la fois. Format court et percutant.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v14_faire_la_tache/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0020, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    # 08/11 : plans de coupe sur les moments où il lit son texte (« pour pas qu'on le voie regarder son texte ») ; têtes entières (yeux au tiers)
    BR(w("te", w("truc")), w("dire"), "IMG_0829.MOV", 11.2, **V(1900, yeux=0.33)),            # « Te faire une to-do list pour faire le truc… » (coup d'œil au texte vers 4 s) : il marche place du Casino en regardant son téléphone
    BR(w("dire"), w("te", w("dire")), "IMG_0828.MOV", 14.5, **V(1790, cx=1485, zoom=1.6, yeux=0.33)),   # « Dire à tout le monde que tu vas faire la tâche… » : la nuit, place du Casino, téléphone à l'oreille
    BR(w("te", w("tâche", w("dire")) + 1), w("détester", w("détester") + 1), "0003", 177.6, cx=864, cy=1100, face_y=0.40, yeux=0.33),   # « Te détester parce que t'as pas fait le truc » : seul, assis face à la mer
    BR(w("lire"), w("lire", w("lire") + 1), "IMG_1134.mov", 9.8, **V(2250, yeux=0.33)),      # « Lire comment faire la tâche, c'est pas faire la tâche » (il lit son texte, 13,7-14,8 s) : il travaille de nuit à une table, au bord de la piscine
    BR(w("seule") - 1, FIN, "IMG_6820.MOV", 1.0, **V(2200)),                                  # « La seule façon de faire cette tâche, c'est de faire cette tâche » (coup d'œil au texte vers 18,4 s) : il travaille sur son ordinateur face au port (jusqu'à la fin)
]
INSERTS[-1]["f"][1] = B[-1]                    # le dernier plan de coupe tient jusqu'à la fin de la vidéo
# 09/11 : « t'as coupé juste après qu'il commence à tourner les yeux » — ses yeux quittent la caméra ~0,3 s AVANT les plans de coupe
# (vers 3,4 s et 13,3 s, vu à 0,1 s près) : chaque plan de coupe commence 0,4 s plus tôt, avant le premier mouvement des yeux
# (vérifié image par image sur la v3 : les yeux descendent à 3,20 s et vers 13,0 s -> départs à 3,03 s et 12,97 s ; le clip de nuit
#  repart de 9,8 s : à 9,4 s la table est encore vide)
for b_ in INSERTS:
    if b_["src"] == "IMG_0829.MOV": b_["f"][0] = 91; b_["in"] = 10.6
    if b_["src"] == "IMG_1134.mov": b_["f"][0] = 389; b_["in"] = 9.8
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40, "yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers, tête entière (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : motivation courte -> 2 dramatiques (Winning, Exile) + 2 « à la cool » (Facts, Mango Fizz) ; temps fort = « Te détester »
from musiques import versions
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
