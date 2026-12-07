#!/usr/bin/env python3
"""Pub 01 — script 1 « RATIONNEL » (le pilotage). Voix : voix off /Pub4you 7.m4a, montée dans voix.json (87 s).
   v4 (2026-11-04, « pas performé sur Meta ») : « moins de motion design, plus de visuel, qu'on voie plus les travaux finis ».
   Cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; chiffres et preuves sur des RÉALISATIONS
   finies (vidéos et photos de reportage, lieu affiché s'il est vérifié) ; vidéos de chantier pour la méthode (conception,
   pilotage, artisans) ; plans Mixkit pour les problèmes. v3 : plan_v3.py.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p01_pilotage/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée

# ---- accroche : un projet, Paris, le critère oublié, le pilotage ------------------------------------------------------------
P.b(0, V("v04"), inn=9.5, pages=[(0, 4), (5, 6), (7, 9)], c0=(0.5, 0.55, 1.0))                     # l'artisan, le parquet vitrifié
P.b(10, MK(4145), inn=2.0, pages=[(10, 14)], c0=(0.84, 0.5, 1.0), c1=(0.82, 0.5, 1.05))                                    # Paris
P.b(15, MK(241), inn=1.0, pages=[(15, 19), (20, 25), (26, 28)], big={19, 25, 28}, c0=(0.38, 0.5, 1.0))  # le contrat qu'on signe
P.b(29, MK(4533), inn=4.0, pages=[(29, 32), (33, 37)], big={31, 35}, c0=(0.6, 0.5, 1.0))            # « coûte le plus cher » : les comptes
P.b(38, V("v07"), inn=38.5, pages=[(38, 39)], big={39}, c0=(0.5, 0.5, 1.0))                          # « le pilotage » : un chantier préparé
P.sfx("riser_short", tw(38) - 0.2, -6); P.sfx("impact", tw(39), -6)

# ---- le problème : retards, budget, corps de métier ---------------------------------------------------------------------------
P.b(40, MK(28902), inn=1.0, pages=[(40, 43), (44, 46)], big={46}, c0=(0.5, 0.5, 1.0))                # « des retards » : le réveil
P.b(47, MK(4508), inn=1.5, pages=[(47, 50)], big={50}, c0=(0.5, 0.45, 1.0))                          # « un budget qui dérape »
P.b(51, MK(4701), inn=1.0, pages=[(51, 55), (56, 62)], big={53, 60}, c0=(0.6, 0.45, 1.0))            # les corps de métier qui ne se coordonnent pas

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(63, V("v08"), inn=8.3, wipe=True, pin="paris 6ᵉ", pages=[(63, 67), (68, 73)], big={72}, c0=(0.5, 0.5, 1.0))   # la douche en mosaïque livrée
P.c(74, "cta", title=P.rows((74, 75), (79, 81, 64), (82, 83, 80), box={83}), tbtn=tw(76), tclick=tw(78) + 0.05,
    tdoc=tw(81), tstamp=tw(83), by=740)
P.said(76, 78)

# ---- l'agitation : envergure, retards, facture, trop tard -----------------------------------------------------------------
P.b(84, V("v02"), inn=21.5, wipe=True, pages=[(84, 86), (87, 89)])                                  # le grand haussmannien vide
P.b(90, MK(4517), inn=1.0, pages=[(90, 95), (96, 99)], c0=(0.42, 0.5, 1.0))
P.b(100, MK(4526), inn=1.0, pages=[(100, 102), (103, 104)], big={102, 104}, c0=(0.45, 0.5, 1.0))      # la facture qui s'alourdit
P.b(105, MK(39790), inn=1.5, pages=[(105, 107), (108, 111)], big={110}, c0=(0.42, 0.5, 1.0))
P.b(112, MK(28901), inn=3.0, pages=[(112, 115)], big={114}, c0=(0.5, 0.5, 1.0))
P.sfx("riser", t(116) - 0.05, -5)

# ---- la solution : Diagonales Rénovation ------------------------------------------------------------------------------------
P.c(116, "logo", wipe=True, dark=True, tlogo=tw(117) - 0.1, nosfx=True); P.said(116, 118)
P.b(119, V("v01"), inn=56.5, pages=[(119, 125), (126, 131)], big={123, 129}, c0=(0.5, 0.5, 1.0))     # l'enduiseur sur l'escabeau
P.b(132, V("v15"), inn=5.5, pages=[(132, 134), (135, 139)], big={137}, c0=(0.5, 0.5, 1.0))          # le plan dessiné devant la cuisine réalisée
P.b(140, MK(1439), inn=4.5, pages=[(140, 141), (142, 150)], big={141, 147}, c0=(0.27, 0.5, 1.0),     # les plans sur la table
    seq=[dict(i=142, src=V("v09"), inn=12.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))])             # puis la poutre d'acier sur ses étais
P.b(151, PH("legendre-cuisine"), pin="paris 17ᵉ", pages=[(151, 155)], big={154}, **KB)   # « devis clair sous 48 heures »
P.b(156, V("v05"), inn=66.5, pages=[(156, 158)], c0=(0.44, 0.5, 1.0))                               # le chef de chantier dirige l'électricien
P.b(159, V("v07"), inn=8.0, pages=[(159, 163)], big={160})                                           # l'artisan pose la cuisine
P.b(164, PH("roquette-sdb"), pin="paris 11ᵉ", pages=[(164, 165)], big={165}, **KB)                    # « garantie décennale »
P.b(166, V("v08"), inn=31.5, pages=[(166, 167), (168, 171)], big={167, 169})                          # « comptes rendus » : la réalisation photographiée

# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(172, PH("augustins-salon"), wipe=True, pin="paris 6ᵉ", pages=[(172, 176), (177, 183)], big={181}, c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.07))
P.b(184, PH("theatre-verriere"), pin="paris 15ᵉ", pages=[(184, 187)], big={185}, **KB)                 # « 20 ans d'expérience »
P.b(188, PH("combles-cuisine"), pin="paris 11ᵉ", pages=[(188, 190), (191, 196)], big={190, 193}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))   # « la FFB » : une cuisine sous les combles
# « de nombreux projets à Paris et en Île-de-France » : un défilé de réalisations finies, chacune avec son lieu
P.b(197, PH("clignancourt-sejour"), pin="paris 18ᵉ", pages=[(197, 199), (200, 202), (203, 204), (205, 207)], c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.06), seq=[
    dict(i=200, src=V("v15"), inn=10.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)),
    dict(i=203, src=PH("fontaine-cuisine-large"), pin="paris 11ᵉ", c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.06)),
    dict(i=205, src=PH("maison94-sejour"), pin="val-de-marne", c0=(0.45, 0.5, 1.0), c1=(0.47, 0.5, 1.06))])
# le duplex du 3ᵉ : ses photos (aucune vidéo de ce chantier, jamais celles d'un autre)
P.b(208, PH("temple-salon-poutres"), pin="paris 3ᵉ", pages=[(208, 213), (214, 221)], big={212, 218},
    c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), seq=[dict(i=216, src=PH("temple-escalier"), pin="paris 3ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07))])
P.b(222, PH("temple-chantier-portique"), pages=[(222, 224), (225, 229)], big={224}, **KB)
P.chip("bureau d'études", tw(228), t(230) - 0.1, 120, 700, cls="nuit", check=True)
P.b(230, PH("augustins-cheminee"), pin="paris 6ᵉ", pages=[(230, 233), (234, 237)], c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.08),
    seq=[dict(i=234, src=V("v06"), inn=45.0, pin="paris 6ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])        # l'haussmannien restauré
P.b(238, MK(4329), inn=2.0, pin="île saint-louis", pages=[(238, 240), (241, 247)], big={240, 245}, c0=(0.5, 0.5, 1.0))   # la Seine, Notre-Dame : à côté de l'île
P.b(248, MK(4348), inn=3.0, pages=[(248, 254)], big={251}, c0=(0.55, 0.5, 1.0))                      # une rue haussmannienne
P.b(255, PH("montaigne-10-fini"), pin="paris 8ᵉ", pages=[(255, 259)], big={258}, **KB)               # « quelques exemples de nos réalisations »
P.b(260, PH("roquette-douche-laiton"), pin="paris 11ᵉ", pages=[(260, 263)], big={262}, c0=(0.5, 0.4, 1.0), c1=(0.5, 0.37, 1.08))
P.b(264, PH("suffren-ilot"), pages=[(264, 266), (267, 272)], big={266, 270}, **KB)                    # « au budget, aux délais et à la qualité »

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(273, PH("ganneron-cuisine"), wipe=True, pin="paris 18ᵉ", pages=[(273, 277), (278, 282)], big={276, 280}, **KB)   # « nombre limité de nouveaux projets »
P.chip("places limitées", tw(277), t(283) - 0.1, 120, 700, cls="or")
P.c(283, "fin", title=P.rows((283, 284, 60), top=930), title2=P.rows((288, 290, 52), (291, 294, 60), box={292}, top=1190),
    tlogo=tw(283) - 0.1, tbtn=tw(285), tclick=tw(287) + 0.05, by=1010, ly=300)
P.said(285, 287)

if __name__ == "__main__":
    P.build(versions("p01", pivot=P.t(116) - 0.12))
