#!/usr/bin/env python3
"""Pub 01 — script 1 « RATIONNEL » (le pilotage). Voix : voix off /Pub4you 7.m4a, montée dans voix.json (87 s).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p01_pilotage/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw

# ---- accroche : un projet, Paris, le critère oublié, le pilotage ------------------------------------------------------------
P.b(0, V("v04"), inn=9.5, pages=[(0, 4), (5, 6), (7, 9)], c0=(0.5, 0.55, 1.0))   # v3b : on ouvre sur une vidéo en mouvement (l'artisan, le parquet vitrifié), jamais sur une photo
P.c(10, "carte", label=P.lab("paris · île-de-france", 10), title=P.rows((10, 11), (12, 14, 72), box={11}),
    tmap=tw(10) + 0.04, tzone=tw(11), mx=40, **P.zone(vb=(300, 120, 560, 360), my=760))
P.c(15, "typo", title=P.rows((15, 19), (20, 25, 64), box={19}),
    icons=[dict(name="contrat", x=270, y=800, size=520, t=tw(16), sw=3.0),
           dict(name="loupe", x=520, y=1040, size=320, t=tw(22), move=(160, 140), sw=5.0, color="#8a6f2f")])
P.b(26, MK(241), inn=4.0, pages=[(26, 28)], c0=(0.38, 0.5, 1.0))                                                    # la signature d'un contrat
P.b(29, MK(4533), inn=4.0, pages=[(29, 32), (33, 37)], big={31, 35}, c0=(0.6, 0.5, 1.0))     # « coûte le plus cher » : les comptes (v3, au lieu de l'homme effaré)
P.c(38, "typo", wipe=True, label=P.lab("le critère", 38, top=640), title=P.rows((38, 39, 150), box={39}, top=720))
P.sfx("riser_short", tw(38) - 0.2, -6); P.sfx("impact", tw(39), -6)

# ---- le problème : retards, budget, corps de métier ---------------------------------------------------------------------------
P.c(40, "planning", label=P.lab("un chantier mal suivi", 40), title=P.rows((40, 43, 80), (44, 46, 72), alert={46}),
    tpan=tw(41), tslip=tw(46), py=720)
P.c(47, "budget", title=P.rows((47, 50, 84), alert={50}), tpan=tw(47) + 0.05, tover=tw(50), by=700)
P.c(51, "metiers", mode="chaos", title=P.rows((51, 55, 76), (56, 62, 56)), tin=tw(53), tlink=tw(56), tbreak=tw(59), cy=1160)

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(63, PH("temple-salle-a-manger"), wipe=True, pages=[(63, 67), (68, 73)], big={72}, c0=(0.42, 0.55, 1.0), c1=(0.5, 0.55, 1.08))
P.c(74, "cta", title=P.rows((74, 75), (79, 81, 64), (82, 83, 80), box={83}), tbtn=tw(76), tclick=tw(78) + 0.05,
    tdoc=tw(81), tstamp=tw(83), by=740)
P.said(76, 78)

# ---- l'agitation : envergure, retards, facture, trop tard -----------------------------------------------------------------
P.b(84, V("v02"), inn=21.5, wipe=True, pages=[(84, 86), (87, 89)])                            # le grand haussmannien vide
P.b(90, MK(4517), inn=1.0, pages=[(90, 95), (96, 99)], c0=(0.42, 0.5, 1.0))
P.c(100, "facture", title=P.rows((100, 102, 80), (103, 104, 80), alert={102}), tdoc=tw(100), tadd=tw(102), py=700)
P.b(105, MK(39790), inn=1.5, pages=[(105, 107), (108, 111)], big={110}, c0=(0.42, 0.5, 1.0))
P.b(112, MK(28901), inn=3.0, pages=[(112, 115)], big={114}, c0=(0.5, 0.5, 1.0))
P.sfx("riser", t(116) - 0.05, -5)

# ---- la solution : Diagonales Rénovation ------------------------------------------------------------------------------------
P.c(116, "logo", wipe=True, dark=True, tlogo=tw(117) - 0.1, nosfx=True); P.said(116, 118)
P.c(119, "metiers", mode="pile", names=["plomberie", "electricite", "maconnerie", "menuiserie", "peinture"],
    title=P.rows((119, 123, 60), (124, 125, 84), (126, 131, 56)), tin=tw(126) - 0.25, tstrike=tw(131), cy=1160)
P.b(132, MK(1439), inn=4.5, pages=[(132, 134), (135, 139)], c0=(0.27, 0.5, 1.0))                                   # les plans sur la table
P.c(140, "plan", title=P.rows((140, 140, 96), (141, 144, 60), (145, 150, 52), box={140}), tplan=tw(140),
    texe=tw(141), ttech=tw(143), thammer=tw(148) + 0.05, py=840)
P.c(151, "chiffre", title=P.rows((151, 152), box={152}), to=48, unit="h", ring=True, tnum=tw(152), dnum=0.7, cy=1100,
    above=dict(text=P.words[153]["w"], t=tw(153), size=56, top=880))
P.said(153, 155)
P.b(156, V("v05"), inn=66.5, pages=[(156, 158)], c0=(0.44, 0.5, 1.0))                               # le chef de chantier dirige l'électricien
P.b(159, V("v07"), inn=8.0, pages=[(159, 163)], big={160})                    # l'artisan pose la cuisine
P.c(164, "chiffre", title=P.rows((164, 165, 84), box={165}), to=10, unit="ans", icon="bouclier", isize=600, iy=-30,
    iconColor="#c6a860", isw=2.0, tnum=tw(164) + 0.05, dnum=0.6, cy=1130, nsize=210)
P.c(166, "tel", title=P.rows((166, 167, 84), (168, 171, 60), box={167}), tphone=tw(166) + 0.1, tmsg=tw(169),
    photo=P.frame_of("v08", 9.0), msg="Compte rendu de chantier", msg2="suivi structuré", py=780)

# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(172, PH("augustins-chantier-pinceau"), wipe=True, pages=[(172, 176), (177, 183)], big={181},
    c0=(0.5, 0.38, 1.0), c1=(0.5, 0.42, 1.08))                                                 # les décors repris au pinceau
P.c(184, "chiffre", title=P.rows((184, 184, 72)), to=20, unit="ans", ring=True, tnum=tw(185) - 0.1, dnum=0.6, cy=1060,
    below=dict(text=P.words[187]["w"], t=tw(187), size=80))
P.said(185, 187)
P.c(188, "sceau", title=P.rows((188, 190, 72), (191, 196, 52), box={190}), tseal=tw(193), cy=1110,
    ring="FÉDÉRATION FRANÇAISE DU BÂTIMENT", mid="ADHÉRENT", icon="maconnerie", msize=60)
# v3 : « de nombreux projets à Paris et en Île-de-France » = un défilé plein écran de réalisations, chacune avec son lieu
P.b(197, PH("legendre-cuisine"), pin="paris 17ᵉ", pages=[(197, 199), (200, 202), (203, 204), (205, 207)],
    c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.06), seq=[
    dict(i=200, src=PH("roquette-sdb"), pin="paris 11ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06)),
    dict(i=203, src=PH("theatre-verriere"), pin="paris 15ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06)),
    dict(i=205, src=PH("maison94-escalier"), pin="val-de-marne", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06))])
P.c(208, "projet", label=P.lab("paris 3ᵉ", 212), title=P.rows((208, 209, 96), (210, 215, 56), box={208}),
    photos=[dict(src=P.photo("temple-salon-poutres"), x=90, y=700, w=900, h=760, t=tw(208) + 0.05)])
P.c(216, "projet", title=P.rows((216, 221, 72)), merge=dict(x=330, y=820, t=tw(217), tjoin=tw(220)))
P.c(222, "projet", title=P.rows((222, 224, 80), (225, 229, 56), box={224}),
    photos=[dict(src=P.photo("temple-chantier-ouvertures"), x=90, y=760, w=900, h=640, t=tw(222) + 0.05)],
    callout=dict(text="bureau d'études", x=120, y=1330, t=tw(228)))
P.b(230, PH("augustins-salon"), pages=[(230, 233), (234, 237)], c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.06),
    seq=[dict(i=234, src=PH("augustins-cheminee"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.46, 1.07))])     # v3 : la réalisation, pas le chantier
P.pin("paris 6ᵉ", tw(234), t(238) - 0.12)
P.c(238, "combles", title=P.rows((238, 240, 72), (241, 247, 52), box={240}), tdraw=tw(239), py=760,
    chips=[dict(text="immeuble classé", x=90, y=1370, t=tw(244), cls="nuit"), dict(text="île saint-louis", x=560, y=1370, t=tw(246), cls="or")])
P.c(248, "sceau", title=P.rows((248, 254, 60)), tseal=tw(250), cy=1110, ring="ARCHITECTES DES BÂTIMENTS DE FRANCE", mid="ABF",
    icon="oeil", msize=96)
P.b(255, V("v08"), inn=33.4, pages=[(255, 259)])                                             # le photographe shoote le chantier livré
P.b(260, PH("suffren-cuisine"), pages=[(260, 263)], c0=(0.55, 0.5, 1.0), c1=(0.52, 0.5, 1.07))   # v3b : une vraie réalisation (le coin de quartz ne disait rien)
P.c(264, "coches", title=P.rows((264, 264, 80), top=500), items=[
    dict(text="au budget,", ic="euro", y=640, h=170, t=tw(265)), dict(text="aux délais", ic="horloge", y=850, h=170, t=tw(267)),
    dict(text="et à la qualité.", ic="oeil", y=1060, h=170, t=tw(269))])
P.said(265, 272)

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.c(273, "calendrier", wipe=True, title=P.rows((273, 277, 64), (278, 282, 56), box={277}), tcal=tw(275), tslots=tw(277),
    tfull=tw(281), py=900)
P.c(283, "fin", title=P.rows((283, 284, 60), top=930), title2=P.rows((288, 290, 52), (291, 294, 60), box={292}, top=1190),
    tlogo=tw(283) - 0.1, tbtn=tw(285), tclick=tw(287) + 0.05, by=1010, ly=300)
P.said(285, 287)

if __name__ == "__main__":
    P.build(versions("p01", pivot=P.t(116) - 0.12))
