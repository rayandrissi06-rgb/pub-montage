#!/usr/bin/env python3
"""Pub 09 — « Entreprise du BTP, nous n'accompagnons que 3 entreprises ce mois-ci » (places limitées), tournée dehors (rush 0093).
   Fin de phrase d'appel refaite au propre dans le rush 0096 (un engin couvrait la voix dans 0093).
   Fil rouge visuel : les 3 places, qui se remplissent à la fin (« avant que les places soient prises »).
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
for f in ("tt-construction.png", "tt-construction-t.png"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — « Entreprise du BTP, nous n'accompagnons que 3 entreprises ce mois-ci. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 2, big=0, size=110, y=1240)                         # ENTREPRISE DU BTP
B.icon(c, c.cam, "helmet", 540, 965, 150, t(0) + 0.12, t(3) - 0.04, sfx=("pop", -1))
c.sfx("cutzoom", f2t(37))
c.emph(3, 9, layout=[("s", 3, 5), ("b", 6, 7), ("s", 8, 9)], size=118, y=1262, count={6: (0, 3, 0.25)})   # NOUS N'ACCOMPAGNONS QUE / 3 ENTREPRISES / CE MOIS-CI
B.seats(c, c.cam, t(6) - 0.04, f2t(102), y=975)               # les 3 places
c.punch(t(6), 1.08, sfx=False); c.sfx("bass", t(6), -2)

# ───────────── 0:03.4 POURQUOI ? — le système qui a généré ce chantier
c.sfx("cutzoom", f2t(102))
c.emph(10, 10, big=10, size=170, y=1235, text={10: "POURQUOI ?"})
c.punch(t(10), 1.09, sfx=False); c.sfx("hit", t(10), -3); B.shake(c, t(10), 9)
c.flash(f2t(122), 0.35, 0.22); c.sfx("whoosh", f2t(122), -3)  # plan large : le chantier derrière lui
c.emph(11, 21, layout=[("s", 11, 14), ("s", 15, 19), ("b", 20, 21)], size=110, y=1440)   # PARCE QUE LE SYSTÈME / QUI A PERMIS DE GÉNÉRER / CE CHANTIER
B.location_pin(c, c.cam, t(19) - 0.05, f2t(193), 540, 560, "Chantier généré", "par notre système")
c.sfx("cutzoom", f2t(193))
c.emph(22, 32, layout=[("s", 22, 24), ("b", 25, 26), ("s", 27, 28), ("b", 29, 32)], size=96, y=1262)
#                                                               ON L'IMPLÉMENTE DIRECTEMENT / CHEZ VOUS / ET ÇA, / ÇA PREND DU TEMPS
B.icon(c, c.cam, "building", 540, 955, 150, t(24), t(29) - 0.1, sfx=("pop", 0))
B.icon(c, c.cam, "clock", 540, 955, 160, t(29) - 0.06, f2t(282), draw=True, hard_out=True, sfx=("tick", 2))
c.punch(t(29), 1.07)
for j in range(5): c.sfx("tick", t(29) + 0.12 * j, -j)        # tic-tac

# ───────────── 0:09.4 LE RÉSULTAT — T&T Construction : logo, carte des chiffres, puis les 400 €
c.flash(f2t(282), 0.5, 0.28); c.sfx("whoosh", f2t(282), -2); c.sfx("shutter", f2t(282) + 0.01)
c.emph(33, 34, big=33, size=120, underline=True, y=1235)      # LE RÉSULTAT
c.sfx("bass", t(33), -2)
c.cam.hide_captions(t(35), f2t(334))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(35) - 0.1, f2t(334), y=1150, width=250, ratio=1.182, hard_out=True)
c.sfx("cutzoom", f2t(308)); c.punch(t(36), 1.06, sfx=False)
with c.card(334, 516) as k:                                   # la carte reste jusqu'à juste avant « 400 »
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=325, width=180, ratio=1.182, hard_out=True, sfx=None)
    B.stat_rows(c, k, header=(38, 41, 545), tally=True,                               # ON A PU GÉNÉRER
                rows=[(42, 43, 46, 740, [44], "wrench"),                             # 8 | DEMANDES DE / RÉNOVATION COMPLÈTE | 8 clés
                      (48, 49, 54, 990, [50, 52], "house")],                         # 5 | DEMANDES DE / CONSTRUCTION DE / MAISON NEUVE | 5 maisons
                plus=(47, 865), footer=(55, 60, 1225, "calendar"))                   # + … EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(334) - 0.02); c.sfx("whoosh", f2t(334)); c.sfx("shutter", f2t(334) + 0.01); c.sfx("bass", f2t(334), -4)
c.sfx("whoosh", f2t(516), -2)
c.emph(61, 68, layout=[("s", 61, 62), ("b", 63, 64), ("s", 65, 68)], size=118, small=44, underline=True, y=1265,
       until=f2t(586), count={63: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(63)); c.sfx("impact", t(63), -3); c.sfx("money", t(64)); c.sfx("money", t(64) + 0.35, -4)
c.punch(t(63), 1.10, sfx=False); B.shake(c, t(63), 14); c.flash(t(63), 0.3, 0.22)
B.money_rain(c, c.cam, t(63) + 0.05, f2t(586), n=14, seed=9)
for j in range(8): c.sfx("tick", t(63) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:19.5 NEW HOME — plus d'un million d'euros de projets générés (carte)
with c.card(586, 663) as k:
    k.emph(69, 72, layout=[("s", 69, 70), ("b", 71, 72)], size=124, y=470, until=k.t1)             # ET CHEZ / NEW HOME
    B.big_counter(c, k, t(73) - 0.02, 0.7, 1000000, y=905, size=150, prefix="+", suffix=" €", sub="de projets générés", sub_t=t(75) + 0.25)
    B.icon(c, k, "trend", 540, 1270, 190, t(75), k.t1, draw=True, hard_out=True)
c.sfx("riser_short", f2t(586) - 0.02); c.sfx("whoosh", f2t(586)); c.sfx("shutter", f2t(586) + 0.01); c.sfx("bass", f2t(586), -4)
c.sfx("impact", t(75) + 0.25, -5); B.shake(c, t(75) + 0.25, 10); c.sfx("money", t(76) + 0.1, -2)
c.sfx("whoosh", f2t(663))

# ───────────── 0:22.1 APPEL À L'ACTION — les places se remplissent
c.cam.hide_captions(f2t(663), t(85))
B.cta_button(c, t(80), t(83) + 0.1, t(85))
c.sfx("cutzoom", f2t(703))
B.seats(c, c.cam, t(85) - 0.05, c.dur, y=950, taken=[(0, t(88)), (1, t(90) + 0.05)], last=(t(91) + 0.1, "LA VÔTRE ?"))
c.emph(85, 96, layout=[("s", 85, 87), ("b", 88, 90), ("s", 91, 94), ("b", 95, 96)], size=96, y=1290, until=c.dur)
#                                                               AVANT QUE LES / PLACES SOIENT PRISES / ET ON REGARDE ENSEMBLE / VOTRE CAS
c.sfx("cutzoom", f2t(737)); c.punch(t(95), 1.07)

# ───────────── couche de bruitages discrets
for i in (0, 20, 25, 33, 71, 88, 95): c.sfx("swoosh", t(i) + 0.03, -3)                # chaque gros mot en italique
c.sfx("pop", t(80) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(63)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(96) + 0.3, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous), style piano / cordes ; la rythmique entre pile sur « 400 euros »
VERSIONS = {
    "A_commitmentissues": dict(track=M("ES_Commitment Issues (Instrumental Version) - Katori Walker.mp3"), start=45.95 - DROP, under_voice_db=14.0, boost=END),
    "B_thescentofpassion": dict(track=M("ES_The Scent of Passion - DEX 1200.mp3"), start=67.55 - DROP, under_voice_db=12.0,
                                breaks=[(DROP - 1.0, DROP)], boost=END),
    "C_finaleintherain": dict(track=M("ES_Finale in the Rain (Instrumental Version) - Adelyn Paik.mp3"), start=83.15 - DROP, under_voice_db=12.5, boost=END),
}
c.music = VERSIONS["A_commitmentissues"]
c.build()
c.mix_versions(VERSIONS)
