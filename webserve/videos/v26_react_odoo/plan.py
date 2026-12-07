"""Vidéo 26 — script 26 : réaction à l'interview du fondateur milliardaire d'Odoo (reel de yomidenzel) -> « le point commun de tous les
   entrepreneurs : on commence pour la belle vie, et au final tout ce qu'on veut, c'est développer sa société ». Style webserve
   (modèle : v21). Le reel en entier (image + son propre) en deux parties autour de la pause où il dit « Ce qu'il dit, ça révèle beaucoup
   de choses… », entrecoupé de 3 vraies réactions de Reis synchronisées (rush 0071 = reel + 0,188 avant la pause, + 4,804 après), puis
   sa réaction face caméra avec 3 plans de coupe.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v26_react_odoo/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: …").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1

# reel en deux parties : montage [0, B1] = reel [0, PAUSE] ; montage [B2, B3] = reel [PAUSE, …]
PAUSE = e["segments"][2]["in"]
D_A, D_B = 0.188, 4.804                                           # rush 0071 = reel + D (webserve/kit_ws/synchro_son.py)
def P(reel0, reel1):                                              # vraie réaction de Reis pendant le reel (image seule, le son reste celui du reel)
    if reel1 <= PAUSE: m0, d = reel0, D_A
    else: m0, d = reel0 - PAUSE + B[2] / 30, D_B
    return {"f": [round(m0 * 30), round((m0 + reel1 - reel0) * 30)], "type": "broll", "src": "0071", "in": round(reel0 + d, 3), "zoom": 1.0, "face_y": 0.45}

R0 = next(i for i, x in enumerate(W_) if x["s"] >= B[3] / 30 - 0.3)   # 1er mot de la réaction (« Alors, lui… »)
assert W_[R0]["w"].lower().startswith("alors"), W_[R0]
r = lambda txt, k0=None: w(txt, R0 if k0 is None else k0)         # ancres de la réaction : cherchées APRÈS le reel
REACT = [P(11.9, 14.3),       # il sourit, la main levée : « Ma richesse, c'est la société. J'ai juste des parts d'Odoo… »
         P(49.6, 52.0),       # il sourit : « Avoir des millions d'utilisateurs qui sont contents, c'est génial, c'est excitant »
         P(56.5, 58.9)]       # « …parce que moi j'aime bien travailler, j'adore ce que je fais »
INSERTS = [                    # (08/11 : plus de plans de réaction coupés dans le reel — Reis est visible en continu dans l'écran partagé)
    BR(r("qui", r("nous")), r("mais", r("lui", r("fourmis"))), "IMG_2262.mov", 0.3, **V(2100)),      # « qui sommes des petites fourmis par rapport à lui » : de dos, dans la foule de Tokyo
    BR(r("pour", r("commence")), r("la", r("lifestyle")), "IMG_0135.MOV", 7.4, **V(2000, yeux=0.33)),   # 08/11 : à partir de 7,4 s (avant, son visage est coupé au bord du clip)           # « pour avoir la belle vie, le lifestyle » : au volant du cabriolet (à 3 s, comme la v22 : à 6 s il sort du cadre)
    BR(r("la", r("lifestyle")), r("et", r("etc")), "IMG_7295.mov", 0.3, **V(2050)),                 # « la liberté géographique, financière, etc. » : face à une pagode au Japon, au coucher du soleil
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1),
              cam={0: {"cx": 360, "cy": 420, "face_y": 0.5}, 2: {"cx": 360, "cy": 420, "face_y": 0.5}}
                  | {k: {"face_y": 0.40, "yeux": 0.33} for k in range(1, len(B) - 1) if k != 2})
# (reel 720×1280 : visages dans y 150-690 ; ses sous-titres incrustés du bas, y ≈ 830, restent hors cadre)
# ---- ÉCRAN PARTAGÉ pendant le reel (retour du 08/11 : « faut qu'on voie Reis en même temps que le react ; ne coupe pas le reel
#      inutilement ») : reel en haut presque entier, Reis synchronisé dessous — webserve/kit_ws/bake_react.py -> assets/split_<k>.mp4
# (reel : jusqu'à 9,4 s visage + titre en haut, plan d'illustration en bas ; à 9,4 s le reel change de mise en page)
REACT_CFG = {"rush": "0071", "D": [D_A, D_B], "reel_y": [[0, 0], [9.4, 100]], "reel_h": 1180, "reis": {"yeux": 0.33, "zoom": 1.0}}
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS or e.get("react") != REACT_CFG:
    e["shots"] = SHOTS; e["react"] = REACT_CFG; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py et webserve/kit_ws/bake_react.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois (le reel compris)
c.sfx("impact", 0.0, -7)                       # l'écran partagé s'ouvre
F0 = 0
for s_ in e["segments"]:                       # un écran partagé par morceau de reel (nos sous-titres, dans la bande, sont cachés dessous)
    if s_.get("reel"):
        k = sum(1 for x in c.couches)
        c.couche(f"assets/split_{k}.mp4", F0 / 30, (F0 + s_["frames"]) / 30, ouverture=1.8 if F0 == 0 else None)
    F0 += s_["frames"]

# ---- musiques : le reel a son propre son -> la nôtre est coupée pendant le reel (et la pause où il parle) et entre sur la réaction.
#      React (comme v11 / v16 / v21) : 2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Mango Fizz, Facts)
from musiques import versions
DROP = B[3] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "MangoFizz", "D": "Facts"}, avant_muet=True)   # reel long : silence devant la musique
for v in VERSIONS.values():
    v["boost"] = list(END) + [(0.0, DROP - 0.05, -60)]          # pas de musique sous le son du reel
    v.pop("breaks", None)
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
