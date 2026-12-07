"""Vidéo 05 — vlog de nuit au Nobu (rushes 0007, 0009, 0011) : on appelle Kalim en direct (deux demandes de chantier le 1er jour),
   son site n'est pas à jour -> « on te le refait », puis le bilan. Style webserve (v01 validée), ~2 min.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v05_vlog_appel_client/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

# ---- plans : face caméra (le vlog lui-même : Reis, Ilyas, Ahmed) + 4 plans de coupe de la même soirée, calés sur les mots -------
# Chaque plan de coupe montre Reis en action (règles de Reis, 2026-10-17), sans écran de téléphone lisible.
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
# n° des mots visés par le texte (k-ième occurrence), pas en dur : ils bougent quand la voix change
iw = lambda txt, k=0: [i for i, w in enumerate(W_) if w["w"].rstrip(".,?! ").lower() == txt][k]
I29, I47 = iw("lancé") - 2, iw("donc")        # « On a lancé… pour lui » jusqu'à « Donc on va l'appeler »
IC, IV = iw("chaque"), iw("essayer") - 2      # « Chaque jour, on a de nouvelles victoires. »
IA, IO = iw("allez", 2), iw("oui")            # « Allez, let's go… Kalim. Allô ? » jusqu'au « Oui ? » de Kalim (allez 0 et 1 : Ilyas)
IS, ISc = iw("client", 2), iw("comme", 1)     # (Ilyas) « client satisfait de plus… chantier signé pour la première visite » jusqu'à « comme quoi »
ZOOMS = (1.0, 1.12)
# (Ilyas) « …vous avez la preuve » -> « Les gars, notre vraie satisfaction » : le plan suivant commence flou (Reis attrape la caméra,
# 930,2-930,9 s) ; l'image d'Ilyas (muet après « preuve ») continue 0,5 s sous « Les gars » — même cadre exactement
import paths as P_, cadre as C_
kq = max(k for k in range(len(B) - 1) if B[k] <= round(W_[iw("comme", 1)]["s"] * 30))      # le morceau « comme quoi… la preuve »
sq = e["segments"][kq]; zq = ZOOMS[kq % 2]
xq, yq, wq, hq = C_.crop({"zoom": zq}, P_.rush_file("0011"), sq["in"], sq["in"] + sq["frames"] / 30)
LCUT = {"f": [B[kq + 1], B[kq + 1] + 15], "type": "broll", "src": "0011", "in": round(sq["in"] + sq["frames"] / 30, 3), "zoom": zq,
        "cx": xq + wq / 2, "cy": yq, "face_y": 0.0}
INSERTS = [
    # « On a lancé ses campagnes publicitaires aujourd'hui, et on a déjà deux grosses demandes de chantier pour lui » : il tape sur
    # son téléphone au salon du Fairmont (même soirée) ; couvre la coupe « hier, non, aujourd'hui » (morceau de 0,4 s)
    BR(I29, I47, "0014", 128.0, zoom=1.2, cx=1160, cy=700, face_y=0.35),
    # « Allez, let's go, ben écoutez, on va appeler Kalim. — Allô ? » : à la table, son téléphone en main (0009 15-18,2 s, regard sur le
    # téléphone à chaque 0,2 s). Gardé (l'utilisateur, 2026-10-20) : « c'est comme s'il était en train de taper le numéro, donc ça va ».
    # En revanche l'au revoir à Kalim sur un plan de lui muet au téléphone (même table) était « vraiment bizarre » : phrase retirée.
    BR(IA, IO, "0009", 15.0),
    # « Chaque jour, on a de nouvelles victoires » : il marche place du Casino, de nuit, au téléphone (IMG_0828 ; v02 a pris 12-17 s)
    BR(IC, IV, "IMG_0828.MOV", 7.6, **V(1900)),
    # (Ilyas) « client satisfait de plus, on va lui faire son petit site web. Demain, possiblement chantier signé pour la première
    # visite » : Ilyas se penche sur l'objectif (on ne voit plus que sa bouche, 908,4-910,5 s), puis deux bouts de 0,7-0,8 s -> Reis
    # de dos, ordinateur ouvert, au téléphone face à la mer (IMG_6819, v02 en a pris le début)
    BR(IS, ISc, "IMG_6819.MOV", 1.0, **V(2000, cx=900)),
    LCUT,
]
SHOTS = plans(B, INSERTS, zooms=ZOOMS)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois (ça parle vite par moments)
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : temps fort = le début de l'appel (« Allô ? ») ; baissées de 3 dB pendant Kalim (voix du téléphone) -----------
IW = next(i for i, w in enumerate(W_) if w["w"].startswith("Allô"))
DROP = min(B[1:], key=lambda b: abs(b / 30 - W_[IW]["s"])) / 30          # le raccord juste avant « Allô ? »
KALIM = [(B[k] / 30, B[k + 1] / 30, -3) for k, s in enumerate(e["segments"]) if "highpass" in s.get("pre", "")]
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)] + KALIM
VERSIONS = {
    # Reis : vlog = histoire -> 2 tendues + 2 chill ; morceaux qu'il a validés d'abord ; ~2 dB au-dessus du calcul (« un chouille trop basse »)
    "A_LastMinuteStudy": dict(track=M("ES_Last Minute Study - Matt Large.mp3"), start=98.40 - DROP, under_voice_db=6.0, boost=END),   # lo-fi posé (validé, vidéo 02)
    "B_Winning": dict(track=M("ES_Winning (Instrumental Version) - Nbhd Nick.mp3"), start=45.05 - DROP, under_voice_db=4.5, breaks=[(DROP - 1.0, DROP)], boost=END + [(0, 15.0, 6)]),   # trap sombre (validé, vidéo 01) ; intro -32 dB -> +6 jusqu'à sa montée (15 s)
    "C_Exile": dict(track=M("ES_Exile - Henry Miles.mp3"), start=41.40 - DROP, under_voice_db=5.0, boost=END + [(0, DROP - 0.7, 5)]),   # pulsations tendues (validé, vidéo 04) ; montée lente : +5 avant le temps fort (fin dans un creux)
    "D_PinkClouds": dict(track=M("ES_Pink Clouds (Instrumental Version) - Tilden Parc.mp3"), start=77.85 - DROP, under_voice_db=6.0, boost=END + [(12.0, DROP - 0.7, 6)]),   # chill trap ; passage calme 12 s -> temps fort : +6
}
c.music = VERSIONS["A_LastMinuteStudy"]
c.build()
c.mix_versions(VERSIONS)
