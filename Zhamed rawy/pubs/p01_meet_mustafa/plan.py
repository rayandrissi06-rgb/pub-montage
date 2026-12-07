"""Pub Rawi 01 — « Meet Mustafa Khamash » (Script/Meet Mustafa Khamash.md). Style Kart : skill monter-pub-rawi.
   Voix : voix/a_ecouter/3_Benjamin.wav (au choix de l'utilisateur ; pour changer : mots_script.py puis relancer ce plan).
   Toutes les coupes et tous les cartons sont calés sur les mots (numéros de words.json = mots du script, identiques pour toute voix).
   usage (racine) : work/.venv/bin/python "Zhamed rawy/pubs/p01_meet_mustafa/plan.py"  puis  kit_rawi/bake.py <pub>"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Zhamed rawy", "kit_rawi"))
from compose_rawi import CompR

PUB = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
os.chdir(ROOT)
FPS, OUTRO = 30, 2.4
w = json.load(open(f"{PUB}/words.json"))
def t(i): return w[i]["s"]
def te(i): return w[i]["e"]
def cut(i):
    """instant de coupe avant le mot i : milieu du blanc s'il y en a un, sinon juste avant le mot"""
    g0, g1 = te(i - 1), t(i)
    return (g0 + g1) / 2 if g1 - g0 > 0.1 else g1 - 0.05
def F(x): return int(round(x * FPS))

VOICE = "Zhamed rawy/voix/a_ecouter/3_Benjamin.wav"
N = F(84.31 + OUTRO)
AM = "Zhamed rawy/kart group /Al Maktoum Archives /"
AUH = "Zhamed rawy/kart group /AUH Creators HQ sight visit /"
DM = "Zhamed rawy/kart group /Dar Mira /"
CHQ = "Zhamed rawy/kart group /Dubai Creators HQ/"
FL = "Zhamed rawy/kart group /Front Liners edit /"
IG = "Zhamed rawy/Vidéo Insta /kart_group/"; IGM = "Zhamed rawy/Vidéo Insta /mustafa_khamash_/"
def ref(code):                                                # K03, M05… -> fichier (analyse/ref/index.txt)
    return "Zhamed rawy/" + dict(l.rstrip("\n").split("\t") for l in open("Zhamed rawy/analyse/ref/index.txt"))[code]
K01, K03, K04, K12, K14, K16, K17, K18, K24, K25 = (ref(k) for k in ("K01", "K03", "K04", "K12", "K14", "K16", "K17", "K18", "K24", "K25"))
M05, M07, M08 = (ref(k) for k in ("M05", "M07", "M08"))
CALLI = "Zhamed rawy/kart group /Dubai Creators HQ/copy_A3DE747F-374C-470F-B5F4-41070F0BF3E5.MOV"          # 4K, l'installation calligraphique
AUHV = "Zhamed rawy/kart group /AUH Creators HQ sight visit /Reel/copy_AA80E091-9B95-4B49-BEC8-ACA744480DCF.mov"  # 1080p, visite
HADDAD = "Zhamed rawy/kart group /Haddad /IMG_1390.MOV"                                                    # 1080p 60 i/s, sculpture

# v2 (retours du 2026-10-17) : surtout de la vidéo, beaucoup moins de Mustafa, aucune bande noire, chaque plan illustre sa phrase,
# un peu plus de rythme (≈ 1,5-2 s par plan, mouvements un peu plus marqués)
def photo(src, c0=(0.5, 0.5, 1.0), c1=None, look="photo", **k): return dict(src=src, c0=c0, c1=c1 or (c0[0], c0[1], c0[2] * 1.08), look=look, **k)
def vid(src, tin, seg, c0=(0.5, 0.5, 1.0), c1=None, look="reel", **k):
    return dict(src=src, **{"in": tin}, seg=seg, c0=c0, c1=c1 or (c0[0], c0[1], c0[2] * 1.05), look=look, **k)
NOTXT = (0.5, 0.44, 1.12)                                   # K16 / K17 : recadré pour sortir le petit texte incrusté en bas

