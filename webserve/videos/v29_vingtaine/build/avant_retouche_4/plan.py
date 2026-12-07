"""Vidéo 29 — script 29 (reel copié en français) : « Mon objectif dans ma vingtaine… je ne peux plus revenir en arrière… qui te pousse
   à viser plus… Bon, je vais dormir là les gars, dans une villa incroyable, bonne nuit à vous ». Histoire, la nuit -> musiques dramatiques.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v29_vingtaine/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0075, assis à la table, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("ma"), w("le", w("valent")), "IMG_7295.mov", 0.0, **V(2050)),                # « pour que ma trentaine, ma quarantaine, ma cinquantaine valent le coup d'être vécues » : face à une pagode au coucher du soleil
    BR(w("j'ai", w("d'autre")), w("même", w("arrière")), "IMG_2524.mov", 2.5, **V(2100)),   # « J'ai déjà fait trop de choses, j'ai déjà vu trop de choses » : au Japon, sous les portiques
    BR(w("que", w("monde", w("exposé"))), w("que", w("moi")), "IMG_0465.MOV", 58.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « que j'ai vu qu'il y avait des gens qui réussissaient beaucoup mieux que moi » : avec un ami, à la Porsche au coucher du soleil
    BR(w("puis", w("faire", w("trouver"))), w("ma", w("rapproché")), "IMG_0081.mov", 3.0, **V(1950)),       # « Puis je m'en suis rapproché, grandement rapproché » : il marche, la nuit
    BR(w("ma", w("rapproché")), w("et", w("brillante")), "IMG_0135.MOV", 8.0, **V(2000, yeux=0.33)),   # « Ma vie a commencé à devenir brillante » : au volant du cabriolet, au soleil (dans la Porsche à 90 s on ne le voyait pas)
    BR(w("dans", w("gars")), w("bonne"), "IMG_1134.mov", 10.2, **V(2250)),                   # « dans une villa incroyable » : la villa, de nuit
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

# ---- musiques : histoire -> 2 dramatiques (Always Beside, Exile, validées) + 2 « à la cool » (Still Trying, Mango Fizz) ; temps fort = « C'est ça que je veux »
from musiques import versions
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "AlwaysBeside", "B": "Exile", "C": "StillTrying", "D": "MangoFizz"})
c.music = VERSIONS["A_AlwaysBeside"]
c.build()
c.mix_versions(VERSIONS)
