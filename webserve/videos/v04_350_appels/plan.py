"""Vidéo 04 — script 5 : « 350 appels de vente… j'étais totalement pauvre ». Style webserve (v01 validée) + plus de plans de coupe.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v04_350_appels/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (rush 0008, nuit, Nobu, assis) + 11 plans de coupe calés sur les mots (≈ 1 toutes les 10 s) -----------
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
CENTRE = dict(cx=1920, cy=1080, face_y=0.5)                      # plan d'ambiance sans visage (0013, 0014 : paysage 4K)
# v2 (2026-10-16) : nouveaux b-rolls iPhone (rush/B-rolls /) ; un passage de rush ne sert qu'une fois sur toutes les vidéos
# (tableau dans webserve/suivi.md). Cadrage vérifié avec webserve/kit_ws/apercu_brolls.py (build/apercu_brolls.jpg).
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
INSERTS = [
    BR(16, 28, "0013", 75.0),                     # « plus de 350 appels de vente en un mois pour mon agence » : l'équipe au téléphone, de nuit
    BR(40, 51, "IMG_0465.MOV", 90.5, **V(2200, cx=1188, zoom=1.2)),  # « génère plus de 100 000 euros par mois, tous les mois » : assis sur la Porsche au coucher du soleil
    BR(57, 67, "0007", 170.0),                    # « voir beaucoup de rendez-vous dans ton agenda nourrit ton ego » : il regarde son téléphone
    BR(98, 106, "IMG_0827.MOV", 6.5, **V(1750)),  # « plein d'entrepreneurs qui ne l'ont toujours pas compris » : la foule place du Casino
    BR(133, 143, "0003", 113.0, zoom=1.35, cx=1200, cy=820, face_y=0.30),   # « du contenu très large… en volume » : il tape sur son téléphone (Reis : on doit le voir, pas un écran)
    BR(151, 166, "0011", 320.0),                  # « Tu envoies 300 messages par jour à des personnes qui sont dans ta cible » : sur son téléphone
    BR(182, 192, "0009", 44.5),                   # « à quoi bon booker 10 appels de vente par jour » : il pianote sur son téléphone (0009@4-12 sert à la vidéo 01)
    BR(226, 237, "IMG_1954.MOV", 13.3, **V(800, cx=540)),  # (clip 1080×1920, pas 4K) « mais 100 000 euros de cash encaissé sur ton compte bancaire » : au volant du G-Wagon, la nuit
    BR(240, 248, "IMG_9986.mov", 0.4, **V(1800)), # « le gérant d'un moulin, tu es un entrepreneur » : dans ses bureaux
    BR(258, 266, "0003", 4.0, cx=864, cy=1100, face_y=0.40),     # « Parce qu'à la fin du mois, ton propriétaire » : les immeubles de l'esplanade
    BR(339, 348, "IMG_0135.MOV", 7.6, **V(2000)),   # (Reis : on doit me voir) il traverse le hall d'un palace # « qui est sain et qui imprime beaucoup de cash » : la terrasse d'un palace, de nuit
    BR(348, 366, "IMG_6820.MOV", 0.3, **V(2300)), # « dans les meilleures conditions, dans un endroit calme, avec leur ordinateur » : à l'ordinateur face au port
    BR(398, 407, "IMG_0837.MOV", 0.3, **V(2000)),   # (Reis : pas de b-roll sans lui) l'escalier d'un hôtel # « transformer ton agenda plein en centaines de milliers d'euros » : un resort sous les tropiques
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.08), cam={k: {"face_y": 0.52} for k in range(len(B) - 1)})   # (Reis) tête moins haute : marge au-dessus des cheveux
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10, cle=[410])   # « AGENDA » en gros et en couleur (Reis)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le temps fort = « Aujourd'hui… » (juste après « j'étais totalement pauvre ») --------------------------------
IW = next(i for i, w in enumerate(W_) if w["w"].startswith("Aujourd"))
DROP = min(B[1:], key=lambda b: abs(b / 30 - W_[IW]["s"])) / 30          # le raccord juste avant « Aujourd'hui »
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = {
    # 2 dramatiques (Reis : storytelling, tension) + 2 chill style Insta (l'utilisateur, 2026-10-17) ; bascule sur « Aujourd'hui »
    "A_Exile": dict(track=M("ES_Exile - Henry Miles.mp3"), start=41.40 - DROP, under_voice_db=3.5, boost=END),   # CHOISIE par Reis ; +3 dB (« musique un chouille trop basse »)                          # pulsations sombres
    "B_WeAllDieYoung": dict(track=M("ES_We All Die Young - Hampus Naeselius.mp3"), start=8.00 - DROP, under_voice_db=5.5, boost=END),  # suspense orchestral
    "C_CityOfSin": dict(track=M("ES_City of Sin (Instrumental Version) - Nbhd Nick.mp3"), start=19.20 - DROP, under_voice_db=7.0, boost=END),   # chill trap mélancolique
    "D_ElevenSeventeen": dict(track=M("ES_Eleven Seventeen (Instrumental Version) - Tilden Parc.mp3"), start=80.05 - DROP, under_voice_db=7.5, boost=END),   # chill trap posé
}
c.music = VERSIONS["A_Exile"]
c.build()
c.mix_versions(VERSIONS)
