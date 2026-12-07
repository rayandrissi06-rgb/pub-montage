#!/usr/bin/env python3
"""Pub 10 — « Entreprise du BTP, combien de chantiers pourriez-vous signer chaque mois si vous aviez un flux de chantiers régulier ? »
   Tournée dehors (rush 0096), preuves New Home (0093) et Infiniment Bleu (porche 0082), fin au porche.
   Fil rouge visuel : le flux régulier (ligne de chantiers cochés), puis les creux, l'installation du système, les preuves.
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
shutil.copyfile(f"{ROOT}/kit/img/chantier-piscine.jpg", f"{AD}/assets/chantier-piscine.jpg")

# ───────────── 0:00 ACCROCHE — la question
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 2, big=0, size=110, y=1240)                         # ENTREPRISE DU BTP
B.icon(c, c.cam, "helmet", 540, 965, 150, t(0) + 0.12, t(3) - 0.04, sfx=("pop", -1))
c.sfx("cutzoom", f2t(41))
c.emph(3, 13, layout=[("s", 3, 5), ("b", 6, 7), ("s", 8, 9), ("s", 10, 13)], size=96, y=1262, underline=True)
#                                                               COMBIEN DE CHANTIERS / POURRIEZ-VOUS SIGNER / CHAQUE MOIS / SI VOUS AVIEZ UN
B.signature(c, c.cam, t(6) - 0.04, f2t(101), cy=975, w=360)   # une signature s'écrit
c.punch(t(6), 1.07, sfx=False)
c.sfx("cutzoom", f2t(101))
c.emph(14, 17, layout=[("b", 14, 16), ("b", 17, 17)], size=110, y=1255, text={17: "RÉGULIER ?"})   # FLUX DE CHANTIERS / RÉGULIER ?
B.pipeline(c, c.cam, f2t(101) + 0.08, 0.2, f2t(165), n=5, y=960)   # les chantiers arrivent à intervalles réguliers
c.punch(t(17), 1.07)

# ───────────── 0:05.5 LE PROBLÈME — bouche à oreille, les creux (carte : des mois pleins, des mois vides)
c.flash(f2t(165), 0.5, 0.28); c.sfx("whoosh", f2t(165), -2); c.sfx("shutter", f2t(165) + 0.01)
c.emph(18, 22, layout=[("s", 18, 18), ("b", 19, 22)], size=84, y=1240, until=f2t(223))   # AUJOURD'HUI / LA PLUPART DES ENTREPRISES
with c.card(223, 283) as k:   # déborde de 8 images sur la phrase suivante : « LES CREUX » reste lisible
    k.emph(23, 31, layout=[("s", 23, 24), ("b", 25, 27), ("s", 28, 29), ("b", 30, 31)], size=116, y=440)
    #                                                           DÉPENDENT DU / BOUCHE À OREILLE / ET SUBISSENT / LES CREUX
    B.bar_chart(c, k, k.t0 + 0.1, t(30), ["JAN", "FÉV", "MAR", "AVR", "MAI", "JUIN"], [0.70, 0.18, 0.88, 0.26, 0.10, 0.62],
                low=(1, 3, 4), y_base=1440, h_max=520)
c.sfx("riser_short", f2t(223) - 0.02); c.sfx("whoosh", f2t(223)); c.sfx("shutter", f2t(223) + 0.01); c.sfx("bass", f2t(223), -4)
c.sfx("whoosh", f2t(283))

# ───────────── 0:09.2 LE SYSTÈME — installation, puis la photo du chantier
c.emph(32, 41, layout=[("s", 32, 33), ("b", 34, 36), ("s", 37, 41)], size=100, underline=True, y=1250)
#                                                               ON INSTALLE / LE MÊME SYSTÈME / QUI A PERMIS DE GÉNÉRER
B.progress(c, c.cam, t(32) - 0.03, 0.75, f2t(333), y=985, w=700)
c.punch(t(36), 1.08, sfx=False); c.sfx("bass", t(36), -1)
c.sfx("cutzoom", f2t(333))
c.emph(42, 46, layout=[("b", 42, 43), ("s", 44, 46)], size=112, small=52, y=1275)       # CE CHANTIER / DANS VOTRE ENTREPRISE
B.photo_card(c, c.cam, "assets/chantier-piscine.jpg", t(42) - 0.05, f2t(380), 540, 950, 600, 340, rot=-3)   # la vraie photo du chantier

# ───────────── 0:12.7 « Et puis pas besoin de croire sur parole »
c.sfx("cutzoom", f2t(380))
c.emph(47, 54, layout=[("s", 47, 50), ("b", 51, 54)], size=96, y=1245)                 # ET PUIS PAS BESOIN / DE CROIRE SUR PAROLE
c.punch(t(52), 1.08)

# ───────────── 0:14.2 NEW HOME — Côte d'Azur, puis la carte : plus d'un million d'euros de projets
c.flash(f2t(426), 0.5, 0.28); c.sfx("whoosh", f2t(426), -2); c.sfx("shutter", f2t(426) + 0.01)
c.emph(55, 61, layout=[("b", 55, 57), ("s", 58, 61)], size=120, small=52, y=1250, until=f2t(470))   # CHEZ NEW HOME / SUR LA CÔTE D'AZUR
B.icon(c, c.cam, "pin", 540, 960, 150, t(57), f2t(470), hard_out=True, sfx=("ping", -2))
c.sfx("bass", t(55), -2)
with c.card(470, 536) as k:
    k.norm(62, 65, y=560, size=50, width=820)                                          # ON A PU GÉNÉRER
    B.big_counter(c, k, t(66) - 0.02, 0.7, 1000000, y=880, size=150, prefix="+", suffix=" €", sub="de projets", sub_t=t(66) + 0.1)
    B.money_rain(c, k, t(68), k.t1, n=12, seed=21)
c.sfx("riser_short", f2t(470) - 0.02); c.sfx("whoosh", f2t(470)); c.sfx("shutter", f2t(470) + 0.01); c.sfx("bass", f2t(470), -4)
c.sfx("riser", t(68)); c.sfx("impact", t(68), -3); c.sfx("money", t(69)); B.shake(c, t(68), 14); c.flash(t(68), 0.3, 0.25)
c.sfx("whoosh", f2t(536))

# ───────────── 0:17.9 INFINIMENT BLEU (porche) : le téléphone reçoit 30 demandes, puis le chantier signé
c.norm(72, 75, text="AH OUI, ET AUSSI")
c.sfx("cutzoom", f2t(571))
c.emph(76, 80, layout=[("b", 76, 77), ("s", 78, 80)], size=84)                         # INFINIMENT BLEU / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1030, 120, t(76), f2t(603), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(603, 675) as k:
    k.emph(81, 90, layout=[("b", 81, 84), ("s", 85, 90)], size=96, y=360, count={81: (0, 30, 0.4)})   # 30 DEMANDES DE DEVIS / EN SEULEMENT UN MOIS DE CAMPAGNE
    B.phone_notifs(c, k, k.t0 + 0.08, [
        (t(82) - 0.02, "Nouvelle demande de devis", "Infiniment Bleu"),
        (t(82) + 0.34, "Nouvelle demande de devis", "Infiniment Bleu"),
        (t(82) + 0.70, "Nouvelle demande de devis", "Infiniment Bleu"),
        (t(82) + 1.06, "Nouvelle demande de devis", "Infiniment Bleu")], top=560, h=1000)   # une toutes les 0,36 s : la dernière reste ≥ 0,6 s
c.sfx("riser_short", f2t(603) - 0.02); c.sfx("whoosh", f2t(603)); c.sfx("shutter", f2t(603) + 0.01); c.sfx("bass", f2t(603), -4)
c.sfx("whoosh", f2t(675))
c.emph(91, 101, layout=[("s", 91, 93), ("b", 94, 96), ("s", 97, 99), ("b", 100, 101)], size=92, y=1275)
#                                                               ET A SIGNÉ / SON PREMIER CHANTIER / EN MOINS DE / DEUX SEMAINES
B.signature(c, c.cam, t(93) - 0.05, t(97) - 0.02, cy=1000, w=340)
B.icon(c, c.cam, "calendar", 540, 990, 150, t(97), f2t(749), draw=True, hard_out=True, sfx=("check", 0))
c.punch(t(100), 1.06)

# ───────────── 0:25 « PAS DE LA CHANCE » barré → « UNE MÉTHODE » (face caméra)
c.sfx("cutzoom", f2t(749))
c.emph(102, 115, layout=[("s", 102, 106), ("b", 107, 107), ("s", 108, 109), ("b", 110, 110), ("s", 111, 115)], size=118, small=46,
       strike={107: t(107) + 0.12}, y=1275)
#                                                               ET C'EST PAS DE LA / CHANCE (barré) / C'EST UNE / MÉTHODE / QU'ON APPLIQUE À CHAQUE ENTREPRISE
c.sfx("slash", t(107) + 0.16); c.punch(t(107), 1.07, sfx=False)
c.flash(f2t(787), 0.4, 0.24); c.sfx("whoosh", f2t(787), -3)
B.icon_row(c, c.cam, "building", 4, 940, 100, t(112), 0.11, f2t(854), gap=34, hard_out=True)
c.sfx("bass", t(110)); B.shake(c, t(110), 10); c.punch(t(110), 1.08, sfx=False)

# ───────────── 0:28.5 APPEL À L'ACTION (porche)
c.sfx("cutzoom", f2t(854))
# (prise refaite par Rayan : la précédente, « …ce qu'on pourrait vous apporter comme chantier », finissait par un « Non. » audible)
c.cam.hide_captions(f2t(854), t(121))
B.cta_button(c, t(116), t(120) + 0.1, t(121))
c.sfx("cutzoom", f2t(891))
c.emph(121, 130, layout=[("s", 121, 124), ("b", 125, 126), ("s", 127, 130)], size=118, y=1255, until=c.dur)
#                                                               ET ON REGARDE ENSEMBLE / QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(125), 1.07)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(72)); c.sfx("textpop", t(62))
for i in (0, 6, 14, 19, 25, 30, 34, 42, 51, 55, 76, 94, 100, 113, 125): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot en italique
c.sfx("pop", t(116) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « un million »)
c.cam_moves(intro=1.2)
DROP = t(68)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(130) + 0.4, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous), piano / cordes ; la rythmique revient pile sur « un million »
VERSIONS = {
    "A_bangbang": dict(track=M("ES_Bang Bang - Matt Large.mp3"), start=56.50 - DROP, under_voice_db=13.5, breaks=[(DROP - 1.0, DROP)], boost=END),
    "B_coalescingfrequencies": dict(track=M("ES_Coalescing Frequencies - Philip Ayers.mp3"), start=150.05 - DROP, under_voice_db=12.0, boost=END),
    "C_lessertown": dict(track=M("ES_Lesser Town (Instrumental Version) - I'MIN.mp3"), start=26.10 - DROP, under_voice_db=13.5, boost=END),
}
c.music = VERSIONS["A_bangbang"]
c.build()
c.mix_versions(VERSIONS)
