"""Vidéo 18 — script 18 : « J'ai passé les 4 dernières années de ma vie à faire ce que personne n'a fait… les 3 points sur lesquels
   mon parcours a détruit mes croyances » (vitesse d'exécution / les inputs / le plus fainéant gagne). Valeur, en liste.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v18_3_points_elite/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0063, assis, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("et", w("quatrième")), w("et", w("entreprises")), "IMG_0831.MOV", 17.5, zoom=1.6, cx=600, cy=1610, face_y=0.30),   # « Et en parallèle, j'ai construit une agence de service en B2B… » : au téléphone, place du Casino, la nuit
    BR(w("et", w("entreprises")), w("tous", w("par", w("entreprises"))), "IMG_1954.MOV", 13.3, **V(480, cx=540)),   # « et je fais entre 90 et 120 000 euros par mois » (de 9 à 13 s le clip n'est qu'un volant en gros plan) : au volant du G-Wagon, portière ouverte (clip 1080×1920)
    BR(w("sauf"), w("et", w("jour")), "IMG_0829.MOV", 10.6, zoom=1.3),                       # « sauf que ce que tu fais en une semaine, l'élite le fait en un jour » : il traverse la place du Casino, téléphone en main
    BR(w("en", w("différence", w("moi"))), w("deuxième"), "IMG_0465.MOV", 40.0, **V(2200, cx=1188, zoom=1.2, yeux=0.33)),   # « en traînant avec des gars de mon âge qui faisaient trois fois plus d'argent que moi » : avec un ami, à la Porsche
    BR(w("quand"), w("et", w("inévitable")), "0003", 179.0, cx=864, cy=1100, face_y=0.40, yeux=0.33),                   # « Quand tu es dans la quête d'un énorme objectif, il y a forcément des hauts et des bas » : assis face à la mer
    BR(w("donc", w("inputs")), w("te", w("objectif", w("inputs"))), "IMG_6820.MOV", 1.3, **V(2200)),   # « donc sur les actions que tu mets en place pour arriver à ton objectif » : au travail sur l'ordinateur
    BR(w("celui"), w("le", w("toujours")), "IMG_7455.MOV", 0.2, **V(2050, cx=970)),         # « Celui qui gagne est toujours » (après 1,7 s le clip montre d'autres clients) : à table, au restaurant de plage
    BR(w("tu", w("cumul")), w("abonne-toi"), "IMG_0135.MOV", 7.0, **V(2000, yeux=0.33)),                # « tu prendras une avance que personne ne pourra rattraper » : au volant du cabriolet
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

# ---- musiques : valeur en 3 points -> musique de vidéo de valeur TikTok (A Feeling Blue 14 dB sous la voix) + 3 Epidemic proches ; temps fort = « Le premier point »
from musiques import versions, TIKTOK
DROP = t(w("premier")) - 0.1
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
