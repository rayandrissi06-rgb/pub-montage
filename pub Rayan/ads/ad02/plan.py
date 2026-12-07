#!/usr/bin/env python3
"""Pub 02 — Variante 2 « Constructeur de maisons, combien de chantiers signez-vous chaque mois ? »
   Rushes : 0084/0085 (couloir), 0082 (porche, CTA). « Même méthode » retiré à la demande (trop court).
   Même méthode que la pub 01 : chaque phrase illustrée, punch zooms, bruitages Epidemic, plusieurs musiques.
   t(i) = début du mot i de words.json (s), f2t(n) = image n du montage."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
for f in ("tt-construction.png", "tt-construction-t.png"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — « Si vous êtes constructeur de maison… »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 5, big=3, y=1240)                                   # SI VOUS ÊTES / CONSTRUCTEUR DE MAISON
c.sfx("swoosh", t(3) + 0.03)
B.blueprint_house(c, c.cam, t(3) - 0.08, t(8), cy=930, w=430)  # la maison se dessine en plan d'architecte
c.sfx("cutzoom", f2t(40))
c.norm(6, 11, y=1240)                                         # J'AI UNE QUESTION À VOUS POSER
B.icon(c, c.cam, "bubble", 540, 960, 150, t(6) - 0.02, f2t(84), hard_out=True, sfx=("pop", 0))

# ───────────── 0:02.8 LA QUESTION — « Combien de chantiers signez-vous chaque mois ? »
c.sfx("cutzoom", f2t(84))
c.emph(12, 17, layout=[("s", 12, 14), ("b", 15, 15), ("s", 16, 17)], size=104, underline=True, y=1235)
#                                                               COMBIEN DE CHANTIERS / SIGNEZ-VOUS / CHAQUE MOIS ?
c.punch(t(12), 1.08)
B.signature(c, c.cam, t(15) - 0.05, f2t(145), cy=985, w=380)    # une signature s'écrit (« signez »)

# ───────────── 0:04.8 CARTE 1 — « la réponse varie d'un mois à l'autre » : barres qui montent et descendent
with c.card(145, 276) as k:                                   # déborde de 10 images sur « Et c'est… » : « L'AUTRE » reste lisible
    k.emph(18, 24, big=21, y=330)                             # POUR LA PLUPART / DES ENTREPRISES DU BÂTIMENT
    k.emph(25, 31, big=28, y=330)                             # LA RÉPONSE VARIE / D'UN MOIS À L'AUTRE
    B.bar_chart(c, k, k.t0 + 0.15, t(27) + 0.05, ["JAN", "FÉV", "MAR", "AVR", "MAI", "JUIN"],
                [0.62, 0.22, 0.92, 0.30, 0.12, 0.76], low=(1, 4), y_base=1420, h_max=560)
c.sfx("riser_short", f2t(145) - 0.02); c.sfx("whoosh", f2t(145)); c.sfx("shutter", f2t(145) + 0.01); c.sfx("bass", f2t(145), -4)
c.sfx("whoosh", f2t(276))

# ───────────── 0:08.9 « Et c'est exactement ça le vrai problème »
c.emph(32, 38, layout=[("s", 32, 35), ("b", 36, 38)], size=104, y=1235)   # ET C'EST EXACTEMENT ÇA / LE VRAI PROBLÈME
B.icon(c, c.cam, "warning", 540, 975, 160, t(35), f2t(340), color="#FF3B3B", hard_out=True, sfx=("hit", -2), sw=2.2)
c.punch(t(37), 1.10, sfx=False); B.shake(c, t(37), 12); c.sfx("bass", t(37))

# ───────────── 0:11.3 CARTE 2 — le système remplit l'agenda
with c.card(340, 476) as k:
    k.emph(39, 47, layout=[("s", 39, 44), ("b", 45, 45), ("s", 46, 47)], size=124, underline=True, y=400)   # NOUS AVONS MIS EN PLACE UN / SYSTÈME / QUI APPORTE
    k.emph(48, 56, layout=[("s", 48, 50), ("b", 51, 53), ("s", 54, 55), ("b", 56, 56)], size=96, y=400)
    #                                                           DIRECTEMENT DES DEMANDES / DE CONSTRUCTION NEUVE / DANS VOTRE / AGENDA
    B.agenda(c, k, t(46) - 0.15, [(t(48), 0, 0, "Maison<br/>neuve"), (t(48) + 0.3, 2, 1, "Maison<br/>neuve"),
                                  (t(50), 4, 0, "Maison<br/>neuve"), (t(52), 1, 2, "Maison<br/>neuve"),
                                  (t(54) - 0.05, 3, 1, "Maison<br/>neuve")], top=830)   # dernière demande ≥ 0,6 s avant la fin de la carte
c.sfx("riser_short", f2t(340) - 0.02); c.sfx("whoosh", f2t(340)); c.sfx("shutter", f2t(340) + 0.01); c.sfx("bass", t(45), -3)
c.sfx("whoosh", f2t(476))

# ───────────── 0:15.9 T&T CONSTRUCTION — logo, puis carte 3 (liste), puis les 400 €
c.cam.hide_captions(t(57), f2t(508))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(57) + 0.05, f2t(508), y=1150, width=250, ratio=1.182, hard_out=True)
c.punch(t(58), 1.06, sfx=False)
with c.card(508, 680) as k:
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=335, width=190, ratio=1.182, hard_out=True, sfx=None)
    B.bullet_list(c, k, header=(60, 62, 560),
                  items=[(63, 69, 720, [66]),                 # 5 DEMANDES DE CONSTRUCTION / DE MAISON NEUVE
                         (71, 75, 905, [74]),                 # 8 DEMANDES DE RÉNOVATION / COMPLÈTE
                         (76, 81, 1090, [79])])               # EN MOINS D'UN MOIS / DE CAMPAGNE
c.sfx("riser_short", f2t(508) - 0.02); c.sfx("whoosh", f2t(508)); c.sfx("shutter", f2t(508) + 0.01); c.sfx("bass", f2t(508), -4)
c.sfx("notif", t(63), -3); c.sfx("notif", t(71), -3)
c.sfx("whoosh", f2t(680), -2)
c.emph(82, 89, layout=[("s", 82, 83), ("b", 84, 85), ("s", 86, 89)], size=118, small=44, underline=True, y=1265,
       until=f2t(761), count={84: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("impact", t(84), -3); c.sfx("money", t(85)); c.sfx("money", t(85) + 0.35, -4)
c.punch(t(84), 1.10, sfx=False); B.shake(c, t(84), 14); c.flash(t(84), 0.3, 0.22)
for k in range(8): c.sfx("tick", t(84) + 0.45 * (k / 8) ** 1.6, -k * 0.6)

# ───────────── 0:25.4 CARTE 4 — New Home : +1 000 000 € (le drop de la musique tombe sur « million »)
with c.card(761, 872) as k:
    B.location_pin(c, k, t(95) - 0.05, k.t1, 540, 300, "Côte d'Azur")
    k.emph(90, 99, layout=[("s", 90, 92), ("b", 93, 96), ("s", 97, 99)], size=92, y=620, until=t(100))   # CHEZ NEW HOME, / SUR LA CÔTE D'AZUR / NOUS AVONS GÉNÉRÉ
    B.big_counter(c, k, t(100) - 0.05, 0.85, 1000000, y=880, size=150, prefix="+", suffix=" €",
                  sub="de demandes de projets", sub_t=t(103))
    B.money_rain(c, k, t(102), k.t1, n=12, seed=11)
c.sfx("whoosh", f2t(761)); c.sfx("shutter", f2t(761) + 0.01)
c.sfx("riser", t(102)); c.sfx("impact", t(102)); c.sfx("money", t(103)); B.shake(c, t(102), 16); c.flash(t(102), 0.3, 0.25)

# ───────────── 0:29.1 APPEL À L'ACTION (porche) — directement après la carte New Home
c.flash(f2t(872), 0.5, 0.28); c.sfx("whoosh", f2t(872), -2); c.sfx("shutter", f2t(872) + 0.01)
c.cam.hide_captions(f2t(872), t(113))
B.cta_button(c, t(108), t(111) + 0.1, t(113))
c.sfx("cutzoom", f2t(924))
c.norm(113, 116)                                              # ET ON REGARDE ENSEMBLE
c.emph(117, 122, layout=[("b", 117, 118), ("s", 119, 122)], size=110, until=c.dur)   # QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(118), 1.06)

# ───────────── couche de bruitages discrets
for i in (6, 113): c.sfx("textpop", t(i))
for i in (3, 15, 21, 28, 36, 51, 56, 117): c.sfx("swoosh", t(i) + 0.03, -3)
c.sfx("swoosh", t(60), -4)                                    # « ON A APPORTÉ »
c.sfx("pop", t(108) - 0.05, -2); c.sfx("bass", c.dur - 0.45, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (drop sur « million »)
c.cam_moves(intro=1.2)
DROP = t(102)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(122) + 0.3, c.dur, 4)]
VERSIONS = {
    "A_stuckinmyhead": dict(track=M("ES_Stuck in My Head (Instrumental) - Bankston.mp3"), start=60.15 - DROP, under_voice_db=10, boost=END),
    "B_allonthefloor": dict(track=M("ES_All on the Floor (Instrumental) - Nyck Caution.mp3"), start=67.37 - DROP, under_voice_db=8, boost=END),
    "C_awkwardsilence": dict(track=M("ES_Awkward Silence - TAGE.mp3"), start=104.02 - DROP, under_voice_db=11,
                             breaks=[(DROP - 1.0, DROP)], boost=END),
    "D_sportsrocker": dict(track=M("ES_Sports Rocker - Taelimb.wav"), start=43.04 - DROP, under_voice_db=10, boost=END),
}
c.music = VERSIONS["A_stuckinmyhead"]
c.build()
c.mix_versions(VERSIONS)
