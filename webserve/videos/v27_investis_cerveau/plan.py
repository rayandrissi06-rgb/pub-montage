"""Vidéo 27 — rush 0072 (probablement le script 27, à confirmer) : « Au lieu d'acheter un appartement… investissez dans votre cerveau…
   ta ressource, ta valeur, c'est ton cerveau ». Valeur / mindset.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v27_investis_cerveau/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0072, assis, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("et", w("top")), w("il", w("mois", w("500 000"))), "IMG_0841.MOV", 9.0, **V(1500, cx=820, zoom=1.25)),   # « …et qui fait 500 000 euros par mois » (09/11 : « Un mec qui est tout en haut de la pyramide », redite de « un mec qui est au top », retiré) : sur une terrasse au-dessus de Monaco
    BR(w("en", w("connaissances")), w("5"), "IMG_1954.MOV", 13.3, **V(480, cx=540)),   # « En fait, le petit se retrouve à faire 50 000 euros par mois » : au volant du G-Wagon (clip 1080×1920 ; après 15,8 s la portière seule)
    BR(w("à", w("jamais")), w("ta", w("numérique")), "IMG_6820.MOV", 2.0, **V(2200)),        # « à l'ère du numérique » : à l'ordinateur face au port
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

# ---- musiques : valeur / mindset -> musique de vidéo de valeur TikTok (A Feeling Blue 14 dB sous la voix) + 3 Epidemic proches ; temps fort = « Parce qu'en fait aujourd'hui »
from musiques import versions, TIKTOK
DROP = B[2] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
