#!/usr/bin/env python3
"""Pub 22 — IMMOBILIER, script 2 « Éducatif » (rushes 0030 + 0028, bureau de jour). FACE / PARTAGÉ / CARTE comme les autres. Fil :
   9 mois qui défilent, les agences comparées (la 1re contactée remporte le mandat), « trois choses comptent » : le message (publicité),
   le ciblage (plan de ville + zone), le formulaire (projet + accord), « on s'occupe de tout » -> 3 étapes obtenues, la publicité de
   l'agence visible au bon moment (pas après), bouton EN SAVOIR PLUS, appel de Rayan."""
import os, sys, shutil, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B
import blocks_webi as WB

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t, te = c.t, c.te
c.sfx_duck_db = 4
os.makedirs(f"{AD}/assets", exist_ok=True)
shutil.copyfile(f"{ROOT}/kit/img/signe-white.png", f"{AD}/assets/signe-white.png")
E = json.load(open(f"{AD}/edl.json"))
BND = [0]
for s in E["segments"]: BND.append(BND[-1] + s["frames"])
def _k(i): f = round(t(i) * 30) + 1; return max(j for j in range(len(BND) - 1) if BND[j] <= f)
deb = lambda i: f2t(BND[_k(i)])
fin = lambda i: f2t(BND[_k(i) + 1])
CAP, SY = 1160, 770
RED, GREEN, BLUE = WB.RED, WB.GREEN, "#0A84FF"
def couleur(layer, i, col): (layer.add if hasattr(layer, "extra_html") else c.add)("", f'tl.set(\'[id$="w{i}"]\',{{color:"{col}"}},0);')

# ════════ 0:00 FACE — « Agent immobilier, »  puis PARTAGÉ — « un propriétaire réfléchit environ 9 mois avant de vendre son bien. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 7, layout=[("b", 0, 1), ("s", 2, 5), ("b", 6, 7)], size=130, small=48, y=CAP)       # AGENT IMMOBILIER, / UN PROPRIÉTAIRE RÉFLÉCHIT ENVIRON / 9 MOIS
c.punch(t(1), 1.06)
# v2 (19/11) : plus d'écran partagé -> face + icônes à côté du visage ; cartes plein écran espacées pour les schémas.
c.emph(8, 12, layout=[("s", 8, 10), ("b", 11, 12)], size=120, small=50, y=CAP)                # AVANT DE VENDRE / SON BIEN.
B.icon(c, c.cam, "calendar", 915, 640, 110, t(2), t(8) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "house", 915, 640, 110, t(8) - 0.04, fin(12), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(6), 1.05)

# ════════ CARTE — « Et pendant ce temps, il compare les agences. Et celui qui décroche le mandat, c'est souvent celui qui le contacte en
#          premier. »
with c.card(BND[_k(13)], BND[_k(34) + 1]) as k:
    k.emph(13, 20, layout=[("s", 13, 16), ("b", 17, 20)], size=100, small=48, y=1150)         # ET PENDANT CE TEMPS, / IL COMPARE LES AGENCES.
    k.emph(21, 26, layout=[("s", 21, 24), ("b", 25, 26)], size=116, small=50, y=1150)         # ET CELUI QUI DÉCROCHE / LE MANDAT,
    k.emph(27, 34, layout=[("s", 27, 32), ("b", 33, 34)], size=130, small=46, y=1150)         # C'EST SOUVENT CELUI QUI LE CONTACTE / EN PREMIER.
    WB.agency_compare(c, k, k.t0 + 0.12, t(33) - 0.05, k.t1, n=4, cy=620, pick_label="1ER CONTACT · MANDAT")
c.sfx("riser_short", f2t(BND[_k(13)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(13)])); c.sfx("bass", f2t(BND[_k(13)]), -4)

# ════════ FACE — « Et pour être cette agence-là, trois choses comptent. »
c.sfx("whoosh", deb(35), -2)
c.emph(35, 39, layout=[("s", 35, 39)], size=80, small=60, y=CAP)                                 # ET POUR ÊTRE CETTE AGENCE-LÀ,
c.emph(40, 42, layout=[("b", 40, 42)], size=130, y=CAP)                                          # TROIS CHOSES COMPTENT.
B.icon(c, c.cam, "target", 915, 640, 110, t(35), fin(42), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(40), 1.06)

