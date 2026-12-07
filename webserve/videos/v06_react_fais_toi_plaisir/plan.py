"""Vidéo 06 — script 6 : réaction au reel « Fais-toi plaisir ». Style webserve (v01 validée) : bande 4:3 sur noir, un mot à la fois.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v06_react_fais_toi_plaisir/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans (images à 30 i/s), calculés à partir des mots (words.json) et des morceaux (edl.json) -------------------------------------
# Partie reel : le reel lui-même (image + son propre), coupé sur 3 vraies réactions de Reis (rush 0044 = reel + 4,408 s, synchro par le
# son : webserve/kit_ws/synchro_son.py) — il regarde la vidéo sur son téléphone.
# Réaction : face caméra (cadre alterné 1,0 / 1,1 aux raccords) + 5 plans de coupe, chacun sur sa phrase (≈ 1 toutes les 8 s).
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!").lower() == txt.lower())
def reel(f): return e["segments"][0]["in"] + f / 30                # image du montage (1er morceau) -> seconde du reel
P = lambda f0, f1: {"f": [f0, f1], "type": "broll", "src": "0044", "in": round(reel(f0) + 4.408, 3), "zoom": 1.0, "face_y": 0.60}
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé

R0 = w("les", 100)                                                # 1er mot de la réaction (« Les amis… »)
assert B[1] / 30 - 0.2 < W_[R0]["s"] < B[1] / 30 + 0.3
REACT = [P(cut(w("pas")), cut(w("ouais", w("pas") + 4))),        # « Pas me dire, ouais moi je mets de côté » : il regarde, sourit
         P(cut(w("combien")), cut(w("tu", w("combien")))),       # « Combien ? 2000, fais rentrer 4. »
         P(cut(w("hammam")), cut(w("je", w("hammam"))))]         # « Hammam, salle de sport, vêtements, tout. »
I = lambda txt, k0=R0: w(txt, k0)
INSERTS = REACT + [
    BR(I("en"), I("et", I("remplie")), "IMG_0470.MOV", 71.0, **V(2350)),   # « la manière dont vous voyez l'argent… votre poche sera remplie » : la Porsche au coucher du soleil
    BR(I("et", I("remplie")), I("et", I("d'abondance")), "IMG_1303.mov", 18.5, **V(2150)),   # « c'est une mentalité d'abondance » : il traverse le hall d'un palace
    # « La seule chose qui peut changer la donne, c'est ton niveau de revenu » : phrase choc -> face caméra (les plans « au travail »
    # de 0003 ont déjà servi dans les vidéos 02-04)
    BR(I("l'argent", I("rentres")), I("c'est", I("toi")), "IMG_7295.mov", 0.7, **V(2050)),   # « l'argent, ce n'est plus une ressource rare pour toi » : au Japon, face à une pagode au coucher du soleil (le cabriolet le coupait au bord du cadre)
    BR(I("parce", I("grave")), I("en", I("volume")), "IMG_0831.MOV", 19.8, zoom=1.3, cx=1000, cy=1610, face_y=0.30),   # « tu te concentres sur ce qui le fait rentrer en volume » : il marche vers la caméra, téléphone à l'oreille, place du Casino
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={0: {"face_y": 0.35}} | {k: {"face_y": 0.58} for k in range(1, len(B) - 1)})
# le reel (morceau 0) : gros plan, le titre incrusté « Fais-toi plaisir » sort du cadre, le mot tombe sous le menton
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.push(0, B[1] / 30, 1.0, 1.05)                 # pendant le reel : lent travelling avant
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le temps fort = le début de la réaction (« Les amis… »). React (comme la v01, Winning validé) sur un contenu valeur :
#      2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Mango Fizz, Still Trying) — règle de Reis / l'utilisateur
from musiques import versions
DROP = B[1] / 30
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "MangoFizz", "D": "StillTrying"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
