"""Vidéo 17 — script 17 : « Tu peux avoir quelque chose de bien et de pas cher, mais… — une psychologie que tu peux utiliser en
   vente… À vous de me dire ». FORMAT TABLETTE (04/11, enregistrement d'écran 23-15-35 reçu) : debout dans le salon, il entoure les
   côtés du triangle BIEN / RAPIDE / PAS CHER (déjà dessiné) -> écran partagé dès l'ouverture. Modèle : videos/v07_camembert_argent/plan.py.
   (Version face caméra + plans de coupe d'avant : plan_sans_tablette.py.)
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v17_bien_rapide_pas_cher/plan.py
   puis kit_tab/bake_cam.py et kit_tab/bake_tab.py (si les plans ont changé), puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import plans
from compose_tab import CompTab

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
SHOTS = plans(B, [], zooms=(1.0, 1.1), cam={k: {"yeux": 0.33} for k in range(len(B) - 1)})   # yeux au tiers (08/11)                     # un plan par morceau, cadre alterné aux raccords
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer kit_tab/bake_cam.py")

# écran partagé : 0,5 s avant le 1er trait d'encre (build/tab_info.json, fait par bake_tab.py --apercu), au plus tôt à 3 s ;
# règle commune (04/11) : jamais de coupe dans les 0,6 s autour de l'arrivée de la tablette -> l'arrivée se cale sur la coupe
info = json.load(open(f"{VID}/build/tab_info.json"))
TS = max(3.0, (info.get("first_write") or info["first_ink"]) - 0.5)
TS = next((s["f"][0] / 30 for s in SHOTS[1:] if abs(s["f"][0] / 30 - TS) <= 0.6), TS)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : valeur (conseil de vente) -> musique de vidéo de valeur TikTok (A Feeling Blue, retenue pour les vidéos de valeur,
#      14 dB sous la voix) + 3 Epidemic proches ; temps fort = l'arrivée de la tablette
from musiques import versions, TIKTOK
DROP = TS + 0.3
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