# ════════ CARTE B — « Un message qui parle de ses situations, son quartier, son projet. Un ciblage précis sur votre zone. Un formulaire
#          qui qualifie son projet et qui recueille son accord. »  (une image par chose)
with c.card(BND[_k(43)], BND[_k(70) + 1]) as k:
    k.emph(43, 49, layout=[("s", 43, 46), ("b", 47, 49)], size=104, small=48, y=1150)           # UN MESSAGE QUI PARLE / DE SES SITUATIONS,
    k.emph(50, 53, layout=[("s", 50, 51), ("b", 52, 53)], size=120, small=50, y=1150)           # SON QUARTIER, / SON PROJET.
    k.emph(54, 59, layout=[("s", 54, 56), ("b", 57, 59)], size=120, small=50, y=1150)           # UN CIBLAGE PRÉCIS / SUR VOTRE ZONE.
    k.emph(60, 70, layout=[("s", 60, 62), ("b", 63, 65), ("s", 66, 70)], size=104, small=44, y=1140)   # … / QUALIFIE SON PROJET / ET QUI RECUEILLE SON ACCORD.
    WB.notif_stack(c, k, [(t(43), "Votre agence", "Un message sur son quartier, son projet", "bubble", BLUE)], t(54) - 0.05, top=440)
    WB.tags(c, k, [(t(50), "pin", "Son quartier"), (t(52), "house", "Son projet")], t(54) - 0.05, y=650)
    WB.zone_map(c, k, t(54), t(60) - 0.05, cy=560, w=800, h=320, t_pins=[t(56), t(57), t(58)])
    WB.apply_card(c, k, t(60), t(68), None, fin(70), cy=580, title="Projet de vente", sub="Formulaire · votre agence",
                  fields=(("Son projet", "Vendre ma maison"), ("Son accord", "✓ J'accepte d'être rappelé")), button="ÊTRE RAPPELÉ")

c.sfx("riser_short", f2t(BND[_k(43)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(43)])); c.sfx("bass", f2t(BND[_k(43)]), -4)

# ════════ FACE — « C'est exactement ce système que l'on met en place dans votre agence. »
c.sfx("cutzoom", deb(71))
c.emph(71, 74, layout=[("s", 71, 73), ("b", 74, 74)], size=130, small=52, y=CAP)                # C'EST EXACTEMENT CE / SYSTÈME
c.emph(75, 82, layout=[("s", 75, 79), ("b", 80, 82)], size=116, small=50, y=CAP)                # QUE L'ON MET EN PLACE / DANS VOTRE AGENCE.
B.icon(c, c.cam, "gear", 915, 640, 110, t(72), fin(82), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(74), 1.05)

# ════════ FACE — « On s'occupe littéralement de tout, et vous obtenez trois choses : une source régulière de propriétaires dans votre
#          ville, des rendez-vous directement dans votre agenda, et des contacts exclusifs, jamais partagés. »
c.sfx("cutzoom", deb(83))
c.emph(83, 87, layout=[("s", 83, 84), ("b", 85, 87)], size=104, small=50, y=CAP)               # ON S'OCCUPE / LITTÉRALEMENT DE TOUT,
c.emph(88, 92, layout=[("s", 88, 90), ("b", 91, 92)], size=120, small=50, y=CAP)               # ET VOUS OBTENEZ / TROIS CHOSES :
c.emph(93, 100, layout=[("s", 93, 96), ("b", 97, 97), ("s", 98, 100)], size=110, small=46, y=CAP)   # … / PROPRIÉTAIRES / DANS VOTRE VILLE,
c.emph(101, 106, layout=[("s", 101, 105), ("b", 106, 106)], size=120, small=44, y=CAP)         # DES RENDEZ-VOUS DIRECTEMENT DANS VOTRE / AGENDA,
c.emph(107, 112, layout=[("s", 107, 108), ("b", 109, 110), ("s", 111, 112)], size=110, small=48, y=CAP)   # ET DES / CONTACTS EXCLUSIFS, / JAMAIS PARTAGÉS.
B.icon(c, c.cam, "check", 915, 640, 110, deb(83) + 0.1, t(93) - 0.06, draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "house", 915, 640, 110, t(93) - 0.04, t(101) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "calendar", 915, 640, 110, t(101) - 0.04, t(107) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "lock", 915, 640, 110, t(107) - 0.04, fin(112), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(109), 1.05)

