#!/usr/bin/env python3
"""Pub 07 — « On est actuellement sur un chantier qu'on a généré pour un de nos partenaires… » (le gros chantier, façon vlog).
   Tournée devant la maison de Roquefort-les-Pins, t-shirt gris (rush 0080) : on est sur place, plan de coupe de l'intérieur à refaire,
   le système, ce qu'il apporte chaque mois, « exactement comme notre partenaire ici ». Le bouton final est en voix off (prise du porche)
   sur un carton de fin : aucune prise « Cliquez sur En savoir plus » n'a été tournée dans cette tenue.
   Fil rouge visuel : le lieu (pastille « sur le chantier », mini-carte de France, viseur, épingle).
   t(i) = début du mot i de words.json (s), f2t(n) = image n du montage."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
c.sfx_duck_db = 4                                             # la voix d'abord : bruitages atténués sous la parole
shutil.copyfile(f"{ROOT}/kit/img/chantier-interieur.jpg", f"{AD}/assets/chantier-interieur.jpg")

# ───────────── 0:00 ACCROCHE — on est sur place, sur un chantier généré pour un partenaire
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
B.live_badge(c, c.cam, 0.14, f2t(87), "Sur le chantier", y=236)
c.emph(0, 8, layout=[("s", 0, 4), ("b", 5, 5), ("s", 6, 8)], size=134, small=46, y=1250)   # ON EST ACTUELLEMENT SUR UN / CHANTIER / QU'ON A GÉNÉRÉ
c.punch(t(5), 1.07)
c.sfx("cutzoom", f2t(38))
c.emph(9, 13, layout=[("s", 9, 12), ("b", 13, 13)], size=116, y=1250)                    # POUR UN DE NOS / PARTENAIRES
c.punch(t(13), 1.06)
# plan large : la carte situe le chantier
c.flash(f2t(87), 0.45, 0.26); c.sfx("whoosh", f2t(87), -2)
c.emph(14, 17, layout=[("s", 14, 15), ("b", 16, 17)], size=120, y=1400, start=f2t(87))   # SUR LA / CÔTE D'AZUR
c.emph(18, 22, layout=[("s", 18, 21), ("b", 22, 22)], size=104, y=1400)                  # ON EST ACTUELLEMENT À / ROQUEFORT-LES-PINS
B.france_map(c, c.cam, f2t(87) + 0.02, f2t(154), top=118, label="Côte d'Azur", sub="Roquefort-les-Pins", t_sub=t(20), t_pin=t(16) - 0.14)

# ───────────── 0:05.1 PLAN DE COUPE — l'intérieur : plus de 100 m², tout à refaire
c.flash(f2t(154), 0.4, 0.24); c.sfx("whoosh", f2t(154), -2); c.sfx("shutter", f2t(154) + 0.01)
c.emph(23, 30, layout=[("s", 23, 26), ("b", 27, 30)], size=124, y=1150, count={29: (0, 100, 0.4)})   # C'EST UNE MAISON DE / PLUS DE 100 M²
B.dimension(c, c.cam, t(27) - 0.08, t(34) - 0.02, y=985, w=780)
for j in range(5): c.sfx("tick", t(29) + 0.4 * (j / 5) ** 1.6, -j * 0.6)
c.emph(31, 36, layout=[("s", 31, 33), ("b", 34, 36)], size=124, y=1150)                  # IL Y A / TOUT À REFAIRE
B.icon_row(c, c.cam, "wrench", 3, 965, 118, t(31) - 0.05, 0.05, f2t(250), hard_out=True)
c.punch(t(34), 1.06, sfx=False); c.sfx("bass", t(34), -3); B.shake(c, t(36), 9)

# ───────────── 0:08.1 « J'ai un système que j'installe directement dans votre entreprise… »
# (« Si vous aussi vous voulez des projets comme ça » retiré : Rayan le dit en regardant l'équipe, pas la caméra)
c.sfx("cutzoom", f2t(250))   # le plan de coupe déborde de 8 images sur « J'ai… » (raccord en J) : les clés restent lisibles
c.emph(37, 41, layout=[("b", 37, 39), ("s", 40, 41)], size=118, y=1255)                  # J'AI UN SYSTÈME / QUE J'INSTALLE
B.gear_install(c, c.cam, t(39) - 0.02, t(42) - 0.02, f2t(323), y=252, s=0.85)   # au-dessus de la tête, sur le fond sombre
c.sfx("cutzoom", f2t(280))
c.emph(42, 45, layout=[("s", 42, 43), ("b", 44, 45)], size=110, y=1255)                  # DIRECTEMENT DANS / VOTRE ENTREPRISE
c.punch(t(44), 1.06)
# plan large : la maison dans le viseur
c.flash(f2t(323), 0.45, 0.26); c.sfx("whoosh", f2t(323), -2)
c.emph(46, 56, layout=[("s", 46, 49), ("b", 50, 52), ("s", 53, 55), ("b", 56, 56)], size=108, y=1400)
#                                                               ET QUI A MÊME / PERMIS DE GÉNÉRER / CE GENRE DE / CHANTIER
B.focus_frame(c, c.cam, t(50) - 0.06, f2t(395), x=110, y=190, w=860, h=950, label="Chantier généré")

# ───────────── 0:13.2 CE QUE LE SYSTÈME APPORTE — carte : les demandes de devis qui s'accumulent, chaque mois
c.sfx("cutzoom", f2t(395))
c.norm(57, 59)                                                # AVEC CE SYSTÈME
with c.card(423, 497) as k:
    k.emph(60, 66, layout=[("s", 60, 62), ("b", 63, 63), ("b", 64, 64), ("b", 65, 66)], size=106, small=50, y=470, until=k.t1)
    #                                                           VOUS ALLEZ RECEVOIR / PLUSIEURS / DEMANDES / DE DEVIS
    B.inbox_badge(c, k, k.t0 + 0.06, t(63), t(66) + 0.2, n=6, y=1000, size=350, footer=(67, 68, 1350, "calendar"))   # … CHAQUE MOIS
c.sfx("riser_short", f2t(423) - 0.02); c.sfx("whoosh", f2t(423)); c.sfx("shutter", f2t(423) + 0.01); c.sfx("bass", f2t(423), -4)
c.sfx("whoosh", f2t(497), -2)
# rénovation complète OU construction de maison : deux tuiles qui tiennent lieu de sous-titre
c.cam.hide_captions(t(69), f2t(562))
B.choice_tiles(c, c.cam, f2t(562), [(f2t(497) + 0.02, "wrench", "Rénovation", "complète"), (t(77) - 0.04, "house", "Construction", "de maison")],
               y=1190, w=468, gap=28, t_mid=t(74))
c.punch(t(77), 1.06)
# plan large : « exactement comme notre partenaire ici »
c.flash(f2t(562), 0.4, 0.24); c.sfx("whoosh", f2t(562), -2)
c.emph(80, 88, layout=[("s", 80, 81), ("b", 82, 83), ("s", 84, 86), ("b", 87, 88)], size=106, y=1400, until=f2t(645) + 0.15, across=True)
#                                                               EXACTEMENT COMME / NOTRE PARTENAIRE / ICI SUR LA / CÔTE D'AZUR
B.location_pin(c, c.cam, t(82) - 0.05, f2t(645), 540, 348, "Roquefort-les-Pins", "maison de + 100 m²")

# ───────────── 0:21.5 APPEL À L'ACTION — Rayan au porche (autre tenue : c'est la seule prise du bouton) ; le chantier en rappel en haut
c.flash(f2t(645), 0.5, 0.28); c.sfx("whoosh", f2t(645), -2); c.sfx("shutter", f2t(645) + 0.01)
B.photo_card(c, c.cam, "assets/chantier-interieur.jpg", f2t(645) + 0.1, c.dur + 0.4, 540, 300, 440, 252, rot=-3)
c.cam.hide_captions(f2t(645) + 0.15, t(94))   # « CÔTE D'AZUR » reste 0,15 s sur le plan suivant
B.cta_button(c, t(89) - 0.04, t(93) + 0.12, t(94))
c.sfx("cutzoom", f2t(683))
c.emph(94, 103, layout=[("s", 94, 97), ("b", 98, 99), ("s", 100, 103)], size=118, y=1255, until=c.dur)
#                                                               ET ON REGARDE ENSEMBLE / QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(98), 1.07)
c.sfx("pop", t(89) - 0.05, -2)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(57))
for i in (5, 13, 16, 22, 27, 34, 39, 44, 50, 56, 63, 82, 87, 98): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot en italique
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « j'ai un système »)
c.cam_moves(intro=1.2)
DROP = t(39)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(103) + 0.4, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous), piano / beat doux ; la rythmique entre sur « système »
VERSIONS = {
    "A_oneforyamada": dict(track=M("ES_One for Yamada - baegel.mp3"), start=55.10 - DROP, under_voice_db=12.0, boost=END),
    "B_icedtea": dict(track=M("ES_Iced Tea - Guustavv.mp3"), start=32.40 - DROP, under_voice_db=14.0, breaks=[(DROP - 1.0, DROP)], boost=END),
    "C_featherslice": dict(track=M("ES_Feather Slice - G Mills.mp3"), start=91.45 - DROP, under_voice_db=13.5, boost=END),
}
c.music = VERSIONS["A_oneforyamada"]
c.build()
c.mix_versions(VERSIONS)
