#!/usr/bin/env python3
"""Pub 03 — script 3 « LA QUESTION DIRECTE ». Voix : voix off /Pub4you 9.m4a, montée dans voix.json (70 s).
   v4 (2026-11-04, « pas performé sur Meta ») : « moins de motion design, plus de visuel, qu'on voie plus les travaux finis ».
   Cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; chiffres et preuves sur des RÉALISATIONS
   finies (vidéos et photos de reportage, lieu affiché s'il est vérifié) ; vidéos de chantier pour la méthode ; Mixkit pour les
   problèmes. v3 : plan_v3.py.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p03_question/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée

# ---- accroche : la question à poser avant de signer -------------------------------------------------------------------------
P.b(0, MK(241), inn=7.0, pages=[(0, 2)], c0=(0.42, 0.5, 1.02))                                          # la signature
P.b(3, V("v02"), inn=10.0, pages=[(3, 5), (6, 10)], big={7}, c0=(0.5, 0.5, 1.0))                        # la fenêtre à vitrail d'un haussmannien du 6ᵉ
# « qui va le concevoir et le piloter jusqu'à la livraison ? » : les plans, le chantier, la réalisation livrée
P.b(11, MK(1439), inn=4.5, pages=[(11, 13), (14, 17), (18, 23)], big={13, 17, 20}, c0=(0.27, 0.5, 1.0), seq=[
    dict(i=18, src=V("v07"), inn=38.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)),
    dict(i=21, src=PH("suffren-cuisine"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))])
P.b(24, MK(39803), inn=3.0, pages=[(24, 28)], c0=(0.5, 0.45, 1.0))                                       # la réponse est vague
P.b(29, MK(10452), inn=0.5, pages=[(29, 36)], big={32}, c0=(0.4, 0.5, 1.0))                # « un interlocuteur qui change »
P.b(37, MK(4526), inn=2.5, pages=[(37, 41)], big={40}, c0=(0.42, 0.5, 1.0))                               # elle gère tout elle-même
P.b(42, MK(25595), inn=1.0, pages=[(42, 44), (45, 47)], big={43, 46}, c0=(0.5, 0.5, 1.0))                 # « aucune véritable phase de conception »
# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(48, PH("roquette-cuisine"), wipe=True, pin="paris 11ᵉ", pages=[(48, 52), (53, 60), (61, 64)], big={52, 59, 64}, c0=(0.46, 0.5, 1.0), c1=(0.52, 0.5, 1.08))   # une cuisine livrée
P.c(65, "cta", title=P.rows((65, 66), (70, 72, 64), (73, 74, 80), box={74}), tbtn=tw(67), tclick=tw(69) + 0.05,
    tdoc=tw(72), tstamp=tw(74), by=740)
P.said(67, 69)
# ---- l'agitation ---------------------------------------------------------------------------------------------------------------
P.b(75, MK(28902), inn=1.0, wipe=True, pages=[(75, 81)], big={80}, c0=(0.5, 0.5, 1.0))                   # « les délais dérapent » : le réveil
P.b(82, MK(4504), inn=2.5, pages=[(82, 89)], big={87}, c0=(0.6, 0.45, 1.0))                              # « les corps de métier se marchent dessus »
P.b(90, MK(25592), inn=4.0, pages=[(90, 96)], big={95}, c0=(0.45, 0.5, 1.0))                             # tout gérer soi-même
P.sfx("riser", t(97) - 0.05, -5)
# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(97, "logo", wipe=True, dark=True, tlogo=tw(98) - 0.1, nosfx=True, ly=520,
    title=P.rows((100, 103, 72), box={103}, top=1300, cls="centre"))
P.said(97, 99)
P.b(104, V("v15"), inn=5.5, pages=[(104, 107)], c0=(0.5, 0.5, 1.0))                                      # « nous concevons » : le plan devant la cuisine réalisée
P.b(108, MK(1437), inn=5.0, pages=[(108, 109), (110, 112)], big={109, 111}, c0=(0.5, 0.5, 1.0),          # les plans relus sur la table
    seq=[dict(i=110, src=V("v09"), inn=12.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))])                  # puis la poutre d'acier sur ses étais
P.b(113, V("v05"), inn=66.5, pages=[(113, 116)], c0=(0.44, 0.5, 1.0))                                    # le chef de chantier dirige
P.b(117, PH("fontaine-cuisine-large"), pin="paris 11ᵉ", pages=[(117, 122)], big={119}, c0=(0.42, 0.5, 1.0), c1=(0.45, 0.5, 1.07))   # « … à la livraison »
P.b(123, V("v07"), inn=7.0, pages=[(123, 126), (127, 129)], big={124, 128}, c0=(0.5, 0.5, 1.0))          # l'artisan pose la cuisine
P.b(130, PH("legendre-cuisine"), pin="paris 17ᵉ", pages=[(130, 134)], big={133}, **KB)                    # « devis clair sous 48 heures »
P.b(135, PH("roquette-sdb"), pin="paris 11ᵉ", pages=[(135, 136)], big={136}, **KB)                        # « garantie décennale »
P.b(137, PH("combles-cuisine"), pin="paris 11ᵉ", pages=[(137, 143)], big={140}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))   # « la FFB » : le parquet livré
# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(144, V("v06"), inn=87.5, wipe=True, pages=[(144, 148), (149, 154)], big={152}, c0=(0.5, 0.5, 1.0))   # la mosaïque posée à la main
P.b(155, PH("theatre-verriere"), pin="paris 15ᵉ", pages=[(155, 158)], big={156}, **KB)                    # « 20 ans d'expérience »
# le duplex du 3ᵉ : ses photos (aucune vidéo de ce chantier, jamais celles d'un autre)
P.b(159, PH("temple-salon"), pages=[(159, 164)], big={163}, c0=(0.3, 0.55, 1.0), c1=(0.34, 0.55, 1.08))
P.b(165, PH("temple-cuisine-ilot"), pin="paris 3ᵉ", pages=[(165, 170), (171, 177)], big={167, 174}, **KB,
    seq=[dict(i=171, src=PH("temple-escalier"), pin="paris 3ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07))])
P.b(178, PH("temple-chantier-equipe"), pages=[(178, 180), (181, 185)], big={180}, **KB)
P.chip("bureau d'études", tw(184), t(186) - 0.1, 120, 700, cls="nuit", check=True)
P.b(186, PH("augustins-salon"), pin="paris 6ᵉ", pages=[(186, 190)], c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.07))   # l'haussmannien restauré
P.b(191, PH("augustins-cheminee"), pin="paris 6ᵉ", pages=[(191, 194)], c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.08))
P.b(195, MK(4329), inn=2.0, pin="île saint-louis", pages=[(195, 197), (198, 204)], big={197, 202}, c0=(0.5, 0.5, 1.0))   # la Seine, Notre-Dame : à côté de l'île
P.b(205, MK(4348), inn=3.0, pages=[(205, 211)], big={208}, c0=(0.55, 0.5, 1.0))                          # une rue haussmannienne
P.b(212, V("v08"), inn=8.3, pin="paris 6ᵉ", pages=[(212, 214)], c0=(0.5, 0.5, 1.0))                      # « des projets exigeants » : la douche en mosaïque
P.b(215, V("v08"), inn=31.0, pages=[(215, 218)])                                                         # le photographe au chantier livré
P.b(219, PH("clignancourt-sejour"), pin="paris 18ᵉ", pages=[(219, 226)], big={224}, c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.07))
# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(227, PH("maison94-sejour"), wipe=True, pin="val-de-marne", pages=[(227, 231), (232, 236)], big={230, 234}, **KB)   # « nombre limité de nouveaux projets »
P.chip("places limitées", tw(231), t(237) - 0.1, 120, 700, cls="or")
P.c(237, "fin", title=P.rows((237, 238, 60), top=930), title2=P.rows((242, 244, 52), (245, 246, 60), box={246}, top=1190),
    tlogo=tw(237) - 0.1, tbtn=tw(239), tclick=tw(241) + 0.05, by=1010, ly=300)
P.said(239, 241)

if __name__ == "__main__":
    P.build(versions("p03", pivot=P.t(97) - 0.12))
