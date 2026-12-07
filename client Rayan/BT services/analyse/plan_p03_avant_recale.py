#!/usr/bin/env python3
"""BT Services — pub 03 « Direct et sélectif (particuliers et pros) » (script/taoufik.md, script 3). Voix : Edward (Epidemic Voices,
   fr), voix/p03_direct_selectif.Edward.mp3 montée par kit_motion/voix_ia.py.
   Méthode v4 Diagonales : cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; les trois raisons en plans
   Mixkit ; la solution sur les vraies images du client (visite de l'appartement, avant / après, chantiers pro).
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/pubs/p03_direct_selectif/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, V, VISITE, P_, KB, KB_PRO, MUSIQUES
vis = lambda k, **o: dict(src=V(), inn=VISITE[k][0], **o)
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)

# ---- accroche : particulier ou entreprise, éviter les retards et les mauvaises surprises -------------------------------------
P.b(0, **mk("accroche2"), pin="aube")                                                                       # un chantier de rénovation en mouvement
P.b(3, **vis("sejour"), c0=(0.5, 0.5, 1.0))                                                                 # pour un particulier : l'appartement rénové
P.b(6, P_("pro_couloir"), **KB_PRO)                                                                         # ou une entreprise : le couloir de bureaux
P.b(9, MK(4513), inn=1.0, c0=(0.5, 0.45, 1.0), big={17})                                                    # les mauvaises surprises

# ---- les trois raisons -----------------------------------------------------------------------------------------------------------
P.b(18, MK(10452), inn=0.5, c0=(0.55, 0.5, 1.0))                                                            # un artisan injoignable
P.b(21, MK(28901), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # un chantier qui traîne
P.b(25, MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0))                                                              # un devis qui change en cours de route
P.b(33, MK(4714), inn=1.0, c0=(0.5, 0.45, 1.0), big={43})                                                   # les rénovations qui tournent mal
P.sfx("riser", t(44) - 0.05, -5)

# ---- la promesse : BT Services travaille autrement ---------------------------------------------------------------------------
P.c(44, "logo", wipe=True, dark=True, tlogo=tw(45) - 0.1, nosfx=True, ly=640,
    title=P.rows((46, 47, 84), top=980, box={47}))
P.said(44, 45)
P.b(48, MK(1442), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # réponse rapide
P.b(50, MK(4648), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # ton professionnel
P.b(52, **vis("sdb"), c0=(0.5, 0.5, 1.0))                                                                   # délais respectés : la salle de bain livrée
P.b(54, **vis("cuisine"), c0=(0.5, 0.5, 1.0),                                                               # particulier : la cuisine livrée,
    seq=[dict(i=58, src=P_("pro_salle"), xf=6, **KB_PRO)])                                                  # ou industriel : le local pro
P.b(60, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0))                                                              # un devis clair
P.b(65, MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0), big={68, 74})                                                # adapté au projet ou au cahier des charges

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(75, P_("sdb2_apres"), wipe=True, **KB)                                                                  # un projet défini, livré
P.c(79, "cta", title=P.rows((79, 80, 84), (84, 87, 64), box={87}, top=360), tbtn=tw(81), tclick=tw(83) + 0.05,
    tdoc=tw(85), by=640)
P.said(81, 83)

# ---- « on verra ça en cours de chantier » ------------------------------------------------------------------------------------
P.b(88, MK(1436), inn=2.0, wipe=True, c0=(0.5, 0.45, 1.0))                                                  # « on verra ça en cours de chantier »
P.b(95, MK(4504), inn=1.0, c0=(0.5, 0.45, 1.0), big={100, 105})                                             # délais et budgets qui explosent
P.b(106, MK(1437), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # un bon devis anticipe tout
P.sfx("riser_short", t(114) - 0.25, -6)

# ---- la solution, point par point --------------------------------------------------------------------------------------------
P.b(114, **mk("reponse2"), wipe=True)                                                                       # réactivité : téléphone ou e-mail
P.chip("téléphone", tw(118), t(121) - 0.1, 110, 640, cls="nuit", ic="tel")
P.chip("e-mail", tw(120), t(121) - 0.1, 110, 740, cls="nuit", ic="enveloppe")
P.b(121, P_("cuisine_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                       # du devis à la fin des travaux : la même cuisine,
    seq=[dict(i=124, src=P_("cuisine_apres"), xf=8, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))])               # avant puis après
P.chip("avant", tw(121), t(124) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(124) - 0.1, t(129) - 0.1, 110, 470, cls="or", check=True)
P.b(129, **vis("bain"), c0=(0.5, 0.5, 1.0))                                                                 # respect des délais annoncés
P.b(133, P_("sejour_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05),                                        # particuliers…
    seq=[dict(i=135, src=P_("pro_sanitaires"), xf=6, c0=(0.42, 0.5, 1.0), c1=(0.46, 0.5, 1.05))])            # … comme industrie

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(136, MK(4904), inn=1.0, wipe=True, pin="aube", c0=(0.55, 0.5, 1.0))                                     # les projets définis
P.b(142, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), big={150, 153})                                             # pas le prix le plus bas

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(154, **vis("chambre"), wipe=True, c0=(0.5, 0.5, 1.0))                                                   # « cliquez » : la chambre livrée
P.chip("En savoir plus", tw(156), t(162) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(162, **mk("materiaux"), big={165, 166})                                                                 # les prix des matériaux évoluent
P.c(167, "fin", title=P.rows((167, 171, 60), top=900), title2=P.rows((172, 178, 60), box={175, 176}, top=1010),
    tlogo=tw(167) - 0.1, tbtn=tw(172), tclick=tw(177) + 0.05, by=1130, ly=480)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(44) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
