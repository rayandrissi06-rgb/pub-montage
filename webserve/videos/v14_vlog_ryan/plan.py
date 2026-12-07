"""Vidéo 14 — vlog avec Ryan au Nobu (rush 0014, paysage 4K), reel « proof » de ~2 min. Style webserve (bande 4:3, un mot à la fois).
   Accroche (v3, retours du 2026-10-19 : « laisse finir la phrase où on voit le dashboard, et hop ça s'arrête, comme dans les vidéos
   YouTube, puis l'intro » ; « monte aussi le moment où il montre l'autre compte et fait l'addition, 13 000 ») : trois phrases
   ENTIÈRES — Société Générale (« Du coup, 7 882 euros… »), Revolut (« Donc la Revolut, 6 039 euros income »), l'addition (« Du coup,
   ce qui nous fait un total de… 13 000 ») — puis coupure sèche au noir, voix et musique coupées (edl["pause"], ~0,45 s), puis la bande
   se rouvre sur l'intro avec le temps fort de la musique.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v14_vlog_ryan/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json, re, unicodedata
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
F = lambda t: round(t * 30)
_n = lambda w: re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if unicodedata.category(c) != "Mn"))
def mot(txt, apres=0.0):
    """numéro du premier mot de la suite `txt` dit après `apres` secondes"""
    seq = [_n(x) for x in txt.split()]
    for i in range(len(W_) - len(seq) + 1):
        if W_[i]["s"] >= apres and all(_n(W_[i + k]["w"]) == seq[k] for k in range(len(seq))): return i
    raise SystemExit(f"mot introuvable : {txt} (après {apres} s)")
cut = lambda i: F(W_[i]["s"]) - 2                                # coupe 2 images avant le mot i
seg = lambda txt, n=0: [k for k, s_ in enumerate(e["segments"]) if s_["text"].startswith(txt)][n]   # numéro du (n+1)e morceau qui commence ainsi
BR = lambda a, b, t, **k: dict({"f": [a, b], "type": "broll", "src": "0014", "in": t, "zoom": 1.0, "face_y": 0.5}, **k)

# ---- plans de coupe (tous pris dans le rush 0014) — cadrages mesurés sur travail/frames/v14/g_*.jpg (grille en %) ----------------
k_ta, k_tb = 0, 1                                    # l'accroche : Société Générale, Revolut (la 3e phrase, « total… 13 000 », reste à l'image d'origine)
k_dm, k_13 = seg("Ça, c'est vraiment"), seg("On est le 13 octobre")
k_lg, k_sg, k_rv = seg("Les gars, j'suis"), seg("attends, du coup"), seg("Donc la Revolut", 1)   # (le 1er « Donc la Revolut » = l'accroche)
k_mc, k_vo = seg("Je suis à Monaco"), seg("on voyage toujours")
k_mo, k_pr = seg("Et je sais que si"), seg("Et ne prenez pas")
SG = dict(cx=1690, cy=900, zoom=1.2)                 # Société Générale : le téléphone (x 14-75 %) en entier, « Mes revenus 7 882,73 € »
RV = dict(cx=1800, cy=1080, zoom=1.1)                # Revolut : « Analytics » jusqu'à « Income €6 039 »
DM = dict(cx=2490, cy=1190, zoom=1.6)                # sa conversation : profil, « 30 mai à 20:57 », « Salut, tu vas bien ? »
REIS_ECOUTE = dict(cx=1200, cy=400, face_y=0.3, zoom=1.55)   # Reis qui écoute (Ryan enfile son sweat et sort du cadre : 4:57-5:01)
INSERTS = [
    # accroche (v3) : les deux comptes puis l'addition, chaque phrase entière — ces moments reviennent à leur place (principe de l'aperçu)
    BR(B[k_ta], B[k_ta + 1], 234.40, **SG),                                  # « Du coup, 7 882 euros, du coup c'est sur Société Générale »
    BR(B[k_tb], B[k_tb + 1], 261.40, **dict(RV, cx=2250)),                   # « Donc la Revolut, 6 039 euros income » (passage net 4:21-4:26, pas celui du film)
    # la preuve du temps
    # « Ça, c'est vraiment lui qui m'envoie un message le 30 mai » : image d'origine (c'est déjà l'écran de la conversation), cadre DM
    BR(B[k_13], B[k_13] + 46, 176.24, cx=2440, cy=1450, zoom=2.0),           # « On est le 13 octobre maintenant » : l'écran verrouillé « Mar. 13 oct. 21:20 »
                                                                             # (image d'origine, nette de 176,2 à 177,8 s seulement)
    BR(B[k_13] + 46, B[k_13 + 1], 163.86, **DM),                             # « …ça fait vraiment juste quelques mois qu'on travaille ensemble » : la conversation (suite)
    # les dashboards
    # la phrase de Ryan en entier puis « Alors… attends, du coup 7 882 euros… » : l'écran Société Générale d'un seul tenant (235,0-241,6,
    # net), puis plus serré sur « Mes revenus 7 882,73 € » pour la fin (à 241,6 la caméra quitte le téléphone)
    BR(B[k_lg], B[k_lg + 1], 235.00, **SG),                                  # « Les gars, j'suis pas rentier, donc quand vous voyez le logement… »
    BR(B[k_sg], F(B[k_sg] / 30 + 2.74), 235.00 + (B[k_lg + 1] - B[k_lg]) / 30, **SG),   # « attends, du coup, 7 882 euros, » (suite du même plan)
    BR(F(B[k_sg] / 30 + 2.74), B[k_sg + 1], 235.20, cx=1650, cy=970, zoom=1.5),         # « du coup c'est sur Société Générale » : serré sur les revenus (1.75 coupait le libellé)
    BR(B[k_rv], F(B[k_rv] / 30 + 3.35), 252.35, **RV),                       # « Donc la Revolut, 6 039 euros… » (avant le gros plan flou de 4:15.5)
    BR(F(B[k_rv] / 30 + 3.35), B[k_rv + 1], 259.90, **dict(RV, cx=2300)),    # « … income » : l'écran net de 4:20
    # « Je suis à Monaco, on voyage toujours ensemble » : le port et le Fairmont de nuit, Ryan au bord du cadre (0:06.5)
    BR(B[k_mc], F(B[k_vo] / 30 + 322.45 - e["segments"][k_vo]["in"]), 6.45, cx=1300, cy=1080),   # jusqu'à la fin de « ensemble »
    # Ryan enfile son sweat et sort du cadre pendant sa phrase clé : on passe sur Reis qui l'écoute (même instant du rush)
    BR(F(B[k_mo] / 30 + 296.90 - e["segments"][k_mo]["in"]), B[k_mo + 1], 296.90, **REIS_ECOUTE),
    BR(B[k_pr], F(B[k_pr] / 30 + 301.50 - e["segments"][k_pr]["in"]), e["segments"][k_pr]["in"], **REIS_ECOUTE),
]

# ---- cadrage face caméra par morceau : plan large à deux (zoom 1.0) ou serré sur celui qui parle (Reis à gauche, Ryan à droite) ----
LARGE = {"cx": 1960, "cy": 1080, "zoom": 1.0}
RYAN = {"cx": 2820, "cy": 400, "face_y": 0.3, "zoom": 1.4}
REIS = {"cx": 1180, "cy": 400, "face_y": 0.3, "zoom": 1.4}
CADRE = {
    "Ça, c'est vraiment": dict(DM, face_y=0.5),                                                         # l'écran de la conversation, au moment où il le montre
    "Les gars, je suis avec Ryan": {"cx": 1920, "cy": 1080, "zoom": 1.0},            # selfie à deux devant le port
    "On est où Ryan": {"cx": 1800, "cy": 1080, "zoom": 1.0},                         # selfie de Reis en marchant
    "On va voir un peu les résultats": {"cx": 2600, "cy": 1130, "face_y": 0.45, "zoom": 1.3},   # la caméra se pose sur Ryan, à sa table
    "Donc les gars, moi c'est Ryan": LARGE, "Maintenant 4-5 mois": RYAN,
    "Déjà, recontextualise": LARGE, "Alors je faisais": RYAN,
    "Donc là, je suis entre": RYAN, "Entre 10": LARGE, "Mais là, le mois": LARGE,   # (Reis se penche vers la caméra : il sortirait du plan serré)
    "Du coup, ce qui nous fait": LARGE, "En collecté": dict(RYAN, cx=2750),
    "Comment tu situes": LARGE, "En fait, je ne suis pas fier": LARGE,   # phrase entière (aparté compris) ; il tient son sweat
    "Et je sais que si": {"cx": 3000, "cy": 400, "face_y": 0.3, "zoom": 1.25},       # il se penche vers la caméra, bord droit
    "Et ne prenez pas": dict(RYAN, cx=2900, zoom=1.3), "En fait tu bosses": dict(REIS, cx=1270), "C'est par rapport": LARGE,
    "on voyage toujours": dict(RYAN, cx=2880, zoom=1.35), "Et on rigole": LARGE, "En fait, Ryan": dict(REIS, cx=1270),
    "Et du coup, qu'est-ce que ça peut": LARGE, "Comme j'ai dit": dict(RYAN, cx=2880), "50 !": LARGE,
    "On se branche": dict(REIS, cx=1270), "Ok, de toute": LARGE, "Obligatoire": dict(LARGE, zoom=1.1),
}
cam = {}
for k, s_ in enumerate(e["segments"]):
    key = next((x for x in CADRE if s_["text"].startswith(x)), None)
    if key: cam[k] = dict(CADRE[key])
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.0), cam=cam)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

# ---- composition --------------------------------------------------------------------------------------------------------------
c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
CHIFFRES = [i for i, w in enumerate(W_) if re.fullmatch(r"(13|7|6)\s\d{3}[.,]?", w["w"])]   # 13 000 (×2), 7 882, 6 039 (pas 10 000 / 20 000 : phrase trop rapide)
c.captions(min_show=0.10, cle=CHIFFRES, cle_show=0.6)                     # les montants des dashboards : en gros et en couleur
T1, TC = e["pause"]                            # fin de l'accroche (coupure sèche) ; fin du noir = la bande se rouvre sur l'intro
c.band_ops.append(                             # hop : noir d'un coup (pas d'animation), puis réouverture comme l'ouverture du style
    f'tl.set("#band",{{clipPath:"inset(405px 0px 405px 0px)"}},{T1:.3f});'
    f'tl.fromTo("#band",{{clipPath:"inset(270px 0px 270px 0px)"}},{{clipPath:"inset(0px 0px 0px 0px)",duration:0.8,ease:"power2.out",immediateRender:false}},{TC:.3f});'
    f'tl.fromTo("#zoomin",{{scale:0.92}},{{scale:1,duration:0.8,ease:"power2.out",immediateRender:false}},{TC:.3f});')
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre
c.sfx("impact", TC, -8)                        # elle se rouvre sur l'intro, sur le temps fort de la musique

# ---- musiques : l'accroche joue la montée du morceau, la musique s'arrête net avec l'image, temps fort à la réouverture --------------
DROP = TC
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
INTRO = [(0.0, T1 - 0.15, 4)]                   # Reis : « un chouille trop basse, surtout au début »
STOP = [(T1 - 0.15, DROP, -60)]                 # hop : la musique se coupe avec l'image (rampe de 0,3 s du moteur), repart pile sur DROP
BRK = []
VERSIONS = {
    # 2 plus tendues + 2 chill (règle de Reis) ; morceaux validés par Reis (Winning, Last Minute Study, Exile) + City of Sin (même style)
    "A_Winning": dict(track=M("ES_Winning (Instrumental Version) - Nbhd Nick.mp3"), start=24.70 - DROP, under_voice_db=4.5, breaks=BRK, boost=INTRO + STOP + END),   # trap sombre (validé, vidéo 01)
    "B_LastMinuteStudy": dict(track=M("ES_Last Minute Study - Matt Large.mp3"), start=98.40 - DROP, under_voice_db=5.0, breaks=BRK, boost=INTRO + STOP + END),   # lo-fi posé (validé, vidéo 02)
    "C_Exile": dict(track=M("ES_Exile - Henry Miles.mp3"), start=41.40 - DROP, under_voice_db=4.5, breaks=BRK, boost=INTRO + STOP + END),   # pulsations tendues (validé, vidéo 04)
    "D_CityOfSin": dict(track=M("ES_City of Sin (Instrumental Version) - Nbhd Nick.mp3"), start=19.20 - DROP, under_voice_db=6.0, breaks=BRK, boost=INTRO + STOP + END),   # chill trap mélancolique
}
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
