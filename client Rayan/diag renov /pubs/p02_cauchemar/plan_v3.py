#!/usr/bin/env python3
"""Pub 02 — script 2 « ÉMOTIONNEL » (le cauchemar). Voix : voix off /Pub4you 8.m4a, montée dans voix.json (78 s).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p02_cauchemar/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw

# ---- accroche : un projet à Paris qui tourne au cauchemar -------------------------------------------------------------------
P.b(0, V("v07"), inn=16.5, pages=[(0, 3), (4, 6)], c0=(0.5, 0.5, 1.0))                                # v3b : on ouvre sur une vidéo (le laser sur le quartz)
P.b(7, MK(4145), inn=2.0, pages=[(7, 11)], c0=(0.84, 0.5, 1.0), c1=(0.82, 0.5, 1.05))                   # Paris en accéléré (vidéo dans l'accroche)
P.b(12, MK(4504), inn=2.5, pages=[(12, 16)], big={14}, c0=(0.6, 0.45, 1.0))                             # le couple qui se dispute
P.c(17, "appels", title=P.rows((17, 18, 84), (19, 19, 84), alert={19}), tphone=tw(17) + 0.05, tcalls=tw(18), py=720)
P.b(20, MK(28902), inn=1.0, pages=[(20, 23)], c0=(0.5, 0.5, 1.0))                                       # le réveil
P.c(24, "budget", title=P.rows((24, 27, 84), (28, 29, 64), alert={27}), tpan=tw(24) + 0.05, tover=tw(27), by=740)

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(30, PH("suffren-tablee"), wipe=True, pages=[(30, 34), (35, 40)], big={39}, c0=(0.42, 0.55, 1.0), c1=(0.5, 0.55, 1.08))
P.c(41, "cta", title=P.rows((41, 42), (46, 48, 64), (49, 50, 80), box={50}), tbtn=tw(43), tclick=tw(45) + 0.05,
    tdoc=tw(48), tstamp=tw(50), by=740)
P.said(43, 45)

# ---- l'agitation : on repousse, on se trompe d'entreprise, aucun pilotage ---------------------------------------------------
P.b(51, MK(4737), inn=1.0, wipe=True, pages=[(51, 53), (54, 55)], c0=(0.6, 0.45, 1.0))                  # le couple soucieux
P.b(56, MK(4534), inn=1.0, pages=[(56, 58)], c0=(0.45, 0.5, 1.0))                                       # elle repousse
P.c(59, "typo", title=P.rows((59, 61, 64), (62, 65, 84), alert={64}),
    icons=[dict(name="contrat", x=270, y=780, size=520, t=tw(60), sw=3.0),
           dict(name="croix", x=600, y=1100, size=240, t=tw(64), move=(200, -120), sw=7, color="#d23c1c")])
P.c(66, "metiers", mode="chaos", title=P.rows((66, 70, 72), (71, 74, 60), alert={70}), tin=tw(67), tlink=tw(70) - 0.2, tbreak=tw(73), cy=1170)
P.c(75, "typo", title=P.rows((75, 77, 130), box={77}, top=700), label=P.lab("aucun vrai", 75, top=620))
P.sfx("riser", t(78) - 0.05, -5); P.sfx("impact", tw(77), -7)

# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(78, "logo", wipe=True, dark=True, tlogo=tw(79) - 0.1, nosfx=True); P.said(78, 80)
P.c(81, "metiers", mode="file", title=P.rows((81, 85, 60), (86, 90, 76), box={86}), tin=tw(86) - 0.3, tq=tw(88), cy=1150)
P.c(91, "metiers", mode="cote", title=P.rows((91, 95, 72), (96, 100, 60), box={95}), tin=tw(93), tstrike=tw(99), cy=1150)
P.c(101, "metiers", mode="hub", title=P.rows((101, 103, 84), (104, 109, 60), box={103}), tin=tw(101) + 0.05, thub=tw(102), cy=1150)
P.c(110, "chiffre", title=P.rows((110, 111), box={111}), to=48, unit="h", ring=True, tnum=tw(111), dnum=0.7, cy=1100,
    above=dict(text=P.words[112]["w"], t=tw(112), size=56, top=880))
P.said(112, 114)
P.c(115, "chiffre", title=P.rows((115, 116, 84), box={116}), to=10, unit="ans", icon="bouclier", isize=600, iy=-30,
    iconColor="#c6a860", isw=2.0, tnum=tw(115) + 0.05, dnum=0.6, cy=1130, nsize=210)
P.c(117, "bilingue", title=P.rows((117, 118, 84), (119, 119, 64), (120, 125, 56), box={118}), tfr=tw(119), ten=tw(119) + 0.3,
    tglobe=tw(120), gy=1000)

# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(126, PH("augustins-chantier-decor"), wipe=True, pages=[(126, 130), (131, 138)], big={136},
    c0=(0.5, 0.4, 1.0), c1=(0.5, 0.44, 1.08))                                                            # les décors peints repris
P.c(139, "chiffre", title=P.rows((139, 139, 72)), to=20, unit="ans", ring=True, tnum=tw(139), dnum=0.55, cy=1060,
    below=dict(text=P.words[142]["w"], t=tw(142), size=80))
P.said(140, 142)
P.c(143, "sceau", title=P.rows((143, 145, 72), (146, 151, 52), box={145}), tseal=tw(148), cy=1110,
    ring="FÉDÉRATION FRANÇAISE DU BÂTIMENT", mid="ADHÉRENT", icon="maconnerie", msize=60)
# v3 : « de nombreux projets à Paris et en Île-de-France » = un défilé plein écran de réalisations, chacune avec son lieu
P.b(152, PH("clignancourt-sejour"), pin="paris 18ᵉ", pages=[(152, 154), (155, 157), (158, 159), (160, 162)],
    c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.06), seq=[
    dict(i=155, src=PH("fontaine-cuisine-large"), pin="paris 11ᵉ", c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.06)),
    dict(i=158, src=PH("theatre-verriere-soir"), pin="paris 15ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06)),
    dict(i=160, src=PH("maison94-sejour"), pin="val-de-marne", c0=(0.45, 0.5, 1.0), c1=(0.47, 0.5, 1.06))])
P.c(163, "projet", label=P.lab("paris 3ᵉ", 170), title=P.rows((163, 167, 72), (168, 173, 56), box={166}),
    photos=[dict(src=P.photo("temple-entree"), x=90, y=740, w=900, h=720, t=tw(163) + 0.05, pos="50% 60%")])
P.b(174, PH("temple-escalier"), pages=[(174, 179)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.08))           # v3b : l'escalier qui réunit les deux niveaux
P.c(180, "projet", title=P.rows((180, 182, 80), (183, 187, 56), box={182}),
    photos=[dict(src=P.photo("temple-chantier-portique"), x=90, y=760, w=900, h=640, t=tw(180) + 0.05)],
    callout=dict(text="bureau d'études", x=120, y=1330, t=tw(186)))
P.b(188, PH("augustins-cheminee"), pages=[(188, 191)], c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.08))
P.b(192, PH("augustins-parquet"), pages=[(192, 195)], c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.1))
P.pin("paris 6ᵉ", tw(192), t(196) - 0.12)
P.c(196, "combles", title=P.rows((196, 198, 72), (199, 205, 52), box={198}), tdraw=tw(197), py=760,
    chips=[dict(text="immeuble classé", x=90, y=1370, t=tw(202), cls="nuit"), dict(text="île saint-louis", x=560, y=1370, t=tw(204), cls="or")])
P.c(206, "sceau", title=P.rows((206, 212, 60)), tseal=tw(208), cy=1110, ring="ARCHITECTES DES BÂTIMENTS DE FRANCE", mid="ABF",
    icon="oeil", msize=96)
P.c(213, "typo", title=P.rows((213, 214, 120), box={214}, top=760))
P.b(215, MK(1437), inn=5.0, pages=[(215, 218)], c0=(0.5, 0.5, 1.0))                                      # « avec méthode » : les plans relus (le laser ouvre déjà la pub)
P.c(219, "frise", title=P.rows((219, 224, 72), box={221, 224}), a=P.words[221]["w"], b="livraison", ta=tw(221), tb=tw(224), fy=1050)
P.said(219, 224)

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.c(225, "calendrier", wipe=True, title=P.rows((225, 229, 64), (230, 234, 56), box={229}), tcal=tw(227), tslots=tw(229),
    tfull=tw(233), py=900)
P.c(235, "fin", title=P.rows((235, 236, 60), top=930), title2=P.rows((240, 242, 52), (243, 246, 60), box={244}, top=1190),
    tlogo=tw(235) - 0.1, tbtn=tw(237), tclick=tw(239) + 0.05, by=1010, ly=300)
P.said(237, 239)

if __name__ == "__main__":
    P.build(versions("p02", pivot=P.t(78) - 0.12))