# ════════ CARTE — « En d'autres termes, votre agence devient visible auprès des propriétaires au moment où ils réfléchissent à vendre,
#          pas après. »
with c.card(BND[_k(113)], BND[_k(131) + 1]) as k:
    k.emph(113, 115, layout=[("s", 113, 115)], size=80, small=60, y=1150)                     # EN D'AUTRES TERMES,
    k.emph(116, 122, layout=[("s", 116, 118), ("b", 119, 119), ("s", 120, 122)], size=130, small=48, y=1150)   # … / VISIBLE / AUPRÈS DES PROPRIÉTAIRES
    k.emph(123, 129, layout=[("s", 123, 126), ("b", 127, 129)], size=104, small=50, y=1150)   # AU MOMENT OÙ ILS / RÉFLÉCHISSENT À VENDRE,
    k.emph(130, 131, layout=[("b", 130, 131)], size=140, y=1150)                               # PAS APRÈS.
    WB.notif_stack(c, k, [(t(116), "Votre agence", "Sponsorisé · vue dans votre ville", "megaphone", BLUE),
                          (t(120), "Propriétaire", "Réfléchit à vendre", "house", GREEN)], k.t1, top=440, step=150)
    WB.pill(c, k, t(127), k.t1, "Au bon moment", y=800, color=GREEN, icon_name="check")
    WB.pill(c, k, t(130), k.t1, "Pas après", y=890, color=RED, icon_name="x")
c.sfx("riser_short", f2t(BND[_k(113)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(113)])); c.sfx("bass", f2t(BND[_k(113)]), -4)

# ════════ FACE — « Cliquez sur « En savoir plus » si vous voulez devenir le premier agent que les propriétaires de votre ville contactent. »
c.sfx("whoosh", deb(132), -2)
c.cam.hide_captions(deb(132), t(137) - 0.04)
c.emph(132, 133, layout=[("s", 132, 133)], size=80, small=60, y=1040, start=deb(132), until=t(137) - 0.04)   # CLIQUEZ SUR
B.cta_button(c, deb(132) + 0.02, t(135) + 0.1, t(137) - 0.04, y=1160, label="EN SAVOIR PLUS")
c.emph(137, 143, layout=[("s", 137, 140), ("b", 141, 143)], size=120, small=52, y=CAP)          # SI VOUS VOULEZ DEVENIR / LE PREMIER AGENT
c.emph(144, 150, layout=[("s", 144, 149), ("b", 150, 150)], size=124, small=46, y=CAP)          # QUE LES PROPRIÉTAIRES DE VOTRE VILLE / CONTACTENT.
c.punch(t(142), 1.05)

# ════════ FACE — FIN : « Je vous appelle personnellement pour voir comment mettre en place ce système dans votre agence. »
c.sfx("cutzoom", deb(151))
c.emph(151, 154, layout=[("s", 151, 153), ("b", 154, 154)], size=116, small=50, y=CAP)         # JE VOUS APPELLE / PERSONNELLEMENT
c.emph(155, 165, layout=[("s", 155, 157), ("s", 158, 162), ("b", 163, 165)], size=104, small=44, y=CAP, until=c.dur)   # … / DANS VOTRE AGENCE.
B.icon(c, c.cam, "phoneup", 915, 640, 110, deb(151) + 0.1, c.dur + 0.5, draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(154), 1.05)

# ════════ couche de bruitages discrets
for i in (1, 7, 12, 20, 26, 34, 42, 49, 53, 59, 65, 74, 82, 87, 92, 97, 106, 110, 119, 129, 131, 143, 150, 154, 165):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Et pour être cette agence-là, trois choses comptent »)
c.voiles_auto(logo_fin="assets/signe-white.png")                 # v3 (19/11) : flou foncé sur chaque regard hors caméra (plus d'image figée)
c.snap_cuts()                                                     # v2 : snap zoom sur chaque coupe visible
c.cam_moves(intro=1.18)
DROP = t(35)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
