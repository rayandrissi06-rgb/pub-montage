#!/usr/bin/env python3
"""Pub 03 — script 3 « LA QUESTION DIRECTE ». Voix : voix off /Pub4you 9.m4a, montée dans voix.json (70 s).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p03_question/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw

# ---- accroche : la question à poser avant de signer -------------------------------------------------------------------------
P.b(0, MK(241), inn=7.0, pages=[(0, 2)], c0=(0.42, 0.5, 1.02))                                          # la signature
P.c(3, "carte", label=P.lab("paris · île-de-france", 6), title=P.rows((3, 5, 64), (6, 10, 76), box={7}),
    tmap=tw(3) + 0.05, tzone=tw(7), mx=40, **P.zone(vb=(300, 120, 560, 360), my=760))
P.c(11, "question", title=P.rows((11, 13, 64), (14, 23, 76), box={17, 20}), tq=tw(11) + 0.05, qy=1020,
    chips=[dict(text=P.words[17]["w"], ic="regle", x=90, y=1440, t=tw(17), cls="nuit"),
           dict(text=P.words[20]["w"], ic="personne", x=420, y=1440, t=tw(20), cls="nuit"),
           dict(text="livraison", ic="cle", x=720, y=1440, t=tw(23) - 0.1, cls="or")])
P.b(24, MK(39803), inn=3.0, pages=[(24, 28)], c0=(0.5, 0.45, 1.0))                                       # la réponse est vague
P.c(29, "typo", title=P.rows((29, 30, 84), (31, 36, 64), alert={32}),
    icons=[dict(name="personne", x=380, y=880, size=320, t=tw(29), sw=3.4, tout=tw(32) - 0.05),
           dict(name="personne", x=380, y=880, size=320, t=tw(32), sw=3.4, move=(220, 0), color="#8a6f2f", tout=tw(35) - 0.05),
           dict(name="personne", x=380, y=880, size=320, t=tw(35), sw=3.4, move=(220, 0), color="#d23c1c")])
P.b(37, MK(4526), inn=2.5, pages=[(37, 41)], big={40}, c0=(0.42, 0.5, 1.0))                               # elle gère tout elle-même
P.c(42, "typo", title=P.rows((42, 44, 72), (45, 47, 84), alert={43}),
    icons=[dict(name="document", x=290, y=830, size=500, t=tw(44), sw=2.6, color="#9aa0a8"),
           dict(name="croix", x=560, y=1120, size=260, t=tw(46), move=(200, -120), sw=7, color="#d23c1c")])

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(48, PH("roquette-cuisine"), wipe=True, pages=[(48, 54), (55, 60), (61, 64)], big={52, 60, 64},
    c0=(0.46, 0.5, 1.0), c1=(0.52, 0.5, 1.1))
P.c(65, "cta", title=P.rows((65, 66), (70, 72, 64), (73, 74, 80), box={74}), tbtn=tw(67), tclick=tw(69) + 0.05,
    tdoc=tw(72), tstamp=tw(74), by=740)
P.said(67, 69)

# ---- l'agitation ---------------------------------------------------------------------------------------------------------------
P.c(75, "planning", wipe=True, label=P.lab("c'est souvent là", 75), title=P.rows((75, 81, 72), alert={81}), tpan=tw(77), tslip=tw(80), py=640)
P.c(82, "metiers", mode="chaos", title=P.rows((82, 89, 64), alert={88}), tin=tw(83), tlink=tw(85), tbreak=tw(88), cy=1140)
P.b(90, MK(25592), inn=4.0, pages=[(90, 96)], big={95}, c0=(0.45, 0.5, 1.0))                   # tout gérer soi-même
P.sfx("riser", t(97) - 0.05, -5)

# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(97, "logo", wipe=True, dark=True, tlogo=tw(98) - 0.1, nosfx=True, ly=520,
    title=P.rows((100, 103, 72), box={103}, top=1300, cls="centre"))
P.said(97, 99)
P.b(104, MK(1437), inn=5.0, pages=[(104, 107)], c0=(0.5, 0.5, 1.0))                                      # les plans relus sur la table
P.c(108, "plan", title=P.rows((108, 108, 96), (109, 112, 64), box={108}), tplan=tw(108), texe=tw(109), ttech=tw(111), py=760)
P.b(113, V("v05"), inn=66.5, pages=[(113, 116)], c0=(0.44, 0.5, 1.0))                                    # le chef de chantier dirige
P.c(117, "frise", title=P.rows((117, 122, 72), box={119}), a="premier plan", b="livraison", ta=tw(118), tb=tw(122), fy=1050)
P.said(117, 122)
P.c(123, "metiers", mode="hub", title=P.rows((123, 125, 84), (126, 129, 60), box={125}), tin=tw(123) + 0.05, thub=tw(124), cy=1150)
P.c(130, "chiffre", title=P.rows((130, 131), box={131}), to=48, unit="h", ring=True, tnum=tw(131), dnum=0.7, cy=1100,
    above=dict(text=P.words[132]["w"], t=tw(132), size=56, top=880))
P.said(132, 134)
P.c(135, "chiffre", title=P.rows((135, 136, 84), box={136}), to=10, unit="ans", icon="bouclier", isize=600, iy=-30,
    iconColor="#c6a860", isw=2.0, tnum=tw(135) + 0.05, dnum=0.6, cy=1130, nsize=210)
P.c(137, "sceau", title=P.rows((137, 139, 72), (140, 143, 64), box={137}), tseal=tw(139), cy=1110,
    ring="FÉDÉRATION FRANÇAISE DU BÂTIMENT", mid="ADHÉRENT", icon="maconnerie", msize=60)

# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(144, V("v06"), inn=87.5, wipe=True, pages=[(144, 148), (149, 154)], big={152}, c0=(0.5, 0.5, 1.0))   # la mosaïque posée à la main
P.c(155, "chiffre", title=P.rows((155, 155, 72)), to=20, unit="ans", ring=True, tnum=tw(155), dnum=0.55, cy=1060,
    below=dict(text=P.words[158]["w"], t=tw(158), size=80))
P.said(156, 158)
P.b(159, PH("temple-salon"), pages=[(159, 162)], c0=(0.3, 0.55, 1.0), c1=(0.34, 0.55, 1.08))           # v3 : « nous avons réalisé un duplex » = le duplex
P.c(163, "projet", label=P.lab("paris 3ᵉ", 167), title=P.rows((163, 164, 96), (165, 170, 56), box={164}),
    photos=[dict(src=P.photo("temple-cuisine-ilot"), x=90, y=700, w=900, h=760, t=tw(163) + 0.05)])
P.c(171, "projet", title=P.rows((171, 177, 72)), merge=dict(x=330, y=820, t=tw(172), tjoin=tw(176)))
P.c(178, "projet", title=P.rows((178, 180, 80), (181, 185, 56), box={180}),
    photos=[dict(src=P.photo("temple-chantier-coffrage"), x=90, y=760, w=900, h=640, t=tw(178) + 0.05, pos="50% 40%")],
    callout=dict(text="bureau d'études", x=120, y=1330, t=tw(184)))
P.b(186, PH("augustins-portes"), pages=[(186, 190)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.46, 1.08))
P.b(191, PH("augustins-salon"), pages=[(191, 194)], c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.08)); P.pin("paris 6ᵉ", tw(191), t(195) - 0.12)   # v3 : la réalisation
P.c(195, "combles", title=P.rows((195, 197, 72), (198, 204, 52), box={197}), tdraw=tw(196), py=760,
    chips=[dict(text="immeuble classé", x=90, y=1370, t=tw(201), cls="nuit"), dict(text="île saint-louis", x=560, y=1370, t=tw(203), cls="or")])
P.c(205, "sceau", title=P.rows((205, 211, 60)), tseal=tw(207), cy=1110, ring="ARCHITECTES DES BÂTIMENTS DE FRANCE", mid="ABF",
    icon="oeil", msize=96)
P.b(212, PH("roquette-sdb"), pages=[(212, 214)], pin="paris 11ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.07))   # v3 : « des projets exigeants »
P.b(215, V("v08"), inn=33.0, pages=[(215, 218)])                                                         # le photographe au chantier livré
P.c(219, "coches", title=P.rows((219, 219, 72), top=520), items=[
    dict(text="la conception", ic="regle", y=660, h=180, t=tw(220)),
    dict(text="et du pilotage de chantier.", ic="personne", y=880, h=180, t=tw(222), size=40)])
P.said(219, 226)

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.c(227, "calendrier", wipe=True, title=P.rows((227, 231, 64), (232, 236, 56), box={231}), tcal=tw(229), tslots=tw(231),
    tfull=tw(235), py=900)
P.c(237, "fin", title=P.rows((237, 238, 60), top=930), title2=P.rows((242, 244, 52), (245, 246, 60), box={246}, top=1190),
    tlogo=tw(237) - 0.1, tbtn=tw(239), tclick=tw(241) + 0.05, by=1010, ly=300)
P.said(239, 241)

if __name__ == "__main__":
    P.build(versions("p03", pivot=P.t(97) - 0.12))
