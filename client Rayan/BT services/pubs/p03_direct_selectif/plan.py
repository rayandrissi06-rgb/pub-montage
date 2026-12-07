#!/usr/bin/env python3
"""BT Services — pub 03 « Direct et sélectif (particuliers et pros) » (script/taoufik.md, script 3). Voix ENREGISTRÉE par l'utilisateur
   (voix off/bt_voix.m4a, pubs/<pub>/voix.json -> outils/voix_enregistree.sh). Numéros de mots = texte PRÉVU
   (voix/p03_direct_selectif.prevu.txt), recalés sur les mots réellement dits par o() (choix.recale).
   Méthode v4 Diagonales : cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; les trois raisons en plans
   Mixkit ; la solution sur les vraies images du client (visite de l'appartement, avant / après, chantiers pro).
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/pubs/p03_direct_selectif/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, V, VISITE, P_, KB, KB_PRO, MUSIQUES, recale, pages_optimales
o = recale(P, f"{CLIENT}/voix/p03_direct_selectif.prevu.txt")
vis = lambda k, **o: dict(src=V(), inn=VISITE[k][0], **o)
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)

# ---- accroche : particulier ou entreprise, éviter les retards et les mauvaises surprises -------------------------------------
P.b(o(0), **mk("accroche2"), pin="aube")                                                                       # un chantier de rénovation en mouvement
P.b(o(3), **vis("sejour"), c0=(0.5, 0.5, 1.0),                                                                # pour un particulier : l'appartement rénové,
    seq=[dict(i=o(6), src=P_("pro_couloir"), xf=6, **KB_PRO)])                                                # ou une entreprise : le couloir de bureaux (un seul plan : « pour un particulier » = 0,6 s)
P.b(o(9), MK(4513), inn=1.0, c0=(0.5, 0.45, 1.0), big={o(17)})                                                    # les mauvaises surprises

# ---- les trois raisons -----------------------------------------------------------------------------------------------------------
P.b(o(18), MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03))                                                            # un artisan injoignable
P.b(o(21), MK(28901), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # un chantier qui traîne
P.b(o(25), MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0))                                                              # un devis qui change en cours de route
P.b(o(33), MK(4714), inn=1.0, c0=(0.67, 0.45, 1.0), big={o(43)})                                                   # les rénovations qui tournent mal
P.sfx("riser", t(o(44)) - 0.05, -5)

# ---- la promesse : BT Services travaille autrement ---------------------------------------------------------------------------
P.c(o(44), "logo", wipe=True, dark=True, tlogo=tw(o(45)) - 0.1, nosfx=True, ly=640,
    title=P.rows((o(46), o(47), 84), top=980, box={o(47)}))
P.said(o(44), o(45))
P.b(o(48), MK(1442), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # réponse rapide
P.b(o(50), MK(4648), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # ton professionnel
P.b(o(52), **vis("sdb"), c0=(0.5, 0.5, 1.0))                                                                   # délais respectés : la salle de bain livrée
P.b(o(54), **vis("cuisine"), c0=(0.5, 0.5, 1.0),                                                               # particulier : la cuisine livrée,
    seq=[dict(i=o(58), src=P_("pro_salle"), xf=6, **KB_PRO)])                                                  # ou industriel : le local pro
P.b(o(60), MK(241), inn=2.0, c0=(0.38, 0.5, 1.0))                                                              # un devis clair
P.b(o(65), MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0), big={o(68), o(74)})                                                # adapté au projet ou au cahier des charges

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(o(75), P_("sdb2_apres"), wipe=True, **KB)                                                                  # un projet défini, livré
P.c(o(79), "cta", title=P.rows((o(79), o(80), 84), (o(84), o(87), 64), box={o(87)}, top=400), tbtn=tw(o(81)), tclick=tw(o(83)) + 0.05,
    tdoc=tw(o(85)), by=640)
P.said(o(81), o(83))

# ---- « on verra ça en cours de chantier » ------------------------------------------------------------------------------------
P.b(o(88), MK(1436), inn=2.0, wipe=True, c0=(0.5, 0.45, 1.0))                                                  # « on verra ça en cours de chantier »
P.b(o(95), MK(4504), inn=1.0, c0=(0.5, 0.45, 1.0), big={o(100), o(105)})                                             # délais et budgets qui explosent
P.b(o(106), MK(1437), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # un bon devis anticipe tout
P.sfx("riser_short", t(o(114)) - 0.25, -6)

# ---- la solution, point par point --------------------------------------------------------------------------------------------
P.b(o(114), **mk("reponse2"), wipe=True)                                                                       # réactivité : téléphone ou e-mail
P.chip("téléphone", tw(o(118)), t(o(121)) - 0.1, 110, 640, cls="nuit", ic="tel")
P.chip("e-mail", tw(o(120)), t(o(121)) - 0.1, 110, 740, cls="nuit", ic="enveloppe")
P.b(o(121), P_("cuisine_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                       # du devis à la fin des travaux : la même cuisine,
    seq=[dict(i=o(124), src=P_("cuisine_apres"), xf=8, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))])               # avant puis après
P.chip("avant", tw(o(121)), t(o(124)) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(o(124)) - 0.1, t(o(129)) - 0.1, 110, 470, cls="or", check=True)
P.b(o(129), **vis("bain"), c0=(0.5, 0.5, 1.0))                                                                 # respect des délais annoncés
P.b(o(133), P_("sejour_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05),                                        # particuliers…
    seq=[dict(i=o(135), src=P_("pro_sanitaires"), xf=6, c0=(0.42, 0.5, 1.0), c1=(0.46, 0.5, 1.05))])            # … comme industrie

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(o(136), MK(4904), inn=1.0, wipe=True, pin="aube", c0=(0.55, 0.5, 1.0))                                     # les projets définis
P.b(o(142), MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), big={o(150), o(153)})                                             # pas le prix le plus bas

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(o(154), **vis("chambre"), wipe=True, c0=(0.5, 0.5, 1.0))                                                   # « cliquez » : la chambre livrée
P.chip("En savoir plus", tw(o(156)), t(o(162)) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(o(162), **mk("materiaux"), big={o(165), o(166)})                                                                 # les prix des matériaux évoluent
# carton de fin (instantanés 06/11) : deux blocs de titre qui se chevauchaient (« aujourd'hui » sous « vous donne ») -> un titre, quatre lignes
P.c(o(167), "fin", title=P.rows((o(167), o(170), 58), (o(171), o(173), 58), (o(174), o(176), 58), (o(177), o(178), 58), box={o(175), o(176)},
    top=800), tlogo=tw(o(167)) - 0.1, tbtn=tw(o(172)), tclick=tw(o(177)) + 0.05, by=1090, ly=470)

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(o(44)) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
