"""Vidéo 24 — script 24 : « Cette nuit, j'ai fait un rêve… sans mon associé… comment trouver l'associé qui te fera avancer 10 fois
   plus vite ». Histoire courte + conseil.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v24_reve_associe/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0069, assis, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("la", w("ruiné")), w("je", w("personnes")), "IMG_2262.mov", 0.3, **V(2100)),             # « travailler avec le mauvais associé, ça a ruiné la vie de plusieurs millions de personnes » : dans la foule à Tokyo
    BR(w("je", w("personnes")), w("donc", w("vite")), "IMG_1954.MOV", 13.3, **V(480, cx=540)),   # 08/11 : au volant du G, de nuit (avant : cabriolet IMG_0135, visage coupé au bord du clip)                 # « comment trouver l'associé qui te fera avancer 10 fois plus vite » : au volant du cabriolet
    BR(w("qui", w("personne")), w("qui", w("cœur")), "IMG_1303.mov", 20.0, **V(2150)),   # 08/11 : il traverse le hall en entier (avant : 3,5 s, gros plan de dos sans la tête)       # « qui a plus d'ambition que toi, qui n'a pas d'ego… » : il traverse le hall d'un palace
    BR(w("et", w("addiction")), w("aussi"), "IMG_0465.MOV", 100.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « et qui a déjà eu des grosses victoires dans sa vie hors business » : assis sur sa Porsche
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

# ---- musiques : histoire courte -> 2 dramatiques (Exile, Always Beside, validées) + 2 « à la cool » ; temps fort = « Donc je vais t'expliquer »
from musiques import versions
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Exile", "B": "AlwaysBeside", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Exile"]
c.build()
c.mix_versions(VERSIONS)
