"""Vidéo 16 — script 16 : réaction au reel d'Evan sur la gratitude (« une petite mesure de riz crée la gratitude, une grande crée la
   rancune ») -> « ton niveau de bonheur dépend de ta gratitude, pas des bienfaits que la vie te donne ». Style webserve (modèle : v11).
   Le reel en entier (image + son propre, 46 s), entrecoupé de 3 vraies réactions de Reis synchronisées (rush 0023 = reel + 37,951),
   puis sa réaction face caméra avec 3 plans de coupe.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v16_react_gratitude/plan.py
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
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
D_A, D_B = 37.951, 41.742                                         # rush 0023 = reel + D (webserve/kit_ws/synchro_son.py) ; 10/11 : Reis met le reel en
D = D_A                                                           # pause après « Et maintenant, » (reel 27,13) pour son aparté, puis le relance : D_B ensuite
P = lambda t0, t1: {"f": [round(t0 * 30), round(t1 * 30)], "type": "broll", "src": "0023", "in": round(t0 + D, 3), "zoom": 1.0, "face_y": 0.45}
FIN = len(W_) - 1

R0 = next(i for i, x in enumerate(W_) if x["s"] >= B[3] / 30 - 0.3)   # 1er mot de la réaction (après le reel : partie 1, aparté, partie 2)
assert W_[R0]["w"].lower().startswith("là"), W_[R0]
REACT = [P(22.05, 24.55),     # il regarde le reel sur son téléphone : « Mais donne-lui-en beaucoup tous les jours… »
         P(31.25, 34.05),     # la main sur le front, il réfléchit : « …tu l'as volé. Les gens ne ressentent pas le niveau… »
         P(40.30, 42.80)]     # les yeux sur le téléphone : « …les gens qui sont toujours là pour toi »
INSERTS = [                    # (08/11 : plus de plans de réaction coupés dans le reel — Reis est visible en continu dans l'écran partagé)
    BR(w("et", w("comprendre")), w("j'ai", w("vie")), "IMG_2524.mov", 0.3, **V(2100)),          # « Et moi, ça a tout changé dans mon niveau de bonheur dans ma vie » : au Japon, sous les portiques
    BR(w("d'avoir", w("rien", w("gratitude", w("jours")))), w("mais", w("énormissime")), "IMG_7295.mov", 0.3, **V(2050)),   # « …le fait d'avoir la vue, qui a un bienfait énormissime » : il regarde la vue, face à une pagode au coucher du soleil
    BR(w("que", w("heureux")), w("et", w("loin")), "IMG_0465.MOV", 85.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « que celui qui a tout, mais qui n'exprime aucune gratitude, et qui cherche toujours plus loin » : assis sur sa Porsche au coucher du soleil
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1),
              cam={0: {"cx": 360, "cy": 700, "face_y": 0.5}, 2: {"cx": 360, "cy": 700, "face_y": 0.5}}
                  | {k: {"face_y": 0.40, "yeux": 0.33} for k in range(1, len(B) - 1) if k != 2})
# (reel 720×1280 : visage d'Evan entier dans y 430-970 — v1 : y 250-790, on ne voyait que ses yeux ; ses illustrations du haut sortent en partie)
# Reis se lève pendant les portiques (rush 0023 ≈ 94-96 s) : debout, loin, à partir de là -> cadre resserré (v1 : tout petit dans la pièce)
DEBOUT = next(s["f"][1] for s in SHOTS if s.get("src") == "IMG_2524.mov")
for s in SHOTS:
    if s["type"] == "cam" and s["f"][0] >= DEBOUT: s["zoom"] = 1.8; s["face_y"] = 0.33
# ---- ÉCRAN PARTAGÉ pendant le reel (retour du 08/11 : « faut qu'on voie Reis en même temps que le react ; ne coupe pas le reel
#      inutilement ») : reel en haut presque entier, Reis synchronisé dessous — webserve/kit_ws/bake_react.py -> assets/split_<k>.mp4
# (reel 720×1280 : illustrations d'Evan en haut, ses sous-titres vers y 1390-1450 de l'image 1080×1920 : fenêtre 230-1470)
# 10/11 (« le coupage de la vidéo du haut est dégueulasse, les sous-titres, images sont coupés ») : TOUT ce qui est utile du reel —
# illustrations dès y 150, sous-titres sur 2 lignes jusqu'à y 1485 (image 1080×1920) — tient dans la fenêtre : reel à 940 px de large
# (marges noires de 70 px), fenêtre y 95-1335 (= 109-1534 de l'image pleine largeur : ~40 px d'air autour) ; Reis : bande de 620 px
REACT_CFG = {"rush": "0023", "D": [D_A, D_B], "reel_y": [[0, 95]], "reel_h": 1240, "reel_w": 940, "reis": {"yeux": 0.33, "zoom": 1.0}}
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

# ---- musiques : le reel a son propre son -> la nôtre est coupée pendant le reel et entre sur la réaction (temps fort).
#      React (comme v11) : 2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Mango Fizz, Facts)
from musiques import versions
DROP = B[3] / 30                                                  # après le reel ENTIER (partie 1, aparté de Reis, partie 2)
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "MangoFizz", "D": "Facts"}, avant_muet=True)   # reel long : silence devant la musique
for v in VERSIONS.values():
    v["boost"] = list(END) + [(0.0, DROP - 0.05, -60)]          # pas de musique sous le son du reel
    v.pop("breaks", None)
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