X = 0.6                                                      # fondu enchaîné entre deux parties du texte
SHOTS = [  # (début, plan) — chaque plan va jusqu'au début du suivant
    (0.0,          photo(AM + "DSC_0089.JPG", (0.5, 0.40, 1.04), (0.5, 0.42, 1.12), look="bw")),   # Meet Mustafa Khamash (carton nom)
    (cut(7),       vid(CALLI, 6.58, (6.53, 8.43), look="photo")),                                    # and the founder and — il pose son œuvre
    (t(11) - 0.1,  vid(CALLI, 14.50, (14.47, 15.93), look="photo")),                                 # Creative Director of — la main place une lettre
    (cut(14),      vid(K24, 0.02, (0.0, 2.23))),                                                     # Kart Group — a Dubai-based (logo ; vue sur les tours)
    (t(18) + 0.1,  vid(K01, 9.50, (9.47, 11.17))),                                                   # luxury interior architecture
    (t(21) - 0.1,  vid(K01, 8.12, (8.10, 9.47))),                                                    # and design studio,
    (cut(24),      vid(K04, 14.0, (13.97, 15.40))),                                                  # with more than two — l'atelier
    (t(28) - 0.15, vid(K04, 17.70, (17.67, 19.83))),                                                 # decades of experience. — le fauteuil se construit
    (cut(31),      vid(K16, 5.02, (3.47, 6.60), NOTXT, (0.5, 0.44, 1.18))),                         # Over the years, — pied de lampe ambré (logo incrusté avant 5 s)
    (t(34) - 0.12, photo(AUH + "DSC_0390.JPG", (0.5, 0.45, 1.0))),                                   # Mustafa and his team
    (cut(38),      vid(K18, 6.95, (6.90, 9.53))),                                                    # have worked on high-profile projects across — vue depuis la tour
    (t(43) + 0.23, vid(K25, 10.47, (10.44, 12.68))),                                                 # the UAE and the region — œuvre « carte du monde »
    (cut(49),      vid(K24, 16.05, (15.97, 18.70))),                                                 # including government, corporate
    (t(52) - 0.05, vid(K03, 8.45, (8.43, 10.20))),                                                   # and luxury residential
    (t(54) + 0.03, vid(K03, 17.05, (17.03, 18.33))),                                                 # residential spaces.
    (cut(56),      vid(K01, 27.06, (27.03, 28.37))),                                                 # Their portfolio
    (t(58) - 0.05, vid(K01, 32.52, (32.50, 34.07))),                                                 # includes projects
    (t(60) - 0.1,  vid(K01, 44.22, (44.20, 45.50))),                                                 # such as
    (cut(62),      vid(K18, 3.65, (3.60, 6.90))),                                                    # [carton] Prime Minister's Office, Dubai
    (t(68) + 0.05, vid(K25, 0.0, (0.0, 1.50))),                                                      # government institutions
    (t(70) - 0.1,  vid(K03, 13.70, (13.63, 16.80))),                                                 # luxury residences
    (cut(72),      vid(K12, 7.2, (6.57, 14.20), look="render")),                                     # and high-end hospitality spaces
    (cut(76),      photo(AM + "DSC_0079.JPG", (0.355, 0.5, 1.3), (0.355, 0.52, 1.4), x=X)),        # Mustafa himself trained at the (livres « Zayed » hors cadre)
    (t(81) - 0.1,  vid(M08, 37.0, (36.70, 44.10))),                                                  # [carton] Istituto … di Venezia
    (cut(87),      vid(CALLI, 17.43, (17.40, 19.07), look="photo")),                                 # with early experience
    (t(90) - 0.03, vid(CALLI, 19.10, (19.07, 20.57), look="photo")),                                 # alongside internationally
    (t(92),        vid(CALLI, 21.93, (21.90, 23.40), look="photo")),                                 # recognised names
    (cut(94),      vid(M08, 20.0, (19.77, 36.70))),                                                  # [carton] Zaha Hadid Architects / Philippe Starck
    (cut(101),     photo(AM + "DSC_0113.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.09), x=X)),          # Today, after more than twenty
    (t(106) - 0.1, vid(K16, 12.47, (12.43, 15.07), NOTXT, (0.5, 0.44, 1.18))),                      # years of experience — marqueterie
    (cut(109),     photo(AM + "DSC_0193.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.08))),                  # he is opening just [carton] three slots …
    (cut(123),     photo(AM + "DSC_0075.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06), x=X)),            # [carton] This is not for everyone.
    (cut(128),     photo(AUH + "DSC_0427.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.08), x=X)),         # The objective is to work closely (K18 : panneau de chantier couvert de logos -> écarté)
    (t(134) - 0.13, photo(AM + "DSC_0246.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.08))),                 # with a limited number of clients — alcôve intime (K24 9 s = salle de formation : incohérent)
    (cut(140),     vid(K01, 34.10, (34.07, 35.53))),                                                 # who are looking to create something
    (t(146) - 0.2, vid(K03, 6.9, (6.88, 8.40))),                                                     # truly exceptional
    (cut(148),     photo(DM + "IMG_0121.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06))),                  # whether that's a luxury villa
    (t(152) - 0.05, vid(K17, 5.0, (4.00, 12.43), NOTXT, (0.5, 0.44, 1.17), look="render")),        # villa, residence,
    (t(154) + 0.15, vid(K24, 32.64, (32.62, 35.0))),                                                 # or high-end interior project — trois arches
    (cut(158),     vid(K04, 0.03, (0.0, 1.17))),                                                     # If you're planning a — les dessins
    (t(160) - 0.05, vid(HADDAD, 4.6, (0.0, 9.1), look="photo")),                                      # project in the UAE — sculpture aux couleurs des Émirats
    (cut(166),     vid(K14, 14.40, (13.70, 16.17))),                                                 # and want to see whether — le choix des échantillons
    (t(171) - 0.05, photo(AM + "DSC_0134.JPG", (0.5, 0.42, 1.0), (0.5, 0.42, 1.08))),               # it could be a fit for Mustafa
    (t(178) - 0.05, vid(AUHV, 19.78, (19.73, 22.10), look="photo")),                                 # and the Kart Group team…
    (cut(183),     photo(AM + "DSC_0200.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.07), x=0.8)),          # [fin] Apply below to see if you qualify.
]
shots = []
for k, (s, sh) in enumerate(SHOTS):
    a = F(s); b = F(SHOTS[k + 1][0]) if k + 1 < len(SHOTS) else N
    shots.append(dict(sh, f=[a, b]))
edl = {"fps": FPS, "segments": [{"id": "VO", "src": VOICE, "in": 0.0, "frames": N, "text": "voix off"}], "grade": "", "shots": shots}
c = CompR(PUB, edl)

# ---- cartons ----------------------------------------------------------------------------------------------------------------
c.card(0.25, cut(7) - 0.05, title="Mustafa Khamash", label="Award-winning Emirati architect", label_after=True, t_label=0.85,
       y=1290, size=104, veil=0, tdur=1.0)                                                                      # Meet Mustafa Khamash. An award-winning Emirati architect,
c.logo(t(14) - 0.05, cut(19) - 0.05, y=780, width=460, veil=0.45)                                    # Kart Group
c.card(cut(62) + 0.02, t(68), title="Prime Minister’s Office", label="Dubai", label_after=True, size=88, tdur=0.6, out=0.3,
       veil_from=cut(62) + 0.35)
c.card(t(81) - 0.05, cut(87) - 0.05, title="Istituto Universitario<br/>di Architettura<br/>di Venezia", label="", size=78, y=700)
c.card(t(94) - 0.05, t(101) + 0.25, label="Alongside", lines=[("Zaha Hadid Architects", t(95) - 0.05), ("Philippe Starck", t(98) - 0.05)],
       size=80, y=760, tdur=0.6, out=0.3)                                           # déborde sur « Today » : le plan suivant sort du flou
c.card(t(113) - 0.08, cut(123) - 0.05, title="Three slots", label="Selected projects in the UAE", label_after=True, size=118,
       t_label=t(116) - 0.1, y=800)
c.card(cut(123) + 0.05, cut(128) - 0.05, title="This is not for everyone.", italic=True, size=84, veil=0.92, y=860, tdur=0.6, out=0.3)
c.end(cut(183), t(183) - 0.05, "Apply below", t(185) - 0.05, "to see if you qualify", veil=0.7)

# ---- sous-titres (texte du script, morceaux de 2 à 7 mots ; rien sous les cartons qui disent déjà ces mots) ----------------------
for i0, i1 in [(7, 9), (10, 15), (16, 18), (19, 20), (21, 23), (24, 28), (29, 30),
               (31, 33), (34, 37), (38, 42), (43, 48), (49, 51), (52, 55),
               (56, 58), (59, 61), (68, 69), (70, 71), (72, 75),
               (76, 80), (87, 89), (90, 91), (92, 93),
               (101, 106), (107, 108), (109, 112),
               (128, 133), (134, 139), (140, 144), (145, 147), (148, 152), (153, 157),
               (158, 165), (166, 170), (171, 177), (178, 182)]:
    c.say(i0, i1)

# ---- sons : très peu (style Kart) -------------------------------------------------------------------------------------------
c.sfx("bass", t(123) - 0.02, -6)                       # « This is not for everyone » : une note grave, seule
c.sfx_duck_db = 4

# ---- musique : temps fort sur « The objective » (juste après « This is not for everyone », dit presque dans le silence) ----------
# calage et niveau : kit/music_fit.py <pub> 62.34 musique/*.mp3 --target 16 --peaks 12 (voix Benjamin) ; 4 morceaux Epidemic « elegant »
DROP = t(128)
M = lambda f: f"{ROOT}/Zhamed rawy/musique/{f}"
BRK = [(cut(123), DROP)]                                   # coupure filtrée pendant « This is not for everyone »
END = [(te(189) + 0.3, c.dur, 3)]                          # la musique remonte sur le carton de fin
VERSIONS = {
    "A_LesArtistes": dict(track=M("ES_Les Artistes - Eva Hummingbird.mp3"), start=148.70 - DROP, under_voice_db=10.5, breaks=BRK, boost=END),
    "B_BlushingSky": dict(track=M("ES_Blushing Sky - Charles Holme.mp3"), start=80.20 - DROP, under_voice_db=12.0, breaks=BRK, boost=END),
    "C_DejaVu":      dict(track=M("ES_Deja Vu - Eva Hummingbird.mp3"), start=112.15 - DROP, under_voice_db=11.5, breaks=BRK, boost=END),
    "D_Nectar":      dict(track=M("ES_Nectar - Dye O.mp3"), start=160.80 - DROP, under_voice_db=11.5, breaks=BRK, boost=END),
}
c.music = VERSIONS["A_LesArtistes"]
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
