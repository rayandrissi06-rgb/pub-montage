"""Vidéo 04 — les 4 leviers d'une offre irrésistible : caméra seule pendant l'accroche, puis écran partagé caméra + tablette dès qu'il écrit.
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v04_offre_irresistible/plan.py"
   puis kit_tab/bake_cam.py (si les plans ont changé), puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webseve valeur tablette", "kit_tab")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import plans
from compose_tab import CompTab

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
SHOTS = plans(B, [], zooms=(1.0, 1.1))                       # un plan par morceau, cadre alterné aux raccords
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer kit_tab/bake_cam.py")

# écran partagé : 0,5 s avant le 1er trait d'encre (build/tab_info.json, fait par bake_tab.py)
info = json.load(open(f"{VID}/build/tab_info.json"))
TS = max(3.0, (info.get("first_write") or info["first_ink"]) - 0.5)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
CLE = [i for i, w in enumerate(W_) if w["w"].strip(".,!?;:").upper() == "FAST"]   # mot à commenter : en gros, en jaune (règle de Reis)
c.captions(min_show=0.10, cle=CLE)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : contenu « valeur » -> 2 chill + 2 un peu plus tendues (règle de Reis) ; temps fort = l'arrivée de la tablette
DROP = TS + 0.3
from musiques import versions                  # A Last Minute Study · B Pink Clouds · C Winning · D Exile (versions de 5 min, couverture contrôlée)
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, b="PinkClouds", d="Exile")
c.music = VERSIONS["A_LastMinuteStudy"]
c.build()
c.mix_versions(VERSIONS)
