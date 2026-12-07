"""Vidéo 25 — script 25 : « Personne n'est assez courageux pour le dire… sans mon associé… l'argent, c'est la meilleure des choses,
   mais uniquement si tu as un bon entourage ». Histoire : lifestyle (voitures, voyages, palaces) puis les potes.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v25_associe_argent/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0070, assis, appartement de nuit) + plans de coupe lifestyle sur les bonnes phrases ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("et", w("ans")), w("toutes", w("voitures")), "IMG_0470.MOV", 71.0, **V(2350)),       # « j'ai conduit toutes les plus grosses voitures du monde » : sa Porsche au coucher du soleil
    BR(w("toutes", w("voitures")), w("je", w("tête")), "IMG_1954.MOV", 13.3, **V(480, cx=540)),   # « Toutes les plus grosses voitures du monde que tu peux imaginer dans ta tête » (« je les ai toutes conduites » face caméra) : au volant du G-Wagon, la nuit (clip 1080×1920)
    BR(w("j'ai", w("toutes", w("conduites"))), w("je", w("monde", w("tour"))), "IMG_2524.mov", 0.3, **V(2100)),   # « J'ai fait le tour du monde à 20 ans » : au Japon, sous les portiques
    BR(w("je", w("monde", w("tour"))), w("je", w("encore")), "IMG_2262.mov", 0.3, **V(2100)),   # « je suis encore en train de faire le tour du monde » : Tokyo (après 2,7 s la caméra le quitte)
    BR(w("j'ai", w("année")), w("j'ai", w("restaurants")), "IMG_7455.MOV", 0.0, **V(2050, cx=970)),   # « J'ai mangé dans les meilleurs restaurants » : à table, restaurant de plage
    BR(w("j'ai", w("restaurants")), w("j'ai", w("palaces")), "IMG_1303.mov", 31.0, **V(2150)),   # « j'ai dormi dans les plus grands palaces » : il traverse le hall d'un palace (5397 trop sombre et flou)
    BR(w("j'ai", w("palaces")), w("j'ai", w("villas")), "IMG_1134.mov", 9.8, **V(2250)),   # « j'ai dormi dans les plus grandes villas » : à la table au bord de la piscine de la villa, de nuit
    BR(w("parce", w("dingue")), w("avoir", w("potes")), "IMG_0837.MOV", 0.3, **V(2000)),   # « parce que j'étais avec mes meilleurs potes » : avec un ami, dans l'escalier d'un palace
]
INSERTS.append(BR(w("tout", w("absolument", w("villas"))), w("donc", w("vécu", w("villas"))), "IMG_0831.MOV", 26.0, **V(1920, yeux=0.33)))   # 08/11 : « tout fait, tout essayé, tout vécu » — il attrape la caméra (tête hors cadre 32,7-34,7 s) : place du Casino, devant un G noir
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40, "yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers, tête entière, sans zoom ajouté (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : histoire -> 2 dramatiques (Always Beside, Exile, validées) + 2 « à la cool » (Mango Fizz, Still Trying) ; temps fort = « Tout le monde pense que l'argent… »
from musiques import versions
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "AlwaysBeside", "B": "Exile", "C": "MangoFizz", "D": "StillTrying"})
c.music = VERSIONS["A_AlwaysBeside"]
c.build()
c.mix_versions(VERSIONS)
