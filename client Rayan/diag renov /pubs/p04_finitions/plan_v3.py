#!/usr/bin/env python3
"""Pub 04 — script 4 « DESIGN & FINITIONS ». Voix : voix off /Pub4you 10.m4a, montée dans voix.json (79 s).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p04_finitions/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw

# ---- accroche : le haut de gamme se pense jusque dans le détail -----------------------------------------------------------
P.b(0, V("v06"), inn=89.5, pages=[(0, 4), (5, 10)], big={2, 9}, c0=(0.5, 0.55, 1.0),                    # v3b : on ouvre sur des vidéos (la mosaïque posée à la main,
    seq=[dict(i=5, src=MK(4348), inn=3.0, c0=(0.55, 0.5, 1.0), xf=0)])                                   #  puis une rue haussmannienne), jamais sur une photo
P.c(11, "typo", title=P.rows((11, 14, 84), box={12, 14}),
    icons=[dict(name="marteau", x=120, y=820, size=380, t=tw(12), sw=3.0),
           dict(name="maconnerie", x=580, y=820, size=380, t=tw(14), sw=3.0, color="#8a6f2f")])
P.said(12, 14)
P.b(15, PH("roquette-robinet"), pages=[(15, 18), (19, 22)], big={21}, c0=(0.5, 0.42, 1.0), c1=(0.5, 0.4, 1.12))   # le robinet en laiton
P.sfx("riser_short", tw(21) - 0.2, -8)

# ---- le problème -----------------------------------------------------------------------------------------------------------------
P.b(23, MK(4714), inn=1.5, pages=[(23, 27), (28, 29)], c0=(0.62, 0.45, 1.0))                               # elle, soucieuse
P.c(30, "duo", title=P.rows((30, 37, 64), (38, 42, 80), alert={40, 42}), items=[
    dict(text=P.words[35]["w"], ic="marteau", ok=True, x=90, y=860, t=tw(35), tmark=tw(35) + 0.25),
    dict(text="reconstruire", ic="maconnerie", ok=True, x=560, y=860, t=tw(37), tmark=tw(37) + 0.25),
    dict(text=P.words[40]["w"], ic="regle", ok=False, x=90, y=1190, t=tw(40), tmark=tw(40) + 0.2),
    dict(text="finir", ic="oeil", ok=False, x=560, y=1190, t=tw(42), tmark=tw(42) + 0.15)])
P.c(43, "finitions", title=P.rows((43, 45, 76), alert={45}), tgrid=tw(43), tbad=tw(45), py=760)
P.b(46, MK(4533), inn=4.0, pages=[(46, 48), (49, 55)], big={48, 54}, c0=(0.6, 0.5, 1.0))                        # les comptes à la calculatrice

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(56, PH("fontaine-cuisine-large"), wipe=True, pages=[(56, 60), (61, 66)], big={65}, c0=(0.42, 0.5, 1.0), c1=(0.5, 0.5, 1.08))
P.c(67, "cta", title=P.rows((67, 68), (72, 74, 64), (75, 76, 80), box={76}), tbtn=tw(69), tclick=tw(71) + 0.05,
    tdoc=tw(74), tstamp=tw(76), by=740)
P.said(69, 71)

# ---- l'agitation ---------------------------------------------------------------------------------------------------------------
P.b(77, MK(4513), inn=1.5, wipe=True, pages=[(77, 78), (79, 83)], c0=(0.5, 0.45, 1.0))
P.c(84, "facture", title=P.rows((84, 89, 64), (90, 95, 52), alert={89}), tdoc=tw(84), tadd=tw(88), py=740)
P.sfx("riser", t(96) - 0.05, -5)

# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(96, "logo", wipe=True, dark=True, tlogo=tw(97) - 0.1, nosfx=True); P.said(96, 98)
P.b(99, PH("theatre-sejour"), pages=[(99, 100), (101, 104)], big={100, 104}, c0=(0.5, 0.5, 1.0), c1=(0.46, 0.5, 1.08))
P.b(105, V("v07"), inn=14.5, pages=[(105, 108)], c0=(0.5, 0.5, 1.0))                                      # le laser sur le plan en quartz
# v3 : cuisines et salles de bains montrées en vrai, plein écran
P.b(109, PH("suffren-ilot"), pages=[(109, 112), (113, 115), (116, 120)], big={115, 118}, c0=(0.5, 0.5, 1.0), c1=(0.53, 0.5, 1.07), seq=[
    dict(i=118, src=PH("roquette-sdb-vasque"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.43, 1.06))])
P.b(121, PH("montaigne-04-reseaux"), pages=[(121, 122), (123, 126)], big={126}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08))   # les réseaux, sous la faïence
P.c(127, "coches", title=P.rows((131, 133, 80), top=1120), items=[
    dict(text="conseil esthétique", ic="oeil", y=600, h=180, t=tw(127)),
    dict(text="et technique", ic="regle", y=820, h=180, t=tw(129))])
P.said(127, 130)
P.b(134, V("v05"), inn=66.5, pages=[(134, 136)], c0=(0.44, 0.5, 1.0))                                    # le chef de chantier dirige
P.b(137, PH("augustins-miroir"), pages=[(137, 140)], c0=(0.5, 0.42, 1.0), c1=(0.5, 0.45, 1.08))          # v3b : « chaque détail » = trumeau et cheminée (le bouton ne se lisait pas)
P.c(141, "chiffre", title=P.rows((141, 142), box={142}), to=48, unit="h", ring=True, tnum=tw(142), dnum=0.7, cy=1100,
    above=dict(text=P.words[143]["w"], t=tw(143), size=56, top=880))
P.said(143, 145)
P.c(146, "chiffre", title=P.rows((146, 147, 84), box={147}), to=10, unit="ans", icon="bouclier", isize=600, iy=-30,
    iconColor="#c6a860", isw=2.0, tnum=tw(146) + 0.05, dnum=0.6, cy=1130, nsize=210)

# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(148, PH("augustins-chantier-frise"), wipe=True, pages=[(148, 150), (151, 155)], big={150, 155},
    c0=(0.5, 0.42, 1.0), c1=(0.5, 0.45, 1.08))                                                            # la frise peinte reprise
P.c(156, "chiffre", title=P.rows((156, 156, 72)), to=20, unit="ans", ring=True, tnum=tw(156), dnum=0.5, cy=1060,
    below=dict(text=P.words[159]["w"], t=tw(159), size=80))
P.said(157, 159)
P.c(160, "sceau", title=P.rows((160, 162, 72), (163, 168, 52), box={162}), tseal=tw(165), cy=1110,
    ring="FÉDÉRATION FRANÇAISE DU BÂTIMENT", mid="ADHÉRENT", icon="maconnerie", msize=60)
P.b(169, PH("temple-salon"), pages=[(169, 172)], c0=(0.3, 0.55, 1.0), c1=(0.34, 0.55, 1.07))             # v3b : « nous avons réalisé un duplex » = le duplex
P.c(173, "projet", label=P.lab("paris 3ᵉ", 177), title=P.rows((173, 174, 96), (175, 180, 56), box={174}),
    photos=[dict(src=P.photo("temple-sdb-douche"), x=90, y=700, w=900, h=760, t=tw(173) + 0.05)])
P.c(181, "projet", title=P.rows((181, 187, 72)), merge=dict(x=330, y=820, t=tw(182), tjoin=tw(186)))
P.c(188, "projet", title=P.rows((188, 190, 80), (191, 195, 56), box={190}),
    photos=[dict(src=P.photo("temple-chantier-ouvertures"), x=90, y=760, w=900, h=640, t=tw(188) + 0.05)],
    callout=dict(text="bureau d'études", x=120, y=1330, t=tw(194)))
P.b(196, PH("augustins-mosaique-vasque"), pages=[(196, 200)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.08))
P.b(201, PH("augustins-cuisine-lumiere"), pages=[(201, 204)], c0=(0.5, 0.5, 1.0), c1=(0.55, 0.5, 1.08))
P.pin("paris 6ᵉ", tw(201), t(205) - 0.12)
P.c(205, "combles", title=P.rows((205, 207, 72), (208, 214, 52), box={207}), tdraw=tw(206), py=760,
    chips=[dict(text="immeuble classé", x=90, y=1370, t=tw(211), cls="nuit"), dict(text="île saint-louis", x=560, y=1370, t=tw(213), cls="or")])
P.c(215, "sceau", title=P.rows((215, 221, 60)), tseal=tw(217), cy=1110, ring="ARCHITECTES DES BÂTIMENTS DE FRANCE", mid="ABF",
    icon="oeil", msize=96)
# v3 : « des réalisations où la conception, la qualité des finitions… » = des réalisations et leurs détails
P.b(222, PH("clignancourt-lineaire"), pages=[(222, 226)], pin="paris 18ᵉ", c0=(0.56, 0.5, 1.0), c1=(0.53, 0.5, 1.06),
    seq=[dict(i=225, src=PH("temple-escalier"), pin="paris 3ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07))])
P.b(227, PH("roquette-douche-laiton"), pages=[(227, 230)], pin="paris 11ᵉ", c0=(0.5, 0.4, 1.0), c1=(0.5, 0.37, 1.08))
P.b(231, MK(1437), inn=8.0, pages=[(231, 236)], big={236}, c0=(0.5, 0.5, 1.0))                          # v3b : « la maîtrise technique » = les plans (la poutre rouillée était moche)

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.c(237, "calendrier", wipe=True, title=P.rows((237, 241, 64), (242, 246, 56), box={241}), tcal=tw(239), tslots=tw(241),
    tfull=tw(245), py=900)
P.c(247, "fin", title=P.rows((247, 248, 60), top=930), title2=P.rows((252, 254, 52), (255, 258, 60), box={256}, top=1190),
    tlogo=tw(247) - 0.1, tbtn=tw(249), tclick=tw(251) + 0.05, by=1010, ly=300)
P.said(249, 251)

if __name__ == "__main__":
    P.build(versions("p04", pivot=P.t(96) - 0.12))
