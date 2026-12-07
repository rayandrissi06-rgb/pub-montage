"""Vidéo 07 — le camembert de l'argent (format TABLETTE) : caméra seule pendant l'accroche, puis écran partagé caméra + tablette dès
   qu'il dessine (« On va faire un camembert »). Modèle : « webseve valeur tablette/videos/v07_cac_speed_to_lead/plan.py ».
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v07_camembert_argent/plan.py
   puis kit_tab/bake_cam.py et kit_tab/bake_tab.py (si les plans ont changé), puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webseve valeur tablette", "kit_tab")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import plans
from compose_tab import CompTab

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
SHOTS = plans(B, [], zooms=(1.0, 1.1), cam={2: {"zoom": 1.2}, 3: {"zoom": 1.2}})   # un plan par morceau, cadre alterné aux raccords ;
# « Je… » (0,30 s) + « te préviens… » : même cadre serré (une pause de 0,26 s retirée entre les deux, sinon un flash de 0,3 s)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer kit_tab/bake_cam.py")

# écran partagé : 0,5 s avant le 1er trait d'encre (build/tab_info.json, fait par bake_tab.py --apercu)
info = json.load(open(f"{VID}/build/tab_info.json"))
TS = max(3.0, (info.get("first_write") or info["first_ink"]) - 0.5)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois (pas de mot à commenter dans ce script)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : celles retenues par l'utilisateur pour les vidéos de valeur tablette (2026-10-21, 3e retour) : musique de vidéo de
#      valeur TikTok, style « Feeling Blue » (RETENUE de kit_tab/musiques.py : A Feeling Blue, hors Epidemic, licence à voir ;
#      B Rise in Light · C Breathe and Begin · D Quietly Becoming) ; temps fort = l'arrivée de la tablette
DROP = TS + 0.3
from musiques import versions, TIKTOK          # versions de 5 min
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, TIKTOK)   # les 4 essais du style retenu, Feeling Blue (retenue) en A
c.music = VERSIONS["A_FeelingBlue"]
c.build()
c.mix_versions(VERSIONS)
