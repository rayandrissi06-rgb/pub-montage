#!/usr/bin/env python3
"""SCH Avocat (Maître Sihem Chaib Hidouci) — pub 01 « Le courrier de la préfecture » : voix enregistrée « Siham 1.m4a », montée par
   kit_diag/voix.py (voix.json : dernière bonne prise de chaque phrase), mots : kit_diag/mots.py.
   Récit : le courrier, le refus, le délai qu'on ne comprend pas, la nuit sur internet -> l'avocate, la consultation, le récap, l'appel.
   usage (racine) : work/.venv/bin/python "avocat /pubs/p01_courrier/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw, e = P.t, P.tw, P.e
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import MK, MUSIQUES
LY = 720                                                                                 # haut de la lettre de la préfecture

# ---- accroche : le courrier qu'on reçoit (vidéo en mouvement) ----------------------------------------------------------------
P.b(0, MK(31137), inn=5.6, pages=[(0, 4), (5, 9)], big={4, 9}, c0=(0.56, 0.5, 1.0), c1=(0.66, 0.5, 1.06))     # le facteur tend l'enveloppe
P.b(10, MK(1627), inn=3.0, pages=[(10, 13), (14, 17)], big={13, 17}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))       # la sortie du métro : on rentre du travail
P.chip("18:00", tw(13) - 0.05, P.cut(18) - 0.02, 330, 760, ic="horloge", cls="nuit grand")
P.c(18, "courrier", vue="enveloppe", title=P.rows((18, 22, 56), (23, 27, 64), (28, 32, 52), (33, 37, 52), box={27}, top=380), tenv=tw(23) - 0.15,
    ey=1080, topen=tw(29), dopen=300)                                                   # l'enveloppe tombe ; « vous l'ouvrez » : la lettre sort

# ---- le refus ------------------------------------------------------------------------------------------------------------------
P.c(38, "courrier", wipe=True, title=P.rows((38, 38, 150), (39, 41, 72), alert={38}, top=380), ly=LY, tdoc=t(38) - 0.32, tref=tw(38) + 0.12, tlines=tw(39))
P.c(42, "courrier", suite=True, refus=True, title=P.rows((42, 43, 84), (44, 50, 60), top=400), ly=LY, oy=LY + 541, tart=tw(45),
    cam=[dict(t=t(42) - 0.05, s=1.45, y=-40, d=0.9)])
P.b(51, MK(8744), inn=4.5, pages=[(51, 55)], big={55}, c0=(0.42, 0.45, 1.0), c1=(0.42, 0.45, 1.08))              # il reste figé
P.c(56, "courrier", refus=True, ly=LY, oy=LY + 872, thl=tw(56), dhl=e(63) - t(56), tdoc=t(56) - 0.1, ct=240,
    cam0=dict(s=1.35, y=-560), cam=[dict(t=t(56), s=1.45, y=-590, d=e(63) - t(56) + 0.2, ease="none", noinit=True)])
P.said(56, 63)                                                                           # la phrase : surlignée dans la lettre, au fil de la voix
P.c(64, "questions", dark=True, title=P.rows((64, 65, 116), (66, 68, 116), (69, 71, 116), top=640))

# ---- la nuit sur internet ------------------------------------------------------------------------------------------------------
P.b(72, MK(51406, look="nuit"), inn=1.0, pages=[(72, 81)], big={79}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.52, 1.08))       # nuit blanche, l'ordinateur
P.c(82, "recherche", title=P.rows((82, 86, 66), (87, 91, 66), box={88}, top=420), sy=720, q="délai pour contester un refus de séjour",
    tq=t(82), items=[dict(t=tw(83), src="site internet", ic="globe", dit="Faites un recours, vite.", verdict="ok"),
                     dict(t=tw(88), src="forum", ic="bulle", dit="Surtout, attendez.", verdict="non")], tclash=tw(91))
P.b(92, MK(28886), inn=1.0, pages=[(92, 98), (99, 101)], big={97, 101}, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.05))   # l'horloge : le délai court
P.b(102, MK(51388, look="nuit"), inn=4.0, pages=[(102, 107)], big={106}, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.06))                # encore la nuit
P.sfx("riser", t(108) - 0.05, -6)

# ---- l'avocate ------------------------------------------------------------------------------------------------------------------
P.c(108, "logo", wipe=True, dark=True, tlogo=tw(108) - 0.1, nosfx=True, ly=470,
    title=P.rows((108, 111, 84, "citation"), top=1150))
PARIS = P.zone(vb=(590, 700, 1730, 1390), mw=980, my=740, pins=[dict(where="paris", t=tw(114) + 0.1, text="barreau de paris")])
P.c(112, "carte", title=P.rows((112, 114, 80), box={114}, top=440), tmap=t(112) - 0.05, tzone=tw(113), zoneFill=P.theme("or"), mx=50, **PARIS)
P.c(115, "chiffre", title=P.rows((115, 117, 72), top=430), to=30, unit="min", ring=True, tnum=tw(118), dnum=0.4, cy=1120)
P.said(118, 120)
P.c(121, "coches", title=P.rows((128, 130, 84), box={130}, top=440), items=[
    dict(text="au cabinet", ic="cabinet", y=700, h=170, t=tw(121)), dict(text="en visio", ic="visio", y=900, h=170, t=tw(123)),
    dict(text="par téléphone", ic="tel", y=1100, h=170, t=tw(125))])
P.said(121, 127)

# ---- la consultation -----------------------------------------------------------------------------------------------------------
P.b(131, MK(241), inn=2.0, pages=[(131, 135), (136, 139)], big={135, 139}, c0=(0.45, 0.5, 1.0), c1=(0.5, 0.5, 1.08))   # le document examiné sur la table
P.c(140, "courrier", title=P.rows((140, 141, 72), (142, 147, 60), box={147}, top=400), ly=LY, tdoc=t(140) - 0.04, refus=True, hl=True,
    notes=[dict(t=tw(143), text="↓ ce que dit la loi", x=468, y=398, size=40, ul=[470, 450, 250]),
           dict(t=tw(146), text="→ votre délai", x=440, y=930, size=42, ul=[440, 984, 230])])
P.c(148, "jalons", title=P.rows((148, 150, 76), top=440), py=820, step=330, items=[
    dict(ic="document", big="Les démarches", small="possibles", t=tw(151), size=84),
    dict(ic="horloge", big="Les délais", small="à respecter", t=tw(155), size=84)])
P.said(151, 158)
P.c(159, "coches", title=P.rows((159, 164, 76), box={163, 164}, top=440), items=[
    dict(text="votre situation", ic="personne", y=720, h=160, t=tw(162)), dict(text="les démarches", ic="document", y=910, h=160, t=tw(163)),
    dict(text="les délais", ic="horloge", y=1100, h=160, t=tw(164))])

# ---- l'appel ---------------------------------------------------------------------------------------------------------------------
P.c(165, "chiffre", title=P.rows((165, 167, 76), top=440), to=120, unit="€", tnum=tw(167), dnum=0.45, cy=1080)
P.said(168, 170)
P.c(171, "calendrier", title=P.rows((171, 177, 72), box={175}, top=420), tcal=t(171), tslots=tw(174), slots=[[0, 2], [2, 4], [3, 1]],
    month="CRÉNEAUX DE LA SEMAINE", py=900)
P.c(178, "cta", wipe=True, title=P.rows((178, 179, 96), (180, 183, 72), top=480), tbtn=tw(178) + 0.05, tclick=tw(181), by=900)
P.c(184, "fin", title=P.rows((184, 190, 56), top=1000), tlogo=tw(184) - 0.1, tbtn=tw(186), tclick=tw(190) + 0.25, by=1240, ly=300)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(108) - 0.12, MUSIQUES["p01"]) if MUSIQUES.get("p01") else None)
