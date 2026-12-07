"""Vidéo 15 — script 15 (reel de Sui traduit) : « Je m'appelle Reis, j'ai 21 ans… je fais une semaine de travail en une journée…
   commente PRODUCTIVITÉ ». Debout dans le salon, plan large -> recadré serré (4K) ; « je ne suis pas plus discipliné que toi » : il
   s'approche de l'objectif (plan large gardé, effet voulu). Mot-clé « PRODUCTIVITÉ » en gros et en couleur (règle de Reis).
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v15_productivite_semaine/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0022, debout, recadré à la taille) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("je", w("ans")), w("tout", w("an")), "IMG_0470.MOV", 74.0, **V(2350)),          # « je dirige une boîte de publicité qui fait plus d'un million d'euros par an » : autour de sa Porsche au coucher du soleil
    BR(w("c'est", w("différence")), w("je", w("d'efforts")), "IMG_6819.MOV", 2.0, **V(1900)),   # 08/11 : remonté, tête entière   # « …j'ai trouvé le système qui sort le maximum de résultats… » : au téléphone devant son ordinateur, face à la mer
    BR(w("je", w("d'efforts")), w("et", w("journée")), "IMG_0912.MOV", 0.05, **V(1700, cx=1250, zoom=1.45)),   # « Je fais une semaine de travail entière en une seule journée » : un appel en visio sur l'ordinateur — cadré DANS l'image de l'appel (v1 : la barre de commandes jaune de Meet se voyait en bas ; le nom sous l'image aussi)
    BR(w("toute"), w("le", w("work")), "IMG_6820.MOV", 0.3, **V(2200)),                   # « Toute la configuration de mon Google Agenda, mon protocole de deep work, » : à l'ordinateur face au port (après 6 s le clip part sur le port, sans lui)
    BR(w("je", w("travaillant")), w("alors"), "IMG_0081.mov", 0.5, **V(1750)),   # 08/11 : remonté, tête entière             # « Je vais littéralement t'emmener de ma semaine la plus faible à celle qui a tout changé » : il marche dans une rue animée, la nuit
]
# 08/11 (« on le voit regarder son texte » ; « à 33 s on le voit carrément se rapprocher de la caméra pour regarder son texte ») :
# les morceaux où il lit sont couverts en entier — S3, penché sur la table ; S6, il s'approche de l'objectif
INSERTS += [{"f": [B[2], B[3]], "type": "broll", "src": "IMG_0841.MOV", "in": 4.0, "zoom": 1.25, "cx": 820, "cy": 1500, "face_y": 0.5, "yeux": 0.33},   # « Je ne suis pas plus discipliné que toi… » : sur une terrasse au-dessus de Monaco, téléphone en main
            {"f": [B[5], B[6]], "type": "broll", "src": "IMG_0829.MOV", "in": 11.0, "zoom": 1.0, "cx": 1080, "cy": 1910, "face_y": 0.5}]   # « Dans les prochaines minutes, je vais tout te donner » : il marche place du Casino, les yeux sur son téléphone (10/11 : IMG_9986 retiré, « il est en train de parler, ça n'a aucun sens »). Cadre FIXÉ À LA MAIN (la détection des yeux échoue la nuit ; ×1,5 = décentré, tête coupée) : il avance de x 840 à 1260, haut de tête 1560 -> 1330, yeux 1660 -> 1500 -> cadre plein 2160×1620 depuis y 1100 : yeux 35 % -> 25 %, ≥ 230 px au-dessus de la tête
for b_ in INSERTS:                             # pas de saut d'image (0,77 s de face caméra entre la terrasse et IMG_6819) : IMG_6819 dès « La seule différence »
    if b_["src"] == "IMG_6819.MOV": d_ = (b_["f"][0] - B[3]) / 30; b_["f"][0] = B[3]; b_["in"] = round(b_["in"] - d_, 3)
SHOTS = plans(B, INSERTS, zooms=(1.65, 1.8), cam={k: {"face_y": 0.30, "yeux": 0.33} for k in range(len(B) - 1)} | {2: {"zoom": 1.0, "face_y": 0.40}, 3: {"zoom": 1.35, "face_y": 0.36}})   # morceau 2 : il s'approche de l'objectif ; 3 : il s'est avancé (à 1,8 les cheveux touchaient le haut)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
CLE = [w("productivité")]
c.captions(min_show=0.10, cle=CLE)             # « PRODUCTIVITÉ » en gros, en couleur (Reis)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : présentation + promesse -> 2 dramatiques (Winning, Exile) + 2 « à la cool » ; temps fort = « Tout le monde me demande… »
from musiques import versions
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
