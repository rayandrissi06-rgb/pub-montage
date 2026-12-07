#!/usr/bin/env python3
"""Pub 04 — script 4 « DESIGN & FINITIONS ». Voix : voix off /Pub4you 10.m4a, montée dans voix.json (79 s).
   v4 (2026-11-04, « pas performé sur Meta ») : « moins de motion design, plus de visuel, qu'on voie plus les travaux finis ».
   Cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; chiffres et preuves sur des RÉALISATIONS
   finies (vidéos et photos de reportage, lieu affiché s'il est vérifié) ; vidéos de chantier pour la méthode ; Mixkit pour les
   problèmes. v3 : plan_v3.py.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p04_finitions/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée

# ---- accroche : le haut de gamme se pense jusque dans le détail -----------------------------------------------------------
P.b(0, V("v06"), inn=89.5, pages=[(0, 4), (5, 10)], big={2, 9}, c0=(0.5, 0.55, 1.0),                    # la mosaïque posée à la main,
    seq=[dict(i=5, src=MK(4348), inn=3.0, c0=(0.55, 0.5, 1.0), xf=0)])                                   #  puis une rue haussmannienne
P.b(11, V("v10"), inn=2.0, pages=[(11, 14)], big={12}, c0=(0.5, 0.5, 1.0))                              # « démolir puis reconstruire » : la façade qu'on ouvre
P.b(15, V("v04"), inn=8.5, pages=[(15, 18), (19, 22)], big={21}, c0=(0.5, 0.55, 1.0))                   # le moindre détail : le parquet vitrifié à la main
P.sfx("riser_short", tw(21) - 0.2, -8)
# ---- le problème -----------------------------------------------------------------------------------------------------------------
P.b(23, MK(4714), inn=1.5, pages=[(23, 27), (28, 29)], c0=(0.62, 0.45, 1.0))                               # elle, soucieuse
P.b(30, MK(4517), inn=5.0, pages=[(30, 34), (35, 37), (38, 42)], big={32, 35, 40}, c0=(0.42, 0.5, 1.0),                   # « des entreprises qui savent démolir et reconstruire »
    seq=[dict(i=38, src=MK(4737), inn=1.0, c0=(0.6, 0.45, 1.0))])                                         # « mais pas concevoir ni finir »
P.b(43, MK(4508), inn=1.0, pages=[(43, 45)], big={45}, c0=(0.5, 0.45, 1.0))                               # « des finitions approximatives »
P.b(46, MK(4533), inn=4.0, pages=[(46, 48), (49, 55)], big={48, 54}, c0=(0.6, 0.5, 1.0))                  # les comptes à la calculatrice
# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(56, PH("fontaine-cuisine-large"), wipe=True, pin="paris 11ᵉ", pages=[(56, 60), (61, 66)], big={65}, c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.07))   # le parquet livré
P.c(67, "cta", title=P.rows((67, 68), (72, 74, 64), (75, 76, 80), box={76}), tbtn=tw(69), tclick=tw(71) + 0.05,
    tdoc=tw(74), tstamp=tw(76), by=740)
P.said(69, 71)
# ---- l'agitation ---------------------------------------------------------------------------------------------------------------
P.b(77, MK(4513), inn=1.5, wipe=True, pages=[(77, 78), (79, 83)], c0=(0.5, 0.45, 1.0))
P.b(84, MK(4526), inn=1.0, pages=[(84, 89), (90, 95)], big={88, 93}, c0=(0.45, 0.5, 1.0))                  # « plus cher à corriger qu'à bien réaliser »
P.sfx("riser", t(96) - 0.05, -5)
# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(96, "logo", wipe=True, dark=True, tlogo=tw(97) - 0.1, nosfx=True); P.said(96, 98)
P.b(99, PH("theatre-sejour"), pin="paris 15ᵉ", pages=[(99, 100), (101, 104)], big={100, 104}, c0=(0.5, 0.5, 1.0), c1=(0.46, 0.5, 1.08))   # l'architecture d'intérieur
P.b(105, V("v07"), inn=14.5, pages=[(105, 108)], c0=(0.5, 0.5, 1.0))                                      # le laser sur le plan en quartz
# cuisines et salles de bains, livrées
P.b(109, V("v15"), inn=14.5, pages=[(109, 112), (113, 115), (116, 120)], big={115, 118}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), seq=[
    dict(i=118, src=V("v08"), inn=8.3, pin="paris 6ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])          # la cuisine livrée, puis la douche en mosaïque
P.b(121, V("v06"), inn=60.0, pages=[(121, 122), (123, 126)], big={126}, c0=(0.5, 0.5, 1.0))              # l'étanchéité de la douche, avant la faïence
P.b(127, V("v15"), inn=5.5, pages=[(127, 128), (129, 133)], big={128, 130}, c0=(0.5, 0.5, 1.0))          # « dès la conception » : le plan devant la cuisine
P.b(134, V("v05"), inn=66.5, pages=[(134, 136)], c0=(0.44, 0.5, 1.0))                                    # le chef de chantier dirige
P.b(137, PH("augustins-miroir"), pin="paris 6ᵉ", pages=[(137, 140)], c0=(0.5, 0.42, 1.0), c1=(0.5, 0.45, 1.08))   # « chaque détail » : trumeau et cheminée
P.b(141, PH("legendre-cuisine"), pin="paris 17ᵉ", pages=[(141, 145)], big={144}, **KB)                    # « devis clair sous 48 heures »
P.b(146, PH("roquette-sdb-vasque"), pin="paris 11ᵉ", pages=[(146, 147)], big={147}, **KB)                 # « garantie décennale »
# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(148, PH("augustins-salon"), wipe=True, pin="paris 6ᵉ", pages=[(148, 150), (151, 155)], big={150, 155}, c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.07))   # le parquet livré
P.b(156, PH("theatre-verriere"), pin="paris 15ᵉ", pages=[(156, 159)], big={157}, **KB)                    # « 20 ans d'expérience »
P.b(160, PH("clignancourt-lineaire"), pin="paris 18ᵉ", pages=[(160, 162), (163, 168)], big={162, 165}, c0=(0.56, 0.5, 1.0), c1=(0.53, 0.5, 1.07))   # « la FFB »
# le duplex du 3ᵉ : ses photos (aucune vidéo de ce chantier, jamais celles d'un autre)
P.b(169, PH("temple-salon"), pages=[(169, 174)], big={173}, c0=(0.3, 0.55, 1.0), c1=(0.34, 0.55, 1.07))
P.b(175, PH("temple-sdb-douche"), pin="paris 3ᵉ", pages=[(175, 180), (181, 187)], big={177, 184}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.07),
    seq=[dict(i=181, src=PH("temple-escalier"), pin="paris 3ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07))])
P.b(188, PH("temple-chantier-portique"), pages=[(188, 190), (191, 195)], big={190}, **KB)
P.chip("bureau d'études", tw(194), t(196) - 0.1, 120, 700, cls="nuit", check=True)
P.b(196, PH("augustins-mosaique-vasque"), pin="paris 6ᵉ", pages=[(196, 200)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.08))   # l'haussmannien restauré
P.b(201, PH("augustins-cuisine-lumiere"), pin="paris 6ᵉ", pages=[(201, 204)], c0=(0.5, 0.5, 1.0), c1=(0.55, 0.5, 1.08))
P.b(205, MK(4329), inn=2.0, pin="île saint-louis", pages=[(205, 207), (208, 214)], big={207, 212}, c0=(0.5, 0.5, 1.0))   # la Seine, Notre-Dame : à côté de l'île
P.b(215, MK(4145), inn=6.0, pages=[(215, 221)], big={218}, c0=(0.84, 0.5, 1.0), c1=(0.82, 0.5, 1.05))      # Paris
# « des réalisations où la conception, la qualité des finitions et la maîtrise technique sont essentielles »
P.b(222, PH("maison94-sejour"), pin="val-de-marne", pages=[(222, 226)], c0=(0.45, 0.5, 1.0), c1=(0.47, 0.5, 1.07))
P.b(227, PH("roquette-douche-laiton"), pin="paris 11ᵉ", pages=[(227, 230)], c0=(0.5, 0.4, 1.0), c1=(0.5, 0.37, 1.08))
P.b(231, V("v11"), inn=2.0, pages=[(231, 236)], big={236}, c0=(0.5, 0.5, 1.0))                            # « la maîtrise technique » : l'équipe monte la poutre d'acier
# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(237, PH("suffren-cuisine"), wipe=True, pages=[(237, 241), (242, 246)], big={240, 244}, **KB)          # « nombre limité de nouveaux projets »
P.chip("places limitées", tw(241), t(247) - 0.1, 120, 700, cls="or")
P.c(247, "fin", title=P.rows((247, 248, 60), top=930), title2=P.rows((252, 254, 52), (255, 258, 60), box={256}, top=1190),
    tlogo=tw(247) - 0.1, tbtn=tw(249), tclick=tw(251) + 0.05, by=1010, ly=300)
P.said(249, 251)

if __name__ == "__main__":
    P.build(versions("p04", pivot=P.t(96) - 0.12))
