#!/usr/bin/env python3
"""T&T Construction — pub 02 « Créa 2 : émotionnel, mini-histoire » (script.md, 2e créa : les trois entreprises). Voix : Edward
   (Epidemic Voices, fr), voix/p02_trois_entreprises.Edward.mp3 montée par kit_motion/voix_ia.py.
   usage (racine) : work/.venv/bin/python "client Rayan/T&T/pubs/p02_trois_entreprises/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, A, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, MUSIQUES
LP = lambda n: A(f"T&T Assets/PHOTO T&T/PHOTO/IMG_{n}.MOV", key=f"live{n}")
PH = lambda f, **k: A(f"T&T Assets/PHOTO T&T/PHOTO/{f}", **k)

# ---- l'histoire : vous décidez de rénover, vous appelez trois entreprises ----------------------------------------------------
P.b(0, S["decide"], inn=S.get("decide_in", 0.0), pages=[(0, 4), (5, 8), (9, 10)], big={6, 10}, pin="occitanie")             # vidéo : on ouvre en mouvement
P.c(11, "trois", title=P.rows((11, 14, 84), box={13, 14}), tin=tw(13), py=880)
P.b(15, MK(39790), inn=1.5, pages=[(15, 19)], big={18}, c0=(0.42, 0.5, 1.0))                         # la première ne rappelle jamais
P.chip("entreprise 1", tw(15), t(20) - 0.02, 90, 560, cls="nuit", ic="maison")
P.c(20, "devis", title=P.rows((20, 23, 72), (24, 26, 96), alert={26}), tdoc=tw(22), tflou=tw(25), py=780, sub="entreprise 2")
P.b(27, S["travaux"], inn=S.get("travaux_in", 0.0), pages=[(27, 31)], big={29})                    # la troisième commence les travaux…
P.chip("entreprise 3", tw(27), t(32) - 0.02, 90, 560, cls="nuit", ic="maison")
P.c(32, "agenda", title=P.rows((32, 33, 96), (34, 35, 84), alert={33}), tcal=tw(32), py=900, month="VOTRE CHANTIER",
    weeks=dict(rows=[1, 2, 3], t=tw(34), step=0.22, text="semaine"))

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(36, PH("RENOVATION FACADE 3.PNG.jpg"), wipe=True, pages=[(36, 40), (41, 46)], big={45},
    c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.07))                                                                   # un vrai projet T&T livré : la porte cintrée en pierre
P.c(47, "cta", title=P.rows((47, 48, 84), (52, 56, 60), box={56}), tbtn=tw(49), tclick=tw(51) + 0.05, tdoc=tw(54), tstamp=tw(56), by=760)
P.said(49, 51)

# ---- l'agitation : des mois perdus, le budget, la maison en chantier ---------------------------------------------------------
P.b(57, MK(28901), inn=2.0, wipe=True, pages=[(57, 57), (58, 60)], big={59}, c0=(0.5, 0.5, 1.0))               # le sablier : des mois perdus
P.c(61, "budget", title=P.rows((61, 64, 84), alert={64}), tpan=tw(61) + 0.05, tover=tw(63), by=720)
P.b(65, S["honte"], inn=S.get("honte_in", 0.0), pages=[(65, 69), (70, 76)], big={74}, c0=(0.5, 0.45, 1.0))
P.sfx("riser", t(77) - 0.05, -5)

# ---- la solution : T&T Construction, c'est l'inverse --------------------------------------------------------------------------
P.c(77, "logo", wipe=True, dark=True, tlogo=tw(78) - 0.1, nosfx=True, ly=470,
    title=P.rows((80, 81, 84), top=1110, box={81}))
P.said(77, 79)
P.c(82, "chiffre", title=P.rows((82, 85, 72), box={84}), to=48, unit="h", ring=True, tnum=tw(86) - 0.05, dnum=0.5, cy=1100)
P.said(86, 87)
P.c(88, "sceau", title=P.rows((88, 90, 84), box={90}), tseal=tw(89), cy=1100, ring="GARANTIE DÉCENNALE · T&T CONSTRUCTION ·",
    mid="DÉCENNALE", icon="bouclier", msize=50)
P.b(91, LP(3732), inn=0.0, pages=[(91, 95)], big={93}, c0=(0.5, 0.5, 1.0))                                      # le conducteur de travaux sur le chantier
P.c(96, "tel", title=P.rows((96, 98, 72), (99, 100, 96), box={100}), tphone=tw(96), tmsg=tw(98),
    photo=P.photo(PH("IMG_2194.JPG"), w=900), msg="Votre conducteur de travaux", msg2="T&T Construction", py=800)

# ---- la transition : quelqu'un qui le pilote vraiment ------------------------------------------------------------------------
P.b(101, LP(2196), inn=0.0, wipe=True, pages=[(101, 104), (105, 111)], big={110}, c0=(0.5, 0.5, 1.0),
    seq=[dict(i=105, src=LP(2194), c0=(0.5, 0.5, 1.0), xf=5)])                                                 # la benne à béton, l'équipe sur la dalle
P.c(112, "frise", title=P.rows((112, 116, 84), box={116}), a="1er jour", b="dernier jour", ica="calendrier", icb="cle",
    ta=tw(113), tb=tw(116), fy=1080)

# ---- la preuve : le conducteur de travaux -------------------------------------------------------------------------------------
P.c(117, "jalons", wipe=True, title=P.rows((117, 120, 72), box={118}), py=760, step=250, items=[
    dict(ic="personne", big="18 ans", small="a démarré", t=tw(124)),
    dict(ic="grue", big="15 M€", small="chantier de 15 millions d'euros", t=tw(130)),
    dict(ic="hopital", big="7 ans", small="a piloté la rénovation", t=tw(137))])
P.said(121, 138)
P.b(139, S["hopital"], inn=S.get("hopital_in", 0.0), pages=[(139, 144), (145, 148), (149, 151)], big={146, 151}, c0=S["hopital_c0"], c1=S["hopital_c1"])
P.b(152, LP(2746), inn=0.0, pages=[(152, 156)], big={156}, c0=(0.5, 0.5, 1.0))                                 # la camionnette T&T en route

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.c(157, "calendrier", wipe=True, title=P.rows((157, 163, 64), (164, 165, 84), box={162, 163}), tcal=tw(158), tslots=tw(162),
    slots=[[0, 2], [1, 4], [2, 1]], tfull=tw(165), py=900)
P.c(166, "fin", title=P.rows((166, 167, 64), top=820), title2=P.rows((171, 175, 52), (176, 180, 64), box={179, 180}, top=1150),
    tlogo=tw(166) - 0.1, tbtn=tw(168), tclick=tw(170) + 0.05, by=950, ly=300)
P.said(168, 170)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(77) - 0.12, MUSIQUES["p02"]) if MUSIQUES.get("p02") else None)
