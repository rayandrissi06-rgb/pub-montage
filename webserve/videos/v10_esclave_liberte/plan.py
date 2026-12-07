"""Vidéo 10 — script 10 : « Ça va te détruire d'entendre ça… esclave… commente LIBERTÉ ». Style webserve : bande 4:3 sur noir, un mot à
   la fois. Storytelling (le rêve de liberté -> l'esclavage -> la bonne nouvelle -> les process -> le document) -> musiques dramatiques
   + « à la cool » (2 + 2) ; mot-clé « LIBERTÉ » en gros et en couleur (règle de Reis).
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v10_esclave_liberte/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0050, paysage, hall du Fairmont en fin de journée) + plans de coupe sur les phrases -------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«» ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
INSERTS = [
    BR(w("tu", w("ça", w("tant"))), w("faire", w("ordres")), "IMG_0081.mov", 0.5, **V(1950)),   # « Tu voulais cette liberté financière et géographique, aucun patron pour te donner des ordres » : il marche, libre, dans une rue animée la nuit
    # « faire ce que tu veux, quand tu veux, où tu veux » : face caméra (le jet-ski IMG_6617 ne le montre pas assez)
    BR(w("tu", w("illusion")), w("et", w("patrons")), "IMG_0828.MOV", 13.0, **V(1790, cx=1485, zoom=1.6)),   # « Tu travailles 13 heures par jour… tes clients sont devenus tes patrons » : la nuit, place du Casino, au téléphone (0011 à 410 s : il y parlait face caméra, refusé)
    BR(w("ils", w("veulent")), w("sans", w("mer")), "0003", 178.5, face_y=0.40),           # « Ils peuvent vraiment aller se balader un mardi après-midi, 4 heures au bord de mer » : assis face à la mer (il ne regarde pas l'objectif)
    BR(w("tous", w("tester")), w("aujourd'hui", w("délégation")), "IMG_6820.MOV", 3.6, **V(2300)),   # « tester tous les meilleurs process de recrutement et de délégation » : au travail sur l'ordinateur face au port (0013 n'est plus dans les rushes ; le bureau IMG_9986 est trop court)
    BR(w("entre", w("délégation")), w("et", w("stable")), "IMG_0135.MOV", 7.3, **V(2000)),   # « fait entre 90 et 120 000 euros par mois de manière stable » : au volant du cabriolet, au soleil
    BR(w("ou", w("levier")), w("et", w("vie", w("kiffer"))), "IMG_1954.MOV", 13.8, **V(800, cx=540)),   # (clip 1080×1920) « ou tout simplement avoir la liberté de kiffer ta vie » : le G-Wagon, portière ouverte
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40} for k in range(len(B) - 1)})
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
CLE = [w("liberté", w("mot"))]                # le mot à commenter (pas le « liberté de kiffer ta vie » d'avant)
c.captions(min_show=0.10, cle=CLE)             # « LIBERTÉ » en gros, en couleur (Reis)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : storytelling -> 2 dramatiques (Exile, Always Beside, validés) + 2 « à la cool » (Facts, Mango Fizz) ;
#      temps fort = « Tu voulais cette liberté… » (après l'accroche)
from musiques import versions
DROP = B[2] / 30
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Exile", "B": "AlwaysBeside", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Exile"]
c.build()
c.mix_versions(VERSIONS)
