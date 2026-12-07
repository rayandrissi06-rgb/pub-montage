#!/usr/bin/env python3
"""SCH Avocat (Maître Sihem Chaib Hidouci) — pub 02 « Samira et internet » : voix enregistrée « Siham 2.m4a », montée par
   kit_diag/voix.py (voix.json), mots : kit_diag/mots.py (« en visio » corrigé à l'écoute, reprises_verifiees.json).
   Récit : des heures sur internet ; Samira, son titre de séjour, des conseils qui se contredisent, trois mois perdus, la peur ->
   l'avocate, 30 minutes, des réponses claires, l'ordre des étapes, les modalités, l'appel.
   usage (racine) : work/.venv/bin/python "avocat /pubs/p02_samira/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw, e = P.t, P.tw, P.e
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import MK, MUSIQUES

# ---- accroche : des heures sur internet (vidéo en mouvement) --------------------------------------------------------------------
P.b(0, MK(25575), inn=1.0, pages=[(0, 6), (7, 11)], big={4, 10}, c0=(0.4, 0.42, 1.0), c1=(0.42, 0.42, 1.07))   # elle s'arrache les cheveux devant l'écran
P.c(12, "typo", dark=True, title=P.rows((12, 13, 150), box={13}, top=760))
P.b(14, MK(4348), inn=1.0, pages=[(14, 21)], big={20}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))     # une rue de Paris
P.b(22, MK(4145), inn=2.0, pages=[(22, 25), (26, 28)], big={22, 25, 28}, c0=(0.84, 0.5, 1.0), c1=(0.84, 0.5, 1.05))   # Paris, la tour Eiffel (à droite de l'image)
P.c(29, "question", title=P.rows((29, 38, 58), (39, 46, 64), box={36, 37, 38}, top=400), tq=tw(39), qy=1080)

# ---- elle cherche en ligne : tout et son contraire -------------------------------------------------------------------------------
P.b(47, MK(4713), inn=2.0, pages=[(47, 53), (54, 57)], big={53, 57}, c0=(0.62, 0.5, 1.0), c1=(0.62, 0.52, 1.07))   # l'ordinateur, la recherche
P.c(58, "recherche", wipe=True, title=P.rows((58, 65, 52), (66, 71, 52), box={59, 67}, top=400), sy=720, q="titre de séjour : quels documents ?",
    tq=t(58), items=[dict(t=tw(59), src="un article", ic="document", dit="Rassemblez ces documents.", verdict="ok"),
                     dict(t=tw(67), src="une vidéo", ic="video", dit="Il en faut d'autres.", verdict="non")], tclash=tw(70))
P.c(72, "recherche", nobar=True, title=P.rows((72, 81, 52), (82, 89, 52), box={73, 83}, top=400), sy=780, items=[
    dict(t=tw(73), src="un groupe de discussion", ic="equipe", dit="Mieux vaut attendre.", verdict="ok"),
    dict(t=tw(84), src="un autre", ic="bulle", dit="Déposez tout de suite !", verdict="non")], tclash=tw(88))

# ---- trois mois perdus, la peur ---------------------------------------------------------------------------------------------------
P.b(90, MK(28901), inn=1.0, pages=[(90, 93), (94, 98)], big={90, 98}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))        # le sablier
P.b(99, MK(8739), inn=1.2, pages=[(99, 104)], big={101}, c0=(0.36, 0.45, 1.0), c1=(0.37, 0.45, 1.07))              # elle a peur
P.b(105, MK(4517), inn=7.0, pages=[(105, 110), (111, 115)], big={107, 113}, c0=(0.5, 0.42, 1.0), c1=(0.5, 0.42, 1.06))   # la tête entre les mains, les papiers
P.c(116, "typo", dark=True, title=P.rows((116, 117, 130), (118, 123, 64, "doux"), top=640))
P.c(124, "typo", title=P.rows((124, 131, 84), box={131}, top=440), icon=dict(name="loupe", t=tw(127), y=1020, size=320, sw=9))
P.sfx("riser", t(132) - 0.05, -6)

# ---- l'avocate -----------------------------------------------------------------------------------------------------------------
P.c(132, "logo", wipe=True, dark=True, tlogo=tw(133) - 0.1, nosfx=True, ly=470, title=P.rows((132, 135, 84, "citation"), top=1150))
P.c(136, "chiffre", title=P.rows((136, 137, 72), (141, 141, 72), top=440), to=30, unit="min", ring=True, tnum=tw(138), dnum=0.45, cy=1120)
P.said(138, 140)
P.b(142, MK(4533), inn=4.0, pages=[(142, 148)], big={145, 148}, c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.07))        # le dossier posé sur la table
P.c(149, "typo", title=P.rows((149, 152, 60), (153, 156, 60), (157, 158, 110), box={158}, top=420), icon=dict(name="bulle", t=tw(153), y=1060, size=300, sw=9))
P.c(159, "jalons", title=P.rows((159, 164, 64), (165, 168, 76), box={168}, top=400), py=860, step=270, items=[
    dict(ic="document", big="1", small="d'abord", t=tw(163), size=96), dict(ic="fleche", big="2", small="ensuite", t=tw(165), size=96),
    dict(ic="check", big="3", small="enfin", t=tw(167), size=96)])

# ---- les modalités, l'appel ---------------------------------------------------------------------------------------------------------
P.c(169, "chiffre", title=P.rows((169, 170, 72), top=440), to=120, unit="€", tnum=t(169), dnum=0.3, cy=1080)
P.said(171, 172)
P.c(173, "coches", items=[
    dict(text="en visio", ic="visio", y=620, h=170, t=tw(173)), dict(text="par téléphone", ic="tel", y=820, h=170, t=tw(175)),
    dict(text="au cabinet", ic="cabinet", y=1020, h=170, t=tw(178))])
P.said(173, 179)
P.c(180, "semaine", title=P.rows((180, 183, 72), (184, 186, 72), box={186}, top=440), py=900, tin=tw(180),
    marks=[dict(k=0, t=tw(181), kind="ok"), dict(k=1, t=tw(181) + 0.12, kind="ok"), dict(k=3, t=tw(183) - 0.12, kind="ok"), dict(k=4, t=tw(183), kind="ok"),
           dict(k=2, t=tw(186), kind="x")])
P.c(187, "fin", title=P.rows((187, 188, 72), (189, 192, 56), top=980), tlogo=tw(187) - 0.1, tbtn=tw(188), tclick=tw(191), by=1240, ly=300)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(132) - 0.12, MUSIQUES["p02"]) if MUSIQUES.get("p02") else None)
