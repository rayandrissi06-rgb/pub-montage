"""Vidéo 03 — script 4 : « J'ai passé un an et trois mois… » (show-up rate). Style webserve (v01 validée) + plus de plans de coupe.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v03_show_up_rate/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0004, jour, esplanade) + 18 plans de coupe calés sur les mots (≈ 1 toutes les 11 s) -------------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
DOS = dict(cx=864, cy=860, face_y=0.30)                          # 0003, il est de dos ou de profil : pas de visage détectable
# v2 (2026-10-16) : nouveaux b-rolls iPhone (rush/B-rolls /) ; un passage de rush ne sert qu'une fois sur toutes les vidéos
# (tableau dans webserve/suivi.md). Avant « Maintenant… » : la galère (nuit, fatigue) ; après : la réussite. Cadrage vérifié avec
# webserve/kit_ws/apercu_brolls.py (build/apercu_brolls.jpg). La table du Nobu (0011/0009) : 5 fois au plus, espacées.
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
INSERTS = [
    BR(8, 22, "0011", 380.0),                     # « travailler sur mon business comme si ma vie en dépendait, 12 heures par jour » : de nuit, sur son téléphone
    BR(22, 29, "0003", 177.1, **DOS),             # « gagner absolument zéro euro » : de dos, face à la mer
    BR(79, 86, "IMG_0081.mov", 0.3, **V(1950)),   # « Enfin bref, j'ai tout remis en question » : il marche seul, de dos, la nuit
    BR(107, 115, "0003", 16.0, face_y=0.40),      # « la folie c'était de faire toujours la même chose » : il revient sur ses pas
    BR(199, 209, "IMG_0912.MOV", 0.05, **V(1730, zoom=1.15)),   # « attendre les gens en visioconférence » : un appel en visio sur l'ordinateur
    BR(238, 247, "0009", 30.0),                   # « tu t'es booké ces heures dans ton calendrier » : il attend, la main sur le front
    BR(247, 253, "IMG_9987.MOV", 0.2, **V(1850)), # « personne ne se présente au rendez-vous » : il traverse un grand bureau vide
    BR(259, 264, "IMG_1303.mov", 4.4, **V(1700)),  # « Maintenant, quelques années plus tard » : il traverse le hall d'un palace (le lifestyle sur le saut dans le temps, pas sur le show up rate)
    BR(271, 281, "0013", 40.0),                   # « plus de 9 personnes sur 10 se présentent au rendez-vous » : l'équipe, de nuit
    BR(286, 304, "IMG_0831.MOV", 26.0, zoom=1.4, cx=1180, cy=1610, face_y=0.30),  # « entre 9 et 12 appels de vente dans notre calendrier » : son téléphone, place du Casino
    BR(330, 343, "0007", 195.5),                 # « on contacte tous nos leads entrants en moins de 60 secondes » : au téléphone avec un client (la place du Casino sert déjà 10 s avant)
    BR(503, 516, "IMG_0841.MOV", 0.1, **V(1500, cx=820, zoom=1.25)),   # début du clip : ciel bleu bien exposé et net (Reis), yeux sur le téléphone
    BR(516, 526, "IMG_0829.MOV", 10.6, zoom=1.3),   # « Il faut absolument que tes prospects sachent qui tu es » : il marche place du Casino, les yeux sur son téléphone (vérifié toutes les 0,2 s : jamais dans l'objectif)
    BR(603, 615, "0011", 520.0),                  # « Tu sens que tu brûles ton temps, ton énergie et ton argent » : tard le soir, épuisé
    BR(654, 666, "IMG_6820.MOV", 1.3, **V(2300)), # « un enchaînement d'étapes qu'on reproduit systématiquement avant chaque rendez-vous » : au travail sur l'ordinateur
    BR(700, 710, "0003", 161.0, face_y=0.30),     # « Et j'ai réuni ces étapes-là dans un document extrêmement complet » : face à la mer, téléphone
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.15))
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10, cle=[759])   # « AGENDA » en gros et en couleur (Reis)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le temps fort = « Maintenant, quelques années plus tard… » (l'histoire bascule de l'échec à la réussite) ----------
IW = next(i for i, w in enumerate(W_) if w["w"].startswith("Maintenant"))
DROP = min(B[1:], key=lambda b: abs(b / 30 - W_[IW]["s"])) / 30          # le raccord juste avant « Maintenant »
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = {
    # 2 dramatiques (Reis : storytelling, tension) + 2 chill style Insta (l'utilisateur, 2026-10-17) ; bascule sur « Maintenant »
    "A_AlwaysBeside": dict(track=M("ES_Always Beside - Hampus Naeselius.mp3"), start=138.35 - DROP, under_voice_db=3.5, boost=END),   # CHOISIE (2026-10-19) ; +3 dB comme la 02 et la 04 (« musique un chouille trop basse »)          # cordes sombres en montée
    "B_SignalToNoise": dict(track=M("ES_Signal to Noise - Hampus Naeselius.mp3"), start=69.95 - DROP, under_voice_db=6.5, breaks=[(DROP - 1.0, DROP)], boost=END),   # suspense
    "C_AirplaneMode": dict(track=M("ES_Airplane Mode (Instrumental Version) - Tilden Parc.mp3"), start=95.25 - DROP, under_voice_db=7.5, boost=END),   # chill trap sombre
    "D_PinkClouds": dict(track=M("ES_Pink Clouds (Instrumental Version) - Tilden Parc.mp3"), start=77.85 - DROP, under_voice_db=8.0, boost=END),        # beat chill planant
}
c.music = VERSIONS["A_AlwaysBeside"]
c.build()
c.mix_versions(VERSIONS)
