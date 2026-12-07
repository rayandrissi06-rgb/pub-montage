#!/usr/bin/env python3
"""Pub 06 — le chiffre en accroche : on ouvre sur le résultat « Chez T&T Construction, on a apporté 5 demandes… 8 demandes… pour 400 euros ».
   Tournée devant la maison de Roquefort-les-Pins, t-shirt gris (rush 0080). L'accroche du script (« 400 euros, 13 demandes ») n'a pas été
   tournée : elle est portée par l'étiquette du haut dès la 1re seconde, puis par le ticket de caisse (5 + 8 = 13 demandes).
   Suite : la question « votre carnet de commandes dépend encore du bouche à oreille ? », le système, ce qu'il apporte chaque mois.
   Le bouton final est en voix off (prise du porche) sur un carton de fin : aucune prise du bouton n'existe dans cette tenue.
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

# ───────────── 0:00 ACCROCHE — le chiffre tout de suite (étiquette), le client (logo)
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
B.tag_pill(c, c.cam, 0.12, f2t(50), "13 demandes · 400 € de pub", sub="résultat réel d'un client, en moins d'un mois", y=226, icon_name="chart")
c.cam.hide_captions(0, t(3))
B.logo_pop(c, c.cam, "assets/tt-construction.png", 0.1, t(3) - 0.02, y=1150, width=250, ratio=1.182, hard_out=True)   # « Chez T&T Construction »
c.punch(t(1), 1.06, sfx=False)
c.norm(3, 5)                                                  # ON A APPORTÉ
# le ticket de caisse : 5 + 8 demandes, total 13, en moins d'un mois (la carte reste jusqu'à juste avant « 400 »)
with c.card(50, 190) as k:
    B.receipt(c, k, logo="assets/tt-construction.png", x=130, w=820, top=390,
              rows=[(6, 7, 12, [8]),                           # 5 | DEMANDES DE / CONSTRUCTION DE MAISON NEUVE
                    (13, 14, 17, [15])],                       # 8 | DEMANDES DE / RÉNOVATION COMPLÈTE
              total=("Total", "13 demandes", t(18) - 0.02), footer=(18, 21, "calendar"))   # EN MOINS D'UN MOIS
c.sfx("riser_short", f2t(50) - 0.02); c.sfx("whoosh", f2t(50)); c.sfx("shutter", f2t(50) + 0.01); c.sfx("bass", f2t(50), -4)
c.sfx("whoosh", f2t(190), -2)
c.emph(22, 29, layout=[("s", 22, 23), ("b", 24, 25), ("s", 26, 29)], size=118, small=44, underline=True, y=1265,
       until=f2t(272), count={24: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(24)); c.sfx("impact", t(24), -3); c.sfx("money", t(25)); c.sfx("money", t(25) + 0.35, -4)
c.punch(t(24), 1.10, sfx=False); B.shake(c, t(24), 14); c.flash(t(24), 0.3, 0.22)
B.money_rain(c, c.cam, t(24) + 0.05, f2t(272), n=14, seed=23)
for j in range(8): c.sfx("tick", t(24) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:09.1 LA QUESTION — « votre carnet de commandes dépend encore du bouche à oreille ? »
c.sfx("cutzoom", f2t(272))
c.emph(30, 39, layout=[("s", 30, 31), ("b", 32, 34), ("s", 35, 39)], size=112, y=1250)   # VOUS CONSTRUISEZ / DES MAISONS NEUVES / ET VOTRE CARNET DE COMMANDES
B.icon_row(c, c.cam, "house", 3, 250, 104, t(31) - 0.02, 0.09, f2t(314), hard_out=True)
c.sfx("cutzoom", f2t(314))
B.icon(c, c.cam, "clipboard", 540, 250, 132, f2t(314) + 0.02, t(40) - 0.05, hard_out=True, sfx=("pop", -1), sw=1.9)
c.emph(40, 45, layout=[("s", 40, 42), ("b", 43, 45)], size=112, y=1255)                  # DÉPEND ENCORE DU / BOUCHE À OREILLE ?
B.word_of_mouth(c, c.cam, t(40), t(48) - 0.08, y=285)   # reste jusqu'à l'interrupteur
B.icon(c, c.cam, "question", 540, 270, 118, t(43) + 0.1, t(48) - 0.08, color="#FF3B3B", hard_out=True, sfx=("hit", -3), sw=3.0)
c.punch(t(43), 1.07)

# ───────────── 0:13.0 LE SYSTÈME — l'interrupteur passe sur ON, puis le chantier (geste vers la maison, plan de coupe)
c.sfx("cutzoom", f2t(390))
c.emph(46, 50, layout=[("b", 46, 48), ("s", 49, 50)], size=118, y=1255)                  # J'AI UN SYSTÈME / QUE J'INSTALLE
B.toggle_switch(c, c.cam, t(48) - 0.04, t(50) + 0.14, f2t(470), y=250)
c.sfx("cutzoom", f2t(428))
c.emph(51, 54, layout=[("s", 51, 52), ("b", 53, 54)], size=110, y=1255)                  # DIRECTEMENT DANS / VOTRE ENTREPRISE
c.punch(t(53), 1.06)
c.flash(f2t(470), 0.4, 0.24); c.sfx("whoosh", f2t(470), -2)
c.emph(55, 61, layout=[("s", 55, 58), ("b", 59, 61)], size=108, y=1400)                  # ET QUI A MÊME / PERMIS DE GÉNÉRER
c.flash(f2t(518), 0.45, 0.26); c.sfx("whoosh", f2t(518), -1); c.sfx("shutter", f2t(518) + 0.01)
c.emph(62, 65, layout=[("s", 62, 64), ("b", 65, 65)], size=134, small=50, y=1160, until=f2t(571))   # CE GENRE DE / CHANTIER
B.stamp(c, c.cam, t(65), f2t(571) + 0.4, "Chantier généré", cy=640, rot=-5)   # le plan de coupe déborde de 0,4 s sur « Avec… »

# ───────────── 0:19.0 CE QUE LE SYSTÈME APPORTE — les devis qui arrivent, chaque mois
c.sfx("cutzoom", f2t(571) + 0.4)
c.norm(66, 68)                                                # AVEC CE SYSTÈME
c.sfx("cutzoom", f2t(601))
c.emph(69, 77, layout=[("s", 69, 71), ("b", 72, 72), ("s", 73, 75), ("b", 76, 77)], size=112, y=1265, until=f2t(684) + 0.15, across=True)
#                                                               VOUS ALLEZ RECEVOIR / PLUSIEURS / DEMANDES DE DEVIS / CHAQUE MOIS
B.icon_row(c, c.cam, "doc", 5, 250, 100, t(72) - 0.03, 0.15, f2t(684), hard_out=True, sfx=("notif", -3))
c.punch(t(76), 1.07)

# ───────────── 0:22.8 APPEL À L'ACTION — Rayan au porche (autre tenue : c'est la seule prise du bouton) ; rappel du chiffre en haut
c.flash(f2t(684), 0.5, 0.28); c.sfx("whoosh", f2t(684), -2); c.sfx("shutter", f2t(684) + 0.01)
B.tag_pill(c, c.cam, f2t(684) + 0.1, c.dur, "13 demandes · 400 € de pub", sub="résultat T&amp;T Construction", y=236, icon_name="chart")
c.cam.hide_captions(f2t(684) + 0.15, t(85))   # « CHAQUE MOIS » reste 0,15 s sur le plan suivant
B.cta_button(c, t(78) - 0.04, t(84) + 0.12, t(85))
c.sfx("cutzoom", f2t(734))
c.emph(85, 94, layout=[("s", 85, 88), ("b", 89, 90), ("s", 91, 94)], size=118, y=1255, until=c.dur)
#                                                               ET ON REGARDE ENSEMBLE / QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(89), 1.07)
c.sfx("pop", t(78) - 0.05, -2)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(3)); c.sfx("textpop", t(66))
for i in (32, 43, 48, 53, 59, 65, 72, 76, 89): c.sfx("swoosh", t(i) + 0.03, -3)          # chaque gros mot en italique
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(24)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(94) + 0.4, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous) ; la rythmique entre sur « 400 euros »
VERSIONS = {
    "A_succession": dict(track=M("ES_SUCCESSION - BLUE STEEL.mp3"), start=10.20 - DROP, under_voice_db=12.5, boost=END),
    "B_seasoned": dict(track=M("ES_Seasoned - Timothy Infinite.mp3"), start=71.05 - DROP, under_voice_db=12.5, breaks=[(DROP - 1.0, DROP)], boost=END),
    "C_femmefatale": dict(track=M("ES_Femme Fatale - Bonkers Beat Club.mp3"), start=183.60 - DROP, under_voice_db=12.5, boost=END),
}
c.music = VERSIONS["A_succession"]
c.build()
c.mix_versions(VERSIONS)
