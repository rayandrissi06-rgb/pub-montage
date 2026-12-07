#!/usr/bin/env python3
"""Pub 03 — Variante 3 « filtre direct 500 000 € » (entreprises du BTP).
   L'accroche du script (« si vous faites plus de 500 000 € de CA… ») n'a pas été tournée : elle est portée par une étiquette
   en haut de l'écran, sur l'accroche BTP du rush 0082. Suite : dehors devant le chantier (0096, 0093), preuves, bouton.
   v2 : chaque texte important reste lisible (pages regroupées, cartes décalées), plus de ronds parasites.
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

# ───────────── 0:00 ACCROCHE (porche) — « C'est quand même fou que quasiment tous les entrepreneurs du BTP… »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
B.tag_pill(c, c.cam, 0.2, f2t(137), "BTP · + 500 000 € de CA / an", sub="Cette vidéo est pour vous", y=292, icon_name="helmet")
c.emph(0, 6, layout=[("s", 0, 2), ("b", 3, 3), ("s", 4, 6)], size=124, y=1240)        # C'EST QUAND MÊME / FOU / QUE QUASIMENT TOUS
c.punch(t(3), 1.07)
c.emph(7, 12, layout=[("b", 7, 8), ("b", 9, 10), ("s", 11, 12)], size=92, y=1240)     # LES ENTREPRENEURS / DU BTP / PENSENT QUE
B.icon(c, c.cam, "helmet", 540, 965, 150, t(8) - 0.04, t(13) - 0.06, sfx=("pop", -1))
c.sfx("cutzoom", f2t(76))
B.cross_badge(c, c.cam, t(13) - 0.04, t(17) + 0.02, f2t(137), "Meta Ads", cy=1010)   # la pastille tient lieu de sous-titre pour « Meta Ads », puis croix rouge
c.emph(15, 18, layout=[("s", 15, 16), ("b", 17, 18)], size=96, y=1255)               # ÇA NE / FONCTIONNE PAS
# plan large : on voit le chantier
c.flash(f2t(137), 0.45, 0.26); c.sfx("whoosh", f2t(137), -2); c.sfx("shutter", f2t(137) + 0.01)
c.emph(19, 29, layout=[("s", 19, 20), ("s", 21, 25), ("b", 26, 29)], size=92, underline=True, y=1385)
#                                                               ALORS QU'AUJOURD'HUI / ÇA A PERMIS DE GÉNÉRER / CE GENRE DE CHANTIER
B.location_pin(c, c.cam, t(21) - 0.05, f2t(209), 540, 440, "Roquefort-les-Pins", "Côte d'Azur")
c.punch(t(26), 1.06)

# ───────────── 0:07 LE PROBLÈME (dehors) — bouche à oreille, les creux
c.flash(f2t(209), 0.5, 0.28); c.sfx("whoosh", f2t(209), -2); c.sfx("shutter", f2t(209) + 0.01)
c.emph(30, 34, layout=[("s", 30, 30), ("b", 31, 34)], size=84, y=1240, until=f2t(267))  # AUJOURD'HUI / LA PLUPART DES ENTREPRISES
with c.card(267, 327) as k:   # déborde de 8 images sur la phrase suivante : « LES CREUX » reste lisible
    k.emph(35, 43, layout=[("s", 35, 36), ("b", 37, 39), ("s", 40, 41), ("b", 42, 43)], size=116, y=440)
    #                                                           DÉPENDENT DU / BOUCHE À OREILLE / ET SUBISSENT / LES CREUX
    B.word_of_mouth(c, k, k.t0 + 0.12, k.t1, y=810)
    B.dip_curve(c, k, t(39), t(41) - 0.1, k.t1, y=1180, w=800, h=340, step=0.12)                       # la courbe plonge : les creux en rouge
c.sfx("riser_short", f2t(267) - 0.02); c.sfx("whoosh", f2t(267)); c.sfx("shutter", f2t(267) + 0.01); c.sfx("bass", f2t(267), -4)
c.sfx("whoosh", f2t(327))

# ───────────── 0:10.6 LE SYSTÈME
c.emph(44, 53, layout=[("s", 44, 45), ("b", 46, 48), ("s", 49, 53)], size=100, underline=True, y=1235)
#                                                               ON INSTALLE / LE MÊME SYSTÈME / QUI A PERMIS DE GÉNÉRER
B.flow(c, c.cam, t(46) - 0.02, 0.16, f2t(377), ["Pub", "Demandes", "Chantiers"], y=985)
c.punch(t(48), 1.09, sfx=False); c.sfx("bass", t(48)); B.shake(c, t(48), 9)
# plan large : le chantier derrière lui
c.flash(f2t(377), 0.35, 0.22); c.sfx("whoosh", f2t(377), -3)
c.emph(54, 58, layout=[("b", 54, 55), ("s", 56, 58)], size=116, small=52, y=1440)     # CE CHANTIER / DANS VOTRE ENTREPRISE
B.location_pin(c, c.cam, f2t(377) + 0.03, f2t(424), 540, 560, "Chantier généré", "grâce au système")

# ───────────── 0:14.1 « Et puis pas besoin de croire sur parole »
c.sfx("cutzoom", f2t(424))
c.norm(59, 62)                                                # ET PUIS PAS BESOIN
c.emph(63, 66, layout=[("s", 63, 64), ("b", 65, 66)], size=100, y=1235)               # DE CROIRE / SUR PAROLE
c.punch(t(65), 1.08)

# ───────────── 0:15.7 LE RÉSULTAT — T&T Construction : logo, carte des chiffres, puis les 400 €
c.flash(f2t(470), 0.5, 0.28); c.sfx("whoosh", f2t(470), -2); c.sfx("shutter", f2t(470) + 0.01)
c.emph(67, 68, big=67, size=120, underline=True, y=1235)      # LE RÉSULTAT
c.sfx("bass", t(67), -2)
c.cam.hide_captions(t(69), f2t(522))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(69) - 0.1, f2t(522), y=1150, width=250, ratio=1.182, hard_out=True)
c.sfx("cutzoom", f2t(496)); c.punch(t(70), 1.06, sfx=False)
with c.card(522, 704) as k:                                   # la carte reste jusqu'à juste avant « 400 »
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=325, width=180, ratio=1.182, hard_out=True, sfx=None)
    B.stat_rows(c, k, header=(72, 75, 545),                                          # ON A PU GÉNÉRER
                rows=[(76, 77, 80, 740, [78], "wrench"),                             # 8 | DEMANDES DE / RÉNOVATION COMPLÈTE
                      (82, 83, 88, 990, [84, 86], "house")],                         # 5 | DEMANDES DE / CONSTRUCTION DE / MAISON NEUVE
                plus=(81, 865), footer=(89, 94, 1225, "calendar"))                   # + … EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(522) - 0.02); c.sfx("whoosh", f2t(522)); c.sfx("shutter", f2t(522) + 0.01); c.sfx("bass", f2t(522), -4)
c.sfx("whoosh", f2t(704), -2)
c.emph(95, 102, layout=[("s", 95, 96), ("b", 97, 98), ("s", 99, 102)], size=118, small=44, underline=True, y=1265,
       until=f2t(774), count={97: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(97)); c.sfx("impact", t(97), -3); c.sfx("money", t(98)); c.sfx("money", t(98) + 0.35, -4)
c.punch(t(97), 1.10, sfx=False); B.shake(c, t(97), 14); c.flash(t(97), 0.3, 0.22)
B.money_rain(c, c.cam, t(97) + 0.05, f2t(774), n=14, seed=5)
for j in range(8): c.sfx("tick", t(97) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:25.8 INFINIMENT BLEU (porche) : 30 demandes de devis, chantier signé en moins de deux semaines
c.flash(f2t(774), 0.4, 0.24); c.sfx("whoosh", f2t(774), -3)
c.norm(103, 106, text="AH OUI, ET AUSSI")
c.sfx("cutzoom", f2t(808))
c.emph(107, 111, layout=[("b", 107, 108), ("s", 109, 111)], size=84)                 # INFINIMENT BLEU / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1030, 120, t(107), f2t(840), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(840, 913) as k:
    B.big_counter(c, k, t(112) - 0.02, 0.45, 30, y=650, size=300, prefix="", suffix="", sub="demandes de devis", sub_t=t(113))
    B.icon_row(c, k, "doc", 5, 1075, 104, t(113) + 0.05, 0.09, k.t1, gap=30, hard_out=True)
    k.norm(116, 121, y=1300, size=46, width=820)              # EN SEULEMENT UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(840) - 0.02); c.sfx("whoosh", f2t(840)); c.sfx("shutter", f2t(840) + 0.01); c.sfx("bass", f2t(840), -4)
c.sfx("notif", t(112)); c.sfx("notif", t(112) + 0.14, -3); c.sfx("notif", t(112) + 0.28, -5)
c.sfx("whoosh", f2t(913))
c.norm(122, 124)                                              # ET A SIGNÉ
B.stamp(c, c.cam, t(124) + 0.06, f2t(987), "Chantier signé", cy=318, rot=-5)
c.norm(125, 127)                                              # SON PREMIER CHANTIER
c.emph(128, 132, big=131, size=92, y=1250)                    # EN MOINS DE / DEUX SEMAINES
B.day_strip(c, c.cam, t(128) - 0.05, t(132) + 0.25, f2t(987), y=1010)                # 14 jours qui se remplissent

# ───────────── 0:32.9 « PAS DE LA CHANCE » barré → carte « MÉTHODE » qui arrive pile sur le mot et reste jusqu'au bout
c.sfx("cutzoom", f2t(987))
c.emph(133, 138, big=138, size=104, strike={138: t(138) + 0.12})                      # ET C'EST PAS DE LA / CHANCE (barré)
c.sfx("slash", t(138) + 0.16); c.punch(t(138), 1.07, sfx=False)
with c.card(1027, 1092) as k:
    k.emph(139, 146, layout=[("s", 139, 140), ("b", 141, 141), ("s", 142, 143), ("b", 144, 146)], size=132, small=50,
           underline=True, y=640)                             # C'EST UNE / MÉTHODE / QU'ON APPLIQUE / À CHAQUE ENTREPRISE
    B.house_row(c, k, 5, 1100, t(143), 0.1, t(144), name="building")
c.sfx("riser_short", f2t(1027) - 0.02); c.sfx("whoosh", f2t(1027)); c.sfx("shutter", f2t(1027) + 0.01); c.sfx("bass", f2t(1027), -4)
c.sfx("bass", t(141) + 0.02); B.shake(c, t(141) + 0.02, 10)
c.sfx("whoosh", f2t(1092))

# ───────────── 0:36.4 APPEL À L'ACTION (dehors)
c.cam.hide_captions(f2t(1092), f2t(1134))
B.cta_button(c, t(147), t(150) + 0.1, f2t(1134))
c.sfx("cutzoom", f2t(1134))
c.norm(152, 155)                                              # ET ON REGARDE ENSEMBLE
c.emph(156, 157, big=156, size=124, underline=True, until=c.dur)                     # VOTRE CAS
c.punch(t(156), 1.07)

# ───────────── couche de bruitages discrets
for i in (59, 103, 122, 125, 152): c.sfx("textpop", t(i))                            # chaque sous-titre « normal » : petit pop
for i in (3, 7, 10, 17, 26, 31, 37, 42, 54, 65, 107, 131, 144, 156): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot en italique
c.sfx("pop", t(147) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(97)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(157) + 0.3, c.dur, 3)]
# Musiques chill au piano, discrètes (≈ 17 dB sous la voix) : la rythmique se retire avant la preuve et revient pile sur « 400 euros »
VERSIONS = {
    "A_fadedinflorence": dict(track=M("ES_Faded in Florence - Guustavv.mp3"), start=67.75 - DROP, under_voice_db=12.5, boost=END),
    "B_featherslice": dict(track=M("ES_Feather Slice - G Mills.mp3"), start=85.70 - DROP, under_voice_db=11, boost=END),
}
c.music = VERSIONS["A_fadedinflorence"]
c.build()
c.mix_versions(VERSIONS)
