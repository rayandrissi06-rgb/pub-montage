"""Vidéo 09 — script 9 : « Est-ce que l'argent rend heureux ? » (l'argent, c'est comme l'eau). Style webserve : bande 4:3 sur noir,
   un mot à la fois. Contenu « valeur » posé -> musiques « à la cool ».
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v09_argent_heureux/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0049, paysage, hall du Fairmont, cadre alterné 1,0 / 1,1) + plans de coupe sur les phrases ----------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
K = w("exactement")                                               # « L'argent, c'est exactement pareil »
INSERTS = [
    BR(w("le", K), w("heureux", K), "0011", 518.0, cx=2300),      # « Le jour où t'en as pas, c'est la fin du monde, tu penses qu'à ça… » : tard le soir au Nobu, la main sur la tête, il écoute (muet de 517,8 à 522,2 s ; à 640 s il parlait : refusé)
    BR(w("le", w("pas", K) + 3), w("heureux", w("avoir", K)) + 1, "IMG_0470.MOV", 86.0, **V(2350)),   # « Le jour où t'en as, c'est pas le fait d'en avoir qui te rend heureux » : il monte dans la Porsche
    BR(w("ton", w("simples")), w("le", w("matin")), "0003", 6.0, cx=864, cy=1500, face_y=0.5),   # « Ton petit déjeuner, la petite balade que tu vas te faire le matin » : il s'éloigne de dos sur l'esplanade, en plein jour (à 19 s il marche vers l'objectif en le regardant : refusé)
    BR(w("le", w("matin")), w("etc"), "IMG_7455.MOV", 0.3, **V(2050, cx=970)),      # « le café que tu vas te boire à 13 heures » : à table, restaurant de plage (il sort du cadre à 1,7 s, puis d'autres clients : on coupe sur « etc. »)
    BR(w("parce", w("apprécier")), w("et", w("libéré")), "0003", 186.0, face_y=0.40),         # « t'as cet espace dans ta tête qui est libéré » : assis face à la mer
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

# ---- musiques : contenu valeur -> musique de vidéo de valeur TikTok, style « Feeling Blue » (dernier retour de l'utilisateur sur les
#      vidéos de valeur, 2026-10-21 : les lo-fi « cool » puis les « éducatives » écartées) ; temps fort = « Le moment où t'as hyper soif »
from musiques import versions, TIKTOK
DROP = cut(w("moment") - 1) / 30                 # « Le moment où t'as hyper soif » (B[1] tombait sur un faux début retiré le 21/10)
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)  # TIKTOK : A Feeling Blue (hors Epidemic, licence à voir) · B Rise in Light · C Breathe and Begin · D Quietly Becoming
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
