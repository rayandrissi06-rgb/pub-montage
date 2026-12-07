#!/usr/bin/env python3
"""SCH Avocat (Maître Sihem Chaib Hidouci) — pub 04 « Les métiers qui recrutent » : voix enregistrée « Siham 4.m4a », montée par
   kit_diag/voix.py (voix.json), mots : kit_diag/mots.py (« en visio » corrigé à l'écoute et au spectre, reprises_verifiees.json).
   Récit : restauration, BTP, carrosserie ; on travaille, l'employeur compte sur vous, mais les papiers ? Les questions, les risques,
   chaque situation est différente -> l'avocate, la consultation individuelle, les étapes, les modalités, l'appel.
   usage (racine) : work/.venv/bin/python "avocat /pubs/p04_metiers/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw, e = P.t, P.tw, P.e
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import MK, MUSIQUES

# ---- accroche : les trois secteurs (vidéos en mouvement) -------------------------------------------------------------------------
P.b(0, MK(4118), inn=20.0, pages=[(0, 4), (5, 9)], big={4, 6, 9}, c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.06),   # le chef flambe : la restauration
    seq=[dict(i=5, src=MK(1436), inn=2.0, c0=(0.4, 0.5, 1.0), c1=(0.42, 0.5, 1.05)),                         # les maçons : le BTP
         dict(i=8, src=MK(4716), inn=2.0, c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.06))])                       # le garage : la carrosserie
P.b(10, MK(1440), inn=3.0, pages=[(10, 13), (14, 20)], big={13, 18}, c0=(0.48, 0.42, 1.0), c1=(0.48, 0.42, 1.06))   # il nous regarde : et les papiers ?
P.c(21, "coches", wipe=True, title=P.rows((21, 22, 96), top=420), items=[
    dict(text="cuisinier", ic="toque", y=620, h=150, t=tw(23), nock=True), dict(text="maçon", ic="maconnerie", y=790, h=150, t=tw(24), nock=True),
    dict(text="peintre en bâtiment", ic="peinture", y=960, h=150, t=tw(25), nock=True), dict(text="carrossier", ic="voiture", y=1130, h=150, t=tw(28), nock=True)])
P.said(23, 28)
P.b(29, MK(4705), inn=3.0, pages=[(29, 31), (32, 36)], big={31, 34}, c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.06))   # un autre métier qui recrute

# ---- on travaille, mais les papiers ? --------------------------------------------------------------------------------------------
P.b(37, MK(43055), inn=2.0, pages=[(37, 38), (39, 43)], big={38, 43}, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.07))    # le geste sûr : l'expérience
P.b(44, MK(43048), inn=1.0, pages=[(44, 48)], big={45}, c0=(0.47, 0.45, 1.0), c1=(0.47, 0.45, 1.06))               # au travail, en cuisine
P.b(49, MK(8744), inn=2.0, pages=[(49, 51), (52, 59)], big={51, 58}, c0=(0.42, 0.45, 1.0), c1=(0.42, 0.45, 1.07))   # côté papiers…
P.c(60, "questions", dark=True, title=P.rows((60, 65, 72), (66, 72, 72), top=560))
P.c(73, "questions", title=P.rows((73, 75, 72), (76, 82, 72), top=560))
P.c(83, "coches", title=P.rows((83, 84, 84), (85, 91, 60), box={91}, top=400), items=[
    dict(text="justificatifs", ic="document", y=760, h=160, t=tw(88)), dict(text="formulaire", ic="contrat", y=950, h=160, t=tw(89) + 0.1),
    dict(text="pièce manquante", ic="dossier", y=1140, h=160, t=tw(91), mark="non")])
P.b(92, MK(4701), inn=2.0, pages=[(92, 98), (99, 103)], big={98, 103}, c0=(0.64, 0.42, 1.0), c1=(0.66, 0.42, 1.07))   # sans en connaître les conséquences

# ---- chaque situation est différente --------------------------------------------------------------------------------------------
P.c(104, "coches", wipe=True, title=P.rows((104, 107, 76), (120, 124, 56), box={107, 124}, top=380), items=[
    dict(text="votre métier", ic="toque", y=700, h=150, t=tw(109)), dict(text="votre expérience", ic="valeur", y=870, h=150, t=tw(111)),
    dict(text="vos justificatifs", ic="document", y=1040, h=150, t=tw(114)), dict(text="votre parcours en France", ic="epingle", y=1210, h=150, t=tw(117), size=40)])
P.said(108, 119)
P.c(125, "typo", title=P.rows((125, 132, 84), box={132}, top=440), icon=dict(name="loupe", t=tw(129), y=1000, size=320, sw=9))
P.sfx("riser", t(134) - 0.05, -6)

# ---- l'avocate -----------------------------------------------------------------------------------------------------------------
P.c(133, "logo", wipe=True, dark=True, tlogo=tw(134) - 0.1, nosfx=True, ly=470, title=P.rows((133, 137, 80, "citation"), top=1150))
IDF = P.zone(vb=(590, 700, 1730, 1390), mw=980, my=740, pins=[dict(where="paris", t=tw(140), text="barreau de paris")])
P.c(138, "carte", title=P.rows((138, 140, 80), box={140}, top=440), tmap=t(138) - 0.05, tzone=tw(139), zoneFill=P.theme("or"), mx=50, **IDF)
P.c(141, "chiffre", title=P.rows((141, 144, 64), box={144}, top=430), to=30, unit="min", ring=True, tnum=tw(145), dnum=0.4, cy=1120)
P.said(145, 147)
P.b(148, MK(241), inn=6.0, pages=[(148, 152), (153, 156)], big={152, 156}, c0=(0.45, 0.5, 1.0), c1=(0.5, 0.5, 1.08))   # le dossier examiné
P.c(157, "jalons", title=P.rows((157, 158, 80), top=440), py=820, step=330, items=[
    dict(ic="document", big="Les démarches", small="envisageables", t=tw(160), size=84),
    dict(ic="fleche", big="Les prochaines étapes", small="adaptées à votre cas", t=tw(166), size=72)])
P.said(159, 171)

# ---- les modalités, l'appel ---------------------------------------------------------------------------------------------------------
P.c(172, "chiffre", title=P.rows((172, 175, 76), top=440), to=120, unit="€", tnum=tw(174), dnum=0.35, cy=1080)
P.said(176, 177)
P.c(178, "coches", title=P.rows((185, 187, 76), box={187}, top=440), items=[
    dict(text="au cabinet", ic="cabinet", y=680, h=170, t=tw(178)), dict(text="en visio", ic="visio", y=880, h=170, t=tw(180)),
    dict(text="par téléphone", ic="tel", y=1080, h=170, t=tw(183))])
P.said(178, 184)
P.c(188, "question", title=P.rows((188, 192, 64), (193, 197, 64), box={192, 197}, top=420), tq=tw(191), qy=1060)
P.c(198, "fin", title=P.rows((198, 199, 72), (200, 203, 56), top=980), tlogo=tw(198) - 0.1, tbtn=tw(199), tclick=tw(202), by=1240, ly=300)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(134) - 0.12, MUSIQUES["p04"]) if MUSIQUES.get("p04") else None)
