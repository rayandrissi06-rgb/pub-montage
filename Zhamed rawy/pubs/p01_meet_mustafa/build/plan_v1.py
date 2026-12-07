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
IG = "Zhamed rawy/Vidéo Insta /kart_group/"
K03, K08, K12 = IG + "3961152859692759078_4050595850.mp4", IG + "3831539155390762573_1499517806.mp4", IG + "3770056055947600160_1499517806.mp4"
K18, K24, K25 = IG + "3753182547879730758_1499517806.mp4", IG + "3638800910396075345_1499517806.mp4", IG + "3623592560807796425_1499517806.mp4"

def photo(src, c0=(0.5, 0.5, 1.0), c1=None, look="photo", **k): return dict(src=src, c0=c0, c1=c1 or (c0[0], c0[1], c0[2] * 1.06), look=look, **k)
def reel(src, tin, seg, c0=(0.5, 0.5, 1.0), c1=None, look="reel", **k):
    return dict(src=src, **{"in": tin}, seg=seg, c0=c0, c1=c1 or (c0[0], c0[1], c0[2] * 1.04), look=look, **k)
def frame(src, **k): return dict(src=src, layout="frame", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), look="photo", frame_y=880, **k)

X = 0.6                                                      # fondu enchaîné entre deux parties du texte
SHOTS = [  # (début, plan) — chaque plan va jusqu'au début du suivant
    (0.0,        photo(AM + "DSC_0089.JPG", (0.5, 0.40, 1.04), (0.5, 0.42, 1.12), look="bw")),        # Meet Mustafa Khamash (portrait N&B)
    (cut(7),     photo(AM + "DSC_0109.JPG", (0.45, 0.5, 1.0), (0.45, 0.5, 1.06))),                  # and the founder and Creative Director of (DSC_0064 : portraits de dirigeants derrière lui -> écartée)
    (cut(14),    photo(AM + "DSC_0250.JPG", (0.5, 0.52, 1.0), (0.5, 0.52, 1.07))),                  # Kart Group — (logo) a Dubai-based luxury
    (t(20) - 0.2, reel(K24, 0.0, (0.0, 2.17))),                                                       # (luxury) interior architecture and design studio — vue sur les tours
    (cut(24),    photo(AM + "DSC_0247.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.07))),                   # with more than two decades of experience (cuir, ronce de bois)
    (cut(31),    photo(AUH + "DSC_0390.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.06), x=X)),            # Over the years, Mustafa and his team
    (cut(38),    photo(AUH + "DSC_0412.JPG", (0.5, 0.45, 1.02))),                                   # have worked on high-profile projects
    (t(43) - 0.05, photo(FL + "DSC_0031 2.JPG", (0.5, 0.56, 1.2), (0.52, 0.56, 1.27))),             # across the UAE and the region
    (cut(49),    reel(K24, 16.05, (15.97, 18.70))),                                                  # including government, corporate
    (t(52) - 0.05, frame(DM + "IMG_0126.PNG")),                                                       # and luxury residential spaces
    (cut(56),    photo(AM + "DSC_0243.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06), x=X)),               # Their portfolio includes projects such as (DSC_0183 : livres à l'effigie des dirigeants -> écartée)
    (cut(62),    reel(K18, 3.65, (3.60, 6.90))),                                                     # [carton] Prime Minister's Office, Dubai
    (t(68) + 0.05, reel(K25, 0.0, (0.0, 1.47))),                                                       # government institutions
    (t(70) - 0.1, frame(DM + "IMG_0130.JPG")),                                                        # luxury residences
    (cut(72),    reel(K12, 7.2, (6.57, 14.20), look="render")),                                      # and high-end hospitality spaces
    (cut(76),    photo(AM + "DSC_0079.JPG", (0.355, 0.5, 1.3), (0.355, 0.52, 1.38), x=X)),          # Mustafa himself trained at the (recadré : livres « Zayed » à droite hors cadre)
    (t(81) - 0.1, photo(AM + "DSC_0087.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06))),                   # [carton] Istituto … di Venezia
    (cut(87),    photo(CHQ + "DSC_0511 2.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.06))),               # with early experience alongside
    (t(92) - 0.05, photo(CHQ + "DSC_0526 2.JPG", (0.5, 0.5, 1.0), (0.48, 0.5, 1.07))),              # internationally recognised names
    (cut(94),    photo(CHQ + "DSC_0532 2.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06))),                 # [carton] Zaha Hadid Architects / Philippe Starck
    (cut(101),   photo(AM + "DSC_0113.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.07), x=X)),             # Today, after more than twenty years of experience
    (cut(109),   photo(AM + "DSC_0193.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.08))),                   # he is opening just [carton] three slots …
    (cut(123),   photo(AM + "DSC_0075.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.06), x=X)),               # [carton] This is not for everyone.
    (cut(128),   photo(AUH + "DSC_0427.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.06), x=X)),            # The objective is to work closely
    (cut(134),   photo(AUH + "DSC_0408.JPG", (0.5, 0.45, 1.02))),                                   # with a limited number of clients who are looking to create something
    (t(146) - 0.2, reel(K03, 6.9, (6.88, 8.36))),                                                     # (something) truly exceptional
    (cut(148),   frame(DM + "IMG_0121.JPG")),                                                         # whether that's a luxury villa, residence,
    (t(154) + 0.15, reel(K24, 32.64, (32.62, 35.0))),                                                 # (residence,) or high-end interior project — trois arches
    (cut(158),   photo(AUH + "DSC_0405.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.06))),            # If you're planning a project in the UAE
    (cut(166),   photo(AM + "DSC_0134.JPG", (0.5, 0.42, 1.0), (0.5, 0.42, 1.07))),                  # and want to see whether it could be a fit for
    (cut(177),   photo(AM + "DSC_0099.JPG", (0.5, 0.45, 1.0), (0.5, 0.45, 1.06))),                  # Mustafa and the Kart Group team…
    (cut(183),   photo(AM + "DSC_0200.JPG", (0.5, 0.5, 1.0), (0.5, 0.5, 1.07), x=0.8)),             # [fin] Apply below to see if you qualify.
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
