"""Vidéo 21 — script 21 : réaction au reel de hamzayacoubii_ (« Pourquoi tu te bats ? ») -> « l'image parfaite de la force de
   l'entourage ». Style webserve (modèle : v11 / v16). Le reel en entier (image + son propre) en deux parties autour de la pause où il
   dit « Pour tous ceux qui sont dans la même situation… regardez-la jusqu'à la fin », entrecoupé de 3 vraies réactions de Reis
   synchronisées (rush 0066 = reel + 0,636 avant la pause, + 6,025 après), puis sa réaction face caméra avec 4 plans de coupe.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v21_react_entourage/plan.py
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
D_A, D_B = 0.636, 6.025                                           # rush 0066 = reel + D (webserve/kit_ws/synchro_son.py)
def P(reel0, reel1):                                              # vraie réaction de Reis pendant le reel (image seule, le son reste celui du reel)
    if reel1 <= PAUSE: m0, d = reel0, D_A
    else: m0, d = reel0 - PAUSE + B[2] / 30, D_B
    return {"f": [round(m0 * 30), round((m0 + reel1 - reel0) * 30)], "type": "broll", "src": "0066", "in": round(reel0 + d, 3), "zoom": 1.0, "face_y": 0.45}

R0 = next(i for i, x in enumerate(W_) if x["s"] >= B[3] / 30 - 0.3)   # 1er mot de la réaction (« Là, les gars… »)
assert W_[R0]["w"].lower().startswith("là"), W_[R0]
r = lambda txt, k0=None: w(txt, R0 if k0 is None else k0)   # ancres de la réaction : cherchées APRÈS le reel (le reel dit aussi « d'argent », « c'est »…)
REACT = [P(9.0, 11.4),        # il regarde le reel, téléphone en main : « T'as fait un peu d'argent, c'est bon, t'es chill ? »
         P(36.0, 38.4),       # « Qu'est-ce qui te drive ? Je sais pas justement »
         P(58.9, 61.3)]       # « …je trouve ça juste stylé de faire de l'argent »
INSERTS = [                    # (08/11 : plus de plans de réaction coupés dans le reel — Reis est visible en continu dans l'écran partagé)
    BR(r("alors", r("assez")), r("donc", r("français")), "IMG_6820.MOV", 0.3, **V(2200)),           # « Alors qu'il travaille peut-être plus que 95 % des Français » : au travail sur l'ordinateur face au port
    BR(r("il", r("mois", r("font"))), r("et", r("acclamé")), "IMG_1303.mov", 31.0, **V(2150)),      # « Il se sent comme le roi du monde. Il est acclamé » : il traverse le hall d'un palace
    BR(r("qui", r("mois", r("version"))), r("et", r("lui", r("plus", r("version")))), "IMG_0837.MOV", 0.3, **V(2000)),   # « qui est entourée que par des gens qui font beaucoup plus que lui » : il descend l'escalier d'un palace avec un ami
    dict(BR(r("il", r("il", r("âge")) + 1), r("en", r("mois", r("âge"))), "webserve/travail/react_sources/hamza_pourquoi_tu_te_bats.mp4", 12.0,
       zoom=1.0, cx=360, cy=420, face_y=0.5, yeux=0.33), f=[B[[s_["id"] for s_ in e["segments"]].index("S5b")], cut(r("en", r("mois", r("âge"))))]),
       # « [il a,] là, il doit avoir peut-être 19 ans et il fait 15 000 euros par mois » : le jeune du reel, dès la fin de « il a, » (10/11 : faux
       # départ « il a… » et redite « j'sais pas quel âge il a » retirés, « là, il doit avoir » rendu ; les 2 coupes passent sous ce plan)
    BR(r("et", r("maintenant")), r("c'est", r("d'argent")), "IMG_0465.MOV", 45.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « et ta situation de toi qui fait 3-4 fois plus d'argent » : avec un ami, à la Porsche au coucher du soleil
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1),
              cam={0: {"cx": 360, "cy": 500, "face_y": 0.5}, 2: {"cx": 360, "cy": 500, "face_y": 0.5}}
                  | {k: {"face_y": 0.40, "yeux": 0.33} for k in range(1, len(B) - 1) if k != 2})
# (reel 720×1280 : les deux visages dans y 230-770 ; ses sous-titres incrustés, y ≈ 800, et le « DM 10 », y ≈ 950, restent hors cadre)
# ---- ÉCRAN PARTAGÉ pendant le reel (retour du 08/11 : « faut qu'on voie Reis en même temps que le react ; ne coupe pas le reel
#      inutilement ») : reel en haut presque entier, Reis synchronisé dessous — webserve/kit_ws/bake_react.py -> assets/split_<k>.mp4
# (reel : visages y 200-1000, ses sous-titres vers y 890 ; en bas : micros et t-shirts)
REACT_CFG = {"rush": "0066", "D": [D_A, D_B], "reel_y": [[0, 140]], "reel_h": 1180, "reis": {"yeux": 0.33, "zoom": 1.0}}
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
#      React (comme v11 / v16) : 2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Mango Fizz, Facts)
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
