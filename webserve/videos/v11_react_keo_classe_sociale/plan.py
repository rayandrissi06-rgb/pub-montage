"""Vidéo 11 — script 11 : réaction au reel de Kéo (sa SVJ sur les Champs) -> « les entrepreneurs en ligne, la nouvelle classe sociale ».
   Style webserve (v01 validée) : bande 4:3 sur noir, un mot à la fois.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v11_react_keo_classe_sociale/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans (images à 30 i/s), calculés à partir des mots (words.json) et des morceaux (edl.json) -------------------------------------
# Partie reel (15,5 s, musique seule) : le reel lui-même, cadré pour garder son titre incrusté (« Kéo se fait arrêter sur les Champs
# avec sa SVJ ?? » : c'est lui qui explique la scène) + 2 plans de Reis qui regarde la vidéo sur son téléphone (rush 0051, 11-20 s :
# il ne parle pas ; avant 5 s il tend le téléphone vers l'objectif, écarté).
# Réaction : face caméra (cadre alterné 1,0 / 1,1) + 4 plans de coupe, chacun sur sa phrase.
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
P = lambda t0, t1, tin: {"f": [round(t0 * 30), round(t1 * 30)], "type": "broll", "src": "0051", "in": tin, "zoom": 1.0, "face_y": 0.45}

R0 = w("alors")                                                   # 1er mot de la réaction
assert abs(W_[R0]["s"] - B[1] / 30) < 0.4
REACT = [P(3.6, 6.2, 11.4),                                       # il regarde la vidéo sur son téléphone
         P(9.4, 12.0, 17.2)]
INSERTS = REACT + [
    BR(w("côtoie") - 1, w("suis", w("côtoie")) - 1, "IMG_0841.MOV", 23.5, **V(1450, cx=900)),          # « je côtoie des très beaux endroits » : sur une terrasse à balustres au-dessus de Monaco (ciel bleu, pas cramé)
    BR(w("suis", w("côtoie")) - 1, w("tout", w("hôtels")), "IMG_1303.mov", 30.0, **V(2150)),          # « je suis tout le temps dans des très beaux hôtels » : il traverse le hall d'un palace
    BR(w("pendant"), w("c'est", w("etc")), "IMG_2524.mov", 0.3, **V(2100)),                          # « pendant une semaine, deux semaines, surtout quand on est en vacances » : au Japon, sous les portiques
    BR(w("ils", w("plupart")), w("un", w("médecin")) + 0, "IMG_0465.MOV", 100.0, **V(2200, cx=1188, zoom=1.2)),   # « ils ont 10, 15 fois plus de pouvoir d'achat… » : assis sur la Porsche au coucher du soleil
]
INSERTS[-1]["f"][1] = cut(w("un", w("médecin") + 1))             # jusqu'à « Un médecin ou un avocat » (la phrase suivante, face caméra)
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1),
              cam={0: {"cx": 360, "cy": 650, "face_y": 0.5}} | {k: {"face_y": 0.40} for k in range(1, len(B) - 1)})
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois (pas de mot pendant le reel : il n'a pas de paroles)
c.push(0, B[1] / 30, 1.0, 1.05)                 # pendant le reel : lent travelling avant
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le reel a sa propre musique -> la nôtre est coupée pendant le reel et entre sur la réaction (temps fort).
#      React (Winning validé pour la v01) : 2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Mango Fizz, Facts)
from musiques import versions
DROP = B[1] / 30
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "MangoFizz", "D": "Facts"})
for v in VERSIONS.values():
    v["boost"] = list(END) + [(0.0, DROP - 0.05, -60)]          # pas de musique sous celle du reel
    v.pop("breaks", None)
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
