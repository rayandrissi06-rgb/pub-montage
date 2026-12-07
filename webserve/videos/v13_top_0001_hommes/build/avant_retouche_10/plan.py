"""Vidéo 13 — script 13 : « Je fais partie du top 0,001 % des hommes… 3 choses… abonne-toi ». Style webserve : bande 4:3 sur noir, un mot
   à la fois. Mindset / liste (même format que la v08 « 3 croyances ») -> 2 dramatiques + 2 « à la cool » ; temps fort sur « Numéro 1 ».
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v13_top_0001_hommes/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0019, paysage, appartement de nuit) + plans de coupe sur les phrases ------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«» ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
INSERTS = [
    BR(w("gagne"), w("en", w("gagne")), "IMG_0465.MOV", 106.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # yeux au tiers, tête entière (08/11)   # « Il gagne plus de 100 000 euros par mois » : assis sur sa Porsche au coucher du soleil
    BR(w("convaincu"), w("tout", w("hasard")), "IMG_1303.mov", 32.0, **V(2150)),              # « …que tu peux bouffer ces élites-là, que tu peux les manger, ça ne se fera jamais par hasard » : il traverse le hall d'un palace
    BR(w("tant", w("n'existe")), w("tu", w("dors") + 3), "IMG_1134.mov", 9.8, **V(2250)),     # « Tant que tu ne dors pas, tu travailles. » (on ne le voit dans le clip qu'entre 9,8 et 12 s) : il travaille de nuit au bord de la piscine
    BR(w("ne", w("3")), w("le", w("voyage")), "IMG_2524.mov", 2.0, **V(2100)),                # « ne laisse jamais un mois passer sans partir en voyage » : au Japon, sous les portiques
    BR(w("le", w("voyage")), w("qu'aucun"), "IMG_7295.mov", 0.3, **V(2050)),                  # « Le voyage te donnera accès à des niveaux de conscience » : face à une pagode au coucher du soleil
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

# ---- musiques : mindset en liste -> 2 dramatiques (Winning, Exile, validées par Reis) + 2 « à la cool » (Facts, Mango Fizz) ;
#      temps fort = « Numéro 1 »
from musiques import versions
DROP = B[2] / 30
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
