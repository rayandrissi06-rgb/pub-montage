"""Vidéo 28 — script 28 : « J'ai fait 92 000 euros le mois dernier, il y a 4 ans je travaillais à Carrefour… 3 signes qui montrent que
   tu es fait pour entreprendre ». Liste (même format que les v13 / v23).
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v28_92k_carrefour/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0073, assis à la table, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("et", w("place")), w("c'est", w("toi", w("et", w("place")))), "IMG_9987.MOV", 0.0, **V(1850)),   # « et que recevoir des ordres, c'est pas fait pour toi » : il s'éloigne dans un grand bureau vide (l'accroche reste face caméra) ; clip de 3,13 s : finir avant « c'est pas normal »
    BR(w("dernier", w("ordres")) - 2, FIN, "IMG_2524.mov", 0.3, **V(2100)),           # « Et le dernier signe, c'est que tu es prêt à gagner moins d'argent pour être plus libre… » : au Japon, sous les portiques
]
INSERTS[-1]["f"][1] = cut(w("mais", w("libre")))     # jusqu'à « Mais tu es vraiment prêt… » (face caméra pour finir)
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40, "yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers, tête entière, sans zoom ajouté (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : liste -> 2 dramatiques (Winning, Exile) + 2 « à la cool » ; temps fort = « Le premier signe »
from musiques import versions
DROP = B[2] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
