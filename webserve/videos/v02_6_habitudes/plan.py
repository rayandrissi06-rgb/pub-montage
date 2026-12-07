"""Vidéo 02 — script 3 : « 6 habitudes… 9 à 12 appels de vente par jour ». Style webserve (v01 validée) + plus de plans de coupe
   (retour du 2026-10-16 : « un peu plus de b-roll »). Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v02_6_habitudes/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0002, jour, esplanade) + 10 plans de coupe calés sur les mots (≈ 1 toutes les 11 s) -------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
BR = lambda i, j, src, t, **k: dict({"f": [cut(i) if isinstance(i, int) else i, cut(j) if isinstance(j, int) else j],
                                     "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
# v2 (2026-10-16) : nouveaux b-rolls iPhone (rush/B-rolls /) ; un passage de rush ne sert qu'une fois sur toutes les vidéos
# (tableau dans webserve/suivi.md). Cadrage vérifié avec webserve/kit_ws/apercu_brolls.py (build/apercu_brolls.jpg).
CENTRE = dict(cx=1920, cy=1080, face_y=0.5)                      # plan d'ambiance sans visage (0013, 0014 : paysage 4K)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
INSERTS = [
    BR(14, 22, "IMG_0831.MOV", 17.5, zoom=1.6, cx=600, cy=1610, face_y=0.30),  # « appels de vente par jour pour mon agence » : au téléphone, place du Casino
    BR(30, 41, "IMG_2262.mov", 0.3, **V(2100)),                  # « La plupart des gens ne peuvent même pas dépasser la troisième » : la foule à Tokyo
    BR(55, 61, "0003", 165.0, cx=864, cy=860, face_y=0.30),   # « des bons hooks pour ton contenu » : assis face à la mer, sur son téléphone (Reis : on doit le voir)
    BR(104, 118, "IMG_6819.MOV", 0.3, **V(2100)),                # « réserver un appel avec toi pour discuter de ta solution » : au téléphone, ordinateur, face à la mer
    BR(123, 128, "IMG_1797.mov", 0.3),                           # « tu vas trouver ton format de contenu gagnant » : il se filme en jet-ski
    BR(144, 150, "IMG_0135.MOV", 6.6, **V(2000)),                # « des ventes et donc de l'argent » : au volant du cabriolet (pas sur « rendez-vous »)
    BR(159, 179, "IMG_0841.MOV", 0.1, **V(1500, cx=820, zoom=1.25)),   # début du clip : ciel bleu bien exposé et net (Reis), yeux sur le téléphone
    BR(185, 193, "IMG_2524.mov", 0.3, **V(2100)),                # « le répliquer à l'infini et scaler sans limite » : les portiques à perte de vue
    BR(201, 215, "0003", 113.0, zoom=1.35, cx=1200, cy=820, face_y=0.30),                    # « je veux que tu me postes un réel de ce format tous les jours » : il tape sur son téléphone
    BR(236, 245, "IMG_0828.MOV", 12.0, zoom=1.3, cx=1728, cy=1420, face_y=0.33),  # « que tu appelles tous tes clients » : au téléphone devant l'Hôtel de Paris
    BR(275, 280, "IMG_7455.MOV", 0.6, **V(2050, cx=970)),   # (Reis : « on doit me voir ») lui à table, face caméra                # « les gens qui ont dépensé chez toi, qui passent la carte bancaire » : restaurant de plage
    BR(280, 298, "IMG_0829.MOV", 8.5, zoom=1.3),   # (Reis : pas de lieu vide) il marche place du Casino                        # « amplifier tout ça pour avoir encore plus de personnes similaires » : le salon du Nobu
    BR(320, 336, "0011", 200.0),                                 # « engager la conversation… avec les gens qui interagissent avec ton contenu » : il écrit sur son téléphone
    BR(395, 404, "0007", 200.0),   # « te ruines en ads » : sur ses téléphones (0009 coupait le haut de la tête)
    BR(455, 462, "IMG_1134.mov", 9.6, **V(2250)),                # « 9 heures minimum de tes journées » : il travaille au bord de la piscine, de nuit
]
for ins in INSERTS:                                               # ("B", k) = jusqu'à la fin du morceau k
    ins["f"] = [B[x[1]] if isinstance(x, tuple) else x for x in ins["f"]]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.15))
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin (retour du 2026-10-16)
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois (0,10 s mini : il parle très vite au n°3)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le temps fort = « Numéro 1 » (début de la liste, après l'accroche) -----------------------------------------
IW = next(i for i, w in enumerate(W_) if w["w"] == "Numéro" and W_[i + 1]["w"].startswith("1"))
DROP = min(B[1:], key=lambda b: abs(b / 30 - W_[IW]["s"])) / 30          # le raccord juste avant « Numéro 1 »
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = {
    # Reis (2026-10-17) : contenu valeur -> calme ; l'utilisateur : « calme = chill, style TikTok / Insta, pas du classique »
    "A_LastMinuteStudy": dict(track=M("ES_Last Minute Study - Matt Large.mp3"), start=98.40 - DROP, under_voice_db=5.5, boost=[(0.0, DROP, 4)] + END),   # lo-fi posé — CHOISIE par Reis ; +3 dB partout et +4 dB sur l'intro (« un chouille trop basse, surtout au début »)
    "B_Compute": dict(track=M("ES_Compute - Osoku.mp3"), start=19.75 - DROP, under_voice_db=9.5, boost=END),                         # downtempo doux
    "C_CommitmentIssues": dict(track=M("ES_Commitment Issues (Instrumental Version) - Katori Walker.mp3"), start=45.95 - DROP, under_voice_db=9.5, boost=END),   # beat hip-hop chill
    "D_Doze": dict(track=M("ES_Doze - Azucares.mp3"), start=12.40 - DROP, under_voice_db=8.0, boost=END),                             # chill trap planant
}
c.music = VERSIONS["A_LastMinuteStudy"]
c.build()
c.mix_versions(VERSIONS)
