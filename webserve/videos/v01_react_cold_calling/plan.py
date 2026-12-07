"""Vidéo 01 — script 1 : réaction au reel d'Evan (cold calling). Style webserve (références WNY) : bande 4:3 sur noir, un mot à la fois.
   Lancer depuis la racine du projet :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v01_react_cold_calling/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)

# ---- plans de la bande (images à 30 i/s) : calculés à partir des mots (words.json) et des morceaux (edl.json), jamais tapés à la main
# Partie Evan : son reel (image + son propre), coupé sur les vraies réactions du présentateur (rush 0001 = reel + 8,94 s, mesuré deux
# fois par corrélation). La pause de 0,5 s d'Evan avant « Je peux vous dire » est raccourcie : la coupe est cachée sous le plan P3.
# Réaction : à chaque raccord dans la même prise, le cadre alterne 1,0 / 1,12 pour adoucir la coupe ; « Et en cold calling, j'ai dû
# faire exactement la même chose » : plan de nuit (rush 0009), il compose un numéro au Nobu.
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
def reel(f):                                                     # image du montage -> seconde du reel d'Evan
    k = max(j for j in range(len(B) - 1) if B[j] <= f); return e["segments"][k]["in"] + (f - B[k]) / 30
EV = dict(type="cam", zoom=1.0, face_y=0.35)   # gros plan selfie : front à peine coupé, le mot tombe sur la barbe (comme R5)
P = lambda f0, f1: {"f": [f0, f1], "type": "broll", "src": "0001", "in": round(reel(f0) + 8.94, 3), "zoom": 1.0}
c1, c2, c3, c4, c5, c6 = cut(18), cut(29), cut(43), cut(51), cut(72), cut(92)
assert B[1] < c6 < B[2], "le dernier plan d'Evan doit rester dans le 2e morceau du reel"
SHOTS = [
    dict(EV, f=[0, c1]),          # Evan : « J'en suis pas fier mais j'ai les couilles de l'assumer. Au tout début où je faisais du business, »
    P(c1, c2),                    # il regarde la vidéo sur son téléphone (on comprend que c'est une réaction)
    dict(EV, f=[c2, c3]),         # « pour leur demander si elles avaient un site web. Quand elles me disaient non, »
    P(c3, c4),                    # il sourit : « je disais que je préférais pas être client »
    dict(EV, f=[c4, c5]),         # « Et l'après-midi, je rappelais avec mon vrai numéro… tous les jours, elles perdaient des clients »
    P(c5, c6),                    # il rit : « sans site internet… moins cher que le marché. Je peux vous dire » (cache la coupe du reel)
    dict(EV, f=[c6, B[2]]),       # « que mon nombre de rendez-vous, il explosait. »
    {"f": [B[2], B[3]], "type": "cam", "zoom": 1.0},
    {"f": [B[3], B[4]], "type": "cam", "zoom": 1.12},
    {"f": [B[4], cut(178)], "type": "broll", "src": "0009", "in": 11.6, "zoom": 1.0, "face_y": 0.22},
    {"f": [cut(178), B[5]], "type": "cam", "zoom": 1.0},
    {"f": [B[5], B[6]], "type": "cam", "zoom": 1.12},
    {"f": [B[6], B[7]], "type": "cam", "zoom": 1.0},
    {"f": [B[7], B[8]], "type": "cam", "zoom": 1.12},
    {"f": [B[8], B[9]], "type": "cam", "zoom": 1.0},
    {"f": [B[9], B[10]], "type": "cam", "zoom": 1.12},
]
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

from compose_ws import CompWS, f2t
c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin (demandé le 2026-10-16)
c.sfx_duck_db = 4

c.captions()                                   # un mot à la fois, de « J'en » à « suite »
c.push(0, B[2] / 30, 1.0, 1.05)                 # pendant la vidéo d'Evan : lent travelling avant

# bruitages : discrets, la sobriété fait le style (les références n'en ont presque pas)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : le temps fort = le début de la réaction (« Vous ne vous rendez pas compte… »), après l'histoire d'Evan --------
DROP = B[2] / 30                                 # début de la réaction (bornes actuelles : pas de f2t, déjà resserrées)
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(260) + 0.3, c.dur, 3)]               # la musique remonte après le dernier mot
VERSIONS = {
    # trap épique mélancolique, très graves (la plus proche des références) : creux pendant l'histoire, 808 sur la réaction,
    # coupure vers 47 s puis gros retour sur « pour laquelle il me payait par la suite »
    "A_AfterMySpot": dict(track=M("ES_After My Spot (Instrumental Version) - Witchitaw Slim.mp3"), start=51.25 - DROP, under_voice_db=8.0, boost=END),
    # trap sombre : silence total du morceau pile sur « il explosait », puis impact sur la réaction
    "B_Winning": dict(track=M("ES_Winning (Instrumental Version) - Nbhd Nick.mp3"), start=24.70 - DROP, under_voice_db=7.0, boost=END),
    # trap triste, plus rythmée
    "C_SolitarySummer": dict(track=M("ES_Solitary Summer - Dylan Sitts.mp3"), start=68.60 - DROP, under_voice_db=9.0, boost=END),
    # piano tragique sans batterie, le plus « cinéma »
    "D_Birth": dict(track=M("ES_Birth - Gavin Luke.mp3"), start=35.20 - DROP, under_voice_db=6.0, boost=END),
}
c.music = VERSIONS["A_AfterMySpot"]
c.build()
c.mix_versions(VERSIONS)
