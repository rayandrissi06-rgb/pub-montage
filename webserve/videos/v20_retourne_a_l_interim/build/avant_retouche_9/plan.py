"""Vidéo 20 — script 20 (reel de Hamza Yacoubi refait à sa sauce) : « Retourne à l'intérim… Il est 2 heures du matin… nous, on est
   faits pour ça… tu nous laisses gérer ça ». Coup de gueule, histoire -> musiques dramatiques.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v20_retourne_a_l_interim/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0064, assis, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("à", w("contenu")), w("peut-être"), "IMG_0828.MOV", 13.0, **V(1790, cx=1485, zoom=1.6, yeux=0.33)),   # « À 3 heures du matin, j'aurai un appel de vente » : la nuit, au téléphone, place du Casino
    BR(w("je", w("enchaîner")), w("peut-être", w("content", w("enchaîner"))), "IMG_0470.MOV", 86.0, **V(2350)),   # « je vais peut-être gagner 10 000 euros, demain je vais être hyper content » : il monte dans sa Porsche
    BR(w("et", w("jours", w("pendant"))), w("je", w("vie")), "0003", 177.6, cx=864, cy=1100, face_y=0.40, yeux=0.33),   # « et d'un coup je remets en question toute ma vie » : seul, face à la mer
    BR(w("puis"), w("ensuite"), "IMG_0465.MOV", 95.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),          # « Puis d'un coup, je me prends pour le loup de Wall Street » : assis sur sa Porsche au coucher du soleil
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40, "yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers, tête entière, sans zoom ajouté (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : coup de gueule / histoire -> 2 dramatiques (Exile, Winning) + 2 « à la cool » ; temps fort = « Il est 2 heures du matin »
from musiques import versions
DROP = t(w("il", w("épreuve"))) - 0.1
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Exile", "B": "Winning", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Exile"]
c.build()
c.mix_versions(VERSIONS)
