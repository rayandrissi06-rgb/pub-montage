#!/usr/bin/env python3
"""Pub 02 — script 2 « ÉMOTIONNEL » (le cauchemar). Voix : voix off /Pub4you 8.m4a, montée dans voix.json (78 s).
   v4 (2026-11-04, « pas performé sur Meta ») : « moins de motion design, plus de visuel, qu'on voie plus les travaux finis ».
   Cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; chiffres et preuves sur des RÉALISATIONS
   finies (vidéos et photos de reportage, lieu affiché s'il est vérifié) ; vidéos de chantier pour la méthode ; Mixkit pour les
   problèmes. v3 : plan_v3.py.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /pubs/p02_cauchemar/plan.py"   puis kit_diag/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "kit_diag"))
from compose import Plan, V, PH, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée

# ---- accroche : un projet à Paris qui tourne au cauchemar -------------------------------------------------------------------
P.b(0, V("v07"), inn=16.5, pages=[(0, 3), (4, 6)], c0=(0.5, 0.5, 1.0))                                # le laser sur le quartz
P.b(7, MK(4145), inn=2.0, pages=[(7, 11)], c0=(0.84, 0.5, 1.0), c1=(0.82, 0.5, 1.05))                   # Paris en accéléré
P.b(12, MK(4504), inn=2.5, pages=[(12, 16)], big={14}, c0=(0.6, 0.45, 1.0))                             # le couple qui se dispute
P.b(17, MK(10452), inn=0.5, pages=[(17, 19)], big={19}, c0=(0.4, 0.5, 1.0))                             # « un artisan injoignable »
P.b(20, MK(28902), inn=1.0, pages=[(20, 23)], c0=(0.5, 0.5, 1.0))                                       # le réveil
P.b(24, MK(4508), inn=1.0, pages=[(24, 27), (28, 29)], big={27}, c0=(0.5, 0.45, 1.0))                   # « un budget qui explose »
# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(30, V("v08"), inn=8.3, wipe=True, pin="paris 6ᵉ", pages=[(30, 34), (35, 40)], big={39}, c0=(0.5, 0.5, 1.0))   # la douche en mosaïque livrée
P.c(41, "cta", title=P.rows((41, 42), (46, 48, 64), (49, 50, 80), box={50}), tbtn=tw(43), tclick=tw(45) + 0.05,
    tdoc=tw(48), tstamp=tw(50), by=740)
P.said(43, 45)
# ---- l'agitation : on repousse, on se trompe d'entreprise, aucun pilotage ---------------------------------------------------
P.b(51, MK(4737), inn=1.0, wipe=True, pages=[(51, 53), (54, 55)], c0=(0.6, 0.45, 1.0))                  # le couple soucieux
P.b(56, MK(4534), inn=1.0, pages=[(56, 58)], c0=(0.45, 0.5, 1.0))                                       # elle repousse
P.b(59, MK(4714), inn=1.0, pages=[(59, 61), (62, 65)], big={64}, c0=(0.62, 0.45, 1.0))                  # elle, soucieuse
P.b(66, MK(4701), inn=1.0, pages=[(66, 70), (71, 74)], big={70, 73}, c0=(0.6, 0.45, 1.0))               # la plupart des chantiers dérapent
P.b(75, MK(25592), inn=4.0, pages=[(75, 77)], big={76}, c0=(0.45, 0.5, 1.0))                            # « aucun vrai pilotage »
P.sfx("riser", t(78) - 0.05, -5); P.sfx("impact", tw(77), -7)
# ---- la solution ---------------------------------------------------------------------------------------------------------------
P.c(78, "logo", wipe=True, dark=True, tlogo=tw(79) - 0.1, nosfx=True); P.said(78, 80)
P.b(81, V("v01"), inn=56.5, pages=[(81, 85), (86, 90)], big={86}, c0=(0.5, 0.5, 1.0))                   # l'enduiseur sur l'escabeau
P.b(91, V("v07"), inn=40.0, pages=[(91, 95), (96, 100)], big={93, 98}, c0=(0.5, 0.5, 1.0))               # un chantier rangé, chaque lot préparé
P.b(101, V("v05"), inn=66.5, pages=[(101, 106), (107, 109)], big={102, 109}, c0=(0.44, 0.5, 1.0),        # « un interlocuteur unique » : le chef de chantier
    seq=[dict(i=104, src=V("v15"), inn=6.2, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])                    # « de la conception à la livraison » : le plan devant la cuisine
P.b(110, PH("legendre-cuisine"), pin="paris 17ᵉ", pages=[(110, 114)], big={113}, **KB)                    # « devis clair sous 48 heures »
P.b(115, PH("roquette-sdb"), pin="paris 11ᵉ", pages=[(115, 116)], big={116}, **KB)                        # « garantie décennale »
P.b(117, V("v08"), inn=31.0, pages=[(117, 119), (120, 125)], big={118, 123})                             # « suivi bilingue » : la réalisation photographiée
P.chip("français · english", tw(119), t(126) - 0.1, 120, 700, cls="nuit")
# ---- la preuve ----------------------------------------------------------------------------------------------------------------
P.b(126, PH("augustins-salon"), wipe=True, pin="paris 6ᵉ", pages=[(126, 130), (131, 138)], big={136}, c0=(0.5, 0.5, 1.0), c1=(0.47, 0.5, 1.07))
P.b(139, PH("theatre-verriere-soir"), pin="paris 15ᵉ", pages=[(139, 142)], big={140}, **KB)               # « 20 ans d'expérience »
P.b(143, PH("ganneron-sdb"), pin="paris 18ᵉ", pages=[(143, 145), (146, 151)], big={145, 148}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))   # « la FFB » : une salle de bains livrée
# « de nombreux projets » : un défilé de réalisations finies, chacune avec son lieu
P.b(152, PH("ganneron-cuisine"), pin="paris 18ᵉ", pages=[(152, 154), (155, 157), (158, 159), (160, 162)], **KB, seq=[
    dict(i=155, src=V("v12"), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)),
    dict(i=158, src=PH("combles-cuisine"), pin="paris 11ᵉ", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06)),
    dict(i=160, src=PH("maison94-escalier"), pin="val-de-marne", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06))])
# le duplex du 3ᵉ : ses photos (aucune vidéo de ce chantier, jamais celles d'un autre)
P.b(163, PH("temple-entree"), pin="paris 3ᵉ", pages=[(163, 167), (168, 173)], big={166, 170}, c0=(0.5, 0.6, 1.0), c1=(0.5, 0.58, 1.07))
P.b(174, PH("temple-escalier"), pin="paris 3ᵉ", pages=[(174, 179)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.08))   # l'escalier qui réunit les deux niveaux
P.b(180, PH("temple-chantier-reprise"), pages=[(180, 182), (183, 187)], big={182}, **KB)
P.chip("bureau d'études", tw(186), t(188) - 0.1, 120, 700, cls="nuit", check=True)
P.b(188, PH("augustins-cheminee"), pin="paris 6ᵉ", pages=[(188, 191)], c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.08))   # l'haussmannien restauré
P.b(192, PH("augustins-bibliotheque"), pin="paris 6ᵉ", pages=[(192, 195)], c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                     # sa bibliothèque
P.b(196, MK(4329), inn=2.0, pin="île saint-louis", pages=[(196, 198), (199, 205)], big={198, 203}, c0=(0.5, 0.5, 1.0))   # la Seine, Notre-Dame : à côté de l'île
P.b(206, MK(4348), inn=3.0, pages=[(206, 212)], big={209}, c0=(0.55, 0.5, 1.0))                          # une rue haussmannienne
P.b(213, V("v14"), inn=40.0, pages=[(213, 214)], big={214}, c0=(0.5, 0.5, 1.0))                          # « notre objectif » : les ouvertures créées
P.b(215, V("v11"), inn=2.0, pages=[(215, 218)], c0=(0.5, 0.5, 1.0))                                      # « avec méthode » : l'équipe monte la poutre d'acier
P.b(219, V("v12"), inn=27.0, pages=[(219, 224)], big={221}, c0=(0.5, 0.5, 1.0))                          # « jusqu'à la livraison » : la véranda
# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(225, PH("suffren-cuisine"), wipe=True, pages=[(225, 229), (230, 234)], big={228, 232}, **KB)          # « nombre limité de nouveaux projets »
P.chip("places limitées", tw(229), t(235) - 0.1, 120, 700, cls="or")
P.c(235, "fin", title=P.rows((235, 236, 60), top=930), title2=P.rows((240, 242, 52), (243, 246, 60), box={244}, top=1190),
    tlogo=tw(235) - 0.1, tbtn=tw(237), tclick=tw(239) + 0.05, by=1010, ly=300)
P.said(237, 239)

if __name__ == "__main__":
    P.build(versions("p02", pivot=P.t(78) - 0.12))
