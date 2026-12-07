"""Vidéo 12 — script 12 : « J'ai développé un business à 3500 euros par jour… en me levant à midi… la manière ultime d'organiser mon
   temps » puis la méthode dessinée sur la tablette (frise de la journée : 4 h de tâches importantes, 2 h 30 de missions, blocs de 1 h 30).
   FORMAT TABLETTE : accroche caméra seule (50 s) avec plans de coupe, puis écran partagé caméra + tablette sur « Ta journée commence
   ici » (la frise est déjà tracée : l'écran partagé arrive sur la 1re encre, calée sur la coupe). Modèle : videos/v22_entourage_cheat_code/plan.py.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v12_organiser_mon_temps/plan.py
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

# écran partagé : sur la 1re encre visible (la frise, déjà tracée quand il dit « Ta journée commence ici ») ; règle commune (04/11) :
# jamais de coupe dans les 0,6 s autour de l'arrivée de la tablette -> l'arrivée se cale sur la coupe
info = json.load(open(f"{VID}/build/tab_info.json"))
TS = max(3.0, info["first_ink"])

# plans de coupe : seulement pendant l'accroche (caméra seule)
INSERTS = [
    BR(w("en", w("médecine")), w("et", w("jours")), "IMG_0841.MOV", 0.1, **V(1500, cx=820, zoom=1.25)),   # « en me levant à midi tous les jours » : au soleil sur une terrasse au-dessus de Monaco
    BR(w("et", w("jours")), w("je", w("temps")), "IMG_1303.mov", 32.3, **V(2150)),           # « Et en partant de zéro pour en arriver là, j'ai découvert la manière ultime d'organiser mon temps » : il traverse le hall d'un palace
    BR(w("j'ai", w("ans")), w("puis"), "IMG_7295.mov", 0.3, **V(2050)),                      # « j'ai eu la sensation de voir mes journées passer » : face à une pagode, au coucher du soleil
    BR(w("trop", w("l'impression")), w("et", w("avancer")), "IMG_1134.mov", 9.8, **V(2250)),  # « …trop courtes pour que je puisse réellement avancer » : il travaille la nuit au bord de la piscine
    BR(w("j'ai", w("livres")), w("j'ai", w("vidéos")), "IMG_0296.mov", 1.0, **V(1920)),   # « j'ai regardé énormément de vidéos » : une de ses vidéos à l'écran de l'ordinateur — TOUT l'écran, têtes entières (08/11 : avant, zoom 1,2 trop bas, têtes coupées « ça n'a aucun sens »)
    BR(w("donc", w("aujourd'hui")), w("dans", w("jours", w("prochains"))), "IMG_6820.MOV", 0.3, **V(2200)),   # (dès « Donc » : pas de bout de face caméra de 0,3 s après la coupe) « toutes les tâches que tu aimerais faire dans les 7 prochains jours » : au travail sur l'ordinateur face au port
]
INSERTS = [b for b in INSERTS if b["f"][1] <= TS * 30 - 18]      # au moins 0,6 s de face caméra avant l'arrivée de la tablette
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"yeux": 0.33} for k in range(len(B) - 1)})   # yeux au 1er tiers, tête entière, sans zoom ajouté (08/11)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer kit_tab/bake_cam.py")
TS = next((s["f"][0] / 30 for s in SHOTS[1:] if abs(s["f"][0] / 30 - TS) <= 0.6), TS)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : valeur (méthode) -> musique de vidéo de valeur TikTok (A Feeling Blue 14 dB sous la voix) + 3 Epidemic proches ;
#      temps fort = l'arrivée de la tablette (« Ta journée commence ici »)
from musiques import versions, TIKTOK
DROP = TS + 0.3
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
