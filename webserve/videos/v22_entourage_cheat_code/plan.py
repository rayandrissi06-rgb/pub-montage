"""Vidéo 22 — script 22 : « Le fait d'être entouré de gars comme Matis Clouet, Mickael Wu, mon associé… c'est un CHEAT CODE… je vais
   te montrer comment » + la méthode (Instagram et YouTube : suivre les 5 plus gros acteurs, les suggestions, leurs abonnements). Valeur.
   FORMAT TABLETTE (04/11, enregistrement d'écran 23-39-54 reçu) : accroche caméra seule avec plans de coupe (kit_tab/bake_cam.py les
   prend en charge depuis le 04/11), puis écran partagé caméra + tablette dès qu'il écrit (« En passant par les réseaux sociaux »).
   (Version face caméra + plans de coupe d'avant : plan_sans_tablette.py.)
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v22_entourage_cheat_code/plan.py
   puis kit_tab/bake_cam.py et kit_tab/bake_tab.py (si les plans ont changé), puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import plans
from compose_tab import CompTab

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre imposé
FIN = len(W_) - 1

# écran partagé : 0,5 s avant le 1er trait d'encre (build/tab_info.json, fait par bake_tab.py --apercu)
info = json.load(open(f"{VID}/build/tab_info.json"))
TS = max(3.0, (info.get("first_write") or info["first_ink"]) - 0.5)

# plans de coupe : seulement pendant l'accroche (caméra seule) ; après, la tablette montre ce qu'il explique
INSERTS = [
    BR(w("le"), w("qui", w("potes")), "IMG_0465.MOV", 50.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « Le fait d'être entouré de gars comme… mon associé et tous mes autres potes » : avec un ami, à la Porsche au coucher du soleil
    BR(w("qui", w("potes")), w("c'est", w("mois")), "IMG_0837.MOV", 0.3, **V(2000)),   # 08/11 : il descend l'escalier d'un palace avec un ami (avant : cabriolet IMG_0135, visage coupé au bord du clip)       # « qui font tous globalement entre 50 et 500 000 euros par mois » : au volant du cabriolet
    BR(w("devient") - 1, w("et", w("an")), "IMG_1303.mov", 14.8, **V(2150)),           # « ça devient très facile de faire des millions d'euros par an » : le hall d'un palace
]
INSERTS = [b for b in INSERTS if b["f"][1] <= TS * 30 - 18]      # au moins 0,6 s de face caméra avant l'arrivée de la tablette
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers, tête entière (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer kit_tab/bake_cam.py")
# règle commune (04/11) : jamais de coupe dans les 0,6 s autour de l'arrivée de la tablette -> l'arrivée se cale sur la coupe
TS = next((s["f"][0] / 30 for s in SHOTS[1:] if abs(s["f"][0] / 30 - TS) <= 0.6), TS)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : valeur (méthode) -> musique de vidéo de valeur TikTok (A Feeling Blue 14 dB sous la voix) + 3 Epidemic proches ;
#      temps fort = l'arrivée de la tablette (« En passant par les réseaux sociaux »)
from musiques import versions, TIKTOK
DROP = TS + 0.3
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
