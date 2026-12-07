"""Vidéo 17 — script 17 : « Tu peux avoir quelque chose de bien et de pas cher, mais… — une psychologie que tu peux utiliser en
   vente… À vous de me dire ». Debout dans le salon, iPad en main (écran invisible), plan large -> recadré serré. Valeur (vente).
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v17_bien_rapide_pas_cher/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0060, debout, recadré à la taille) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("et", w("bien", w("enfin"))), w("quand"), "IMG_0831.MOV", 18.0, zoom=1.6, cx=600, cy=1610, face_y=0.30),   # « Et ça, c'est une psychologie que tu peux utiliser en vente » : au téléphone, place du Casino
    BR(w("tu", w("cher", w("service"))), w("c'est", w("important")), "IMG_6819.MOV", 0.5, **V(2100)),   # « Tu peux tout simplement lui demander : est-ce que pour vous, aujourd'hui, le plus important, » : au téléphone devant son ordinateur
    BR(w("mais", w("souci")), w("soit", w("sacrifice")), "IMG_0912.MOV", 0.05, **V(1730, zoom=1.15)),   # « Mais alors il faudra faire un sacrifice, » (clip de 2,8 s) : un appel en visio
]
SHOTS = plans(B, INSERTS, zooms=(1.65, 1.8), cam={k: {"face_y": 0.30} for k in range(len(B) - 1)})
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : valeur (conseil de vente) -> musique de vidéo de valeur TikTok (A Feeling Blue, retenue pour les vidéos de valeur, 14 dB sous la voix) + 3 Epidemic proches
from musiques import versions, TIKTOK
DROP = B[1] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
