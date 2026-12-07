"""Vidéo 22 — script 22 : « Le fait d'être entouré de gars comme Matis Clouet, Mickael Wu, mon associé… c'est un CHEAT CODE… je vais
   te montrer comment » + la méthode (Instagram et YouTube : suivre les 5 plus gros acteurs, les suggestions, leurs abonnements). Valeur.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v22_entourage_cheat_code/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0067, assis, appartement de nuit) + plans de coupe ----------------------------------------------------------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!«»: ").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
FIN = len(W_) - 1
INSERTS = [
    BR(w("le"), w("qui", w("potes")), "IMG_0465.MOV", 50.0, **V(2200, cx=1188, zoom=1.2)),   # « Le fait d'être entouré de gars comme… mon associé et tous mes autres potes » : avec un ami, à la Porsche au coucher du soleil
    BR(w("qui", w("potes")), w("c'est", w("mois")), "IMG_0135.MOV", 3.0, **V(2000)),       # « qui font tous globalement entre 50 et 500 000 euros par mois » : au volant du cabriolet
    BR(w("ça", w("devient")), w("et", w("an")), "IMG_1303.mov", 14.8, **V(2150)),           # « ça devient très facile de faire des millions d'euros par an » : le hall d'un palace
    BR(w("en", w("comment")), w("si", w("vie")), "IMG_0829.MOV", 10.6, zoom=1.3),           # « En passant par les réseaux sociaux. En fait, on a trop l'impression que notre entourage… » : place du Casino, téléphone en main
    BR(w("tu", w("faire", w("expliquer"))), w("tu", w("nouveau")), "IMG_6819.MOV", 1.0, **V(2000, cx=900)),   # « Tu vas prendre un compte Instagram, ok, dans un premier temps, et un YouTube. Tu vas recréer… » : au téléphone devant son ordinateur
    BR(w("tu", w("nouveau")), w("tu", w("importe")), "IMG_0831.MOV", 24.0, zoom=1.4, cx=1180, cy=1610, face_y=0.30),   # « Tu vas aller follow les 5 plus gros acteurs de ton marché » : sur son téléphone, place du Casino
    BR(w("et", w("vises")), w("et", w("eux")), "IMG_6820.MOV", 3.0, **V(2300)),              # « Et tu vas commencer à consommer leur contenu tous les jours… » : à l'ordinateur face au port
    BR(w("d'être", w("littéralement")), w("ça", w("téléphone")), "IMG_0841.MOV", 3.0, **V(1500, cx=820, zoom=1.25)),   # « …d'être submergé de pensées, de paroles de gens comme ça tous les jours sur ton téléphone » : les yeux sur son téléphone, terrasse au-dessus de Monaco
    BR(w("sur", w("comme", w("pouvoir"))), w("donc", w("long")), "IMG_0296.mov", 1.0, **V(2500, zoom=1.2)),   # « Sur YouTube, tu vas me faire exactement la même chose. Et là, c'est encore plus puissant, parce que c'est un format long » : une de ses vidéos en montage à l'ordinateur 
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={k: {"face_y": 0.40} for k in range(len(B) - 1)})
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : valeur (méthode) -> musique de vidéo de valeur TikTok (A Feeling Blue 14 dB sous la voix) + 3 Epidemic proches ; temps fort = « En passant par les réseaux sociaux »
from musiques import versions, TIKTOK
DROP = B[3] / 30
END = [(t(FIN) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
