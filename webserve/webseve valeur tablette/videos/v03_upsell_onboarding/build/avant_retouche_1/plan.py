"""Vidéo 03 — « upsell dès l'onboarding » : caméra seule pendant l'accroche, puis écran partagé caméra + tablette dès le 1er trait.
   Lancer depuis la racine :
     KIT_RUSH="webseve valeur tablette/rush" KIT_WORK="webseve valeur tablette/travail" work/.venv/bin/python "webseve valeur tablette/videos/v03_upsell_onboarding/plan.py"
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
TS = max(3.0, info["first_ink"] - 0.5)

c = CompTab(VID, t_split=TS); t = c.t
c.sfx_duck_db = 4
c.captions(min_show=0.10)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("whoosh", TS + 0.35, -8)                 # la tablette arrive

# ---- musiques : contenu « valeur » -> 2 chill + 2 un peu plus tendues (règle de Reis) ; morceaux validés d'abord ; temps fort =
# l'arrivée de la tablette ; niveau ~3 dB au-dessus de l'ancien calcul (« un chouille trop basse, surtout au début »)
DROP = TS + 0.3
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = {
    "A_LastMinuteStudy": dict(track=M("ES_Last Minute Study - Matt Large.mp3"), start=98.40 - DROP, under_voice_db=5.5, boost=[(0.0, DROP, 4)] + END),   # lo-fi posé (validé par Reis, vidéo valeur)
    "B_PinkClouds": dict(track=M("ES_Pink Clouds (Instrumental Version) - Tilden Parc.mp3"), start=77.85 - DROP, under_voice_db=6.0, boost=END + [(0.0, DROP - 0.7, 6)]),   # chill trap
    "C_Winning": dict(track=M("ES_Winning (Instrumental Version) - Nbhd Nick.mp3"), start=45.05 - DROP, under_voice_db=4.5, breaks=[(DROP - 1.0, DROP)], boost=END + [(0, DROP - 1.0, 6)]),   # trap sombre (validé par Reis)
    "D_Exile": dict(track=M("ES_Exile - Henry Miles.mp3"), start=41.40 - DROP, under_voice_db=5.0, boost=END + [(0, DROP - 0.7, 5)]),   # pulsations tendues (validé par Reis)
}
c.music = VERSIONS["A_LastMinuteStudy"]
c.build()
c.mix_versions(VERSIONS)
