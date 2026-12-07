#!/usr/bin/env python3
"""BT Services — pub 02 « Industrie et professionnels : zéro arrêt de production » (script/taoufik.md, script 2). Voix : Edward
   (Epidemic Voices, fr), voix/p02_zero_arret.Edward.mp3 montée par kit_motion/voix_ia.py.
   Méthode v4 Diagonales : cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; problèmes en plans Mixkit ;
   la solution sur les vraies photos des chantiers pro du client (couloir de bureaux, sanitaires), avec leurs engagements en puces.
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/pubs/p02_zero_arret/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, P_, KB, KB_PRO, MUSIQUES
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)

# ---- accroche : un local pro à rénover, chaque jour de retard coûte -----------------------------------------------------------
P.b(0, **mk("usine"), pin="aube")                                                                           # un site industriel en activité
P.b(9, **mk("calendrier2"))                                                                                 # chaque jour de retard
P.b(16, **mk("arret"), big={18, 19})                                                                        # l'activité perdue
P.b(20, MK(4648), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # sur un site pro : le coût
P.b(33, **mk("equipes"), big={43, 44})                                                                      # les équipes qui ne peuvent pas travailler
P.sfx("riser", t(45) - 0.05, -5)

# ---- la promesse : BT Services et ses trois engagements ----------------------------------------------------------------------
P.c(45, "logo", wipe=True, dark=True, tlogo=tw(46) - 0.1, nosfx=True, ly=640,
    title=P.rows((47, 50, 76), top=980, box={50}))
P.said(45, 46)
P.b(51, P_("pro_salle"), **KB_PRO)                                                                          # un local pro rénové par BT Services
P.chip("réactivité", tw(54), t(59) - 0.1, 110, 560, cls="nuit", ic="eclair", check=True)
P.chip("professionnalisme", tw(55), t(59) - 0.1, 110, 660, cls="nuit", ic="bouclier", check=True)
P.chip("respect des délais", tw(56), t(59) - 0.1, 110, 760, cls="nuit", ic="horloge", check=True)
P.b(59, MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0), big={65, 67})                                                 # devis selon votre cahier des charges
P.b(68, P_("pro_osb"), c0=(0.5, 0.42, 1.12), c1=(0.5, 0.41, 1.15),                                           # le paiement suit l'avancement : le même couloir,
    seq=[dict(i=72, src=P_("pro_couloir"), xf=8, **KB_PRO)])                                                 # en cours puis livré
P.chip("en cours", tw(68), t(72) - 0.1, 110, 470, cls="nuit")
P.chip("livré", t(72) - 0.1, t(75) - 0.1, 110, 470, cls="or", check=True)

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(75, MK(1437), inn=2.0, wipe=True, c0=(0.5, 0.5, 1.0))                                                   # le cahier des charges
P.c(81, "cta", title=P.rows((81, 82, 84), (86, 89, 64), box={89}, top=360), tbtn=tw(83), tclick=tw(85) + 0.05,
    tdoc=tw(87), tstamp=tw(89), by=640, stamp="VOTRE BESOIN", stampSize=46, stampLeft=150)
P.said(83, 85)

# ---- le problème : planning flou, coordination, prestataire injoignable ------------------------------------------------------
P.b(90, MK(600), inn=2.0, wipe=True, c0=(0.42, 0.5, 1.0))                                                   # un chantier professionnel
P.b(94, **mk("planning2"), big={99})                                                                        # le planning flou
P.b(100, MK(4701), inn=1.0, c0=(0.6, 0.45, 1.0))                                                            # la mauvaise coordination
P.b(103, MK(39803), inn=1.0, c0=(0.5, 0.45, 1.0))                                                           # un prestataire qui ne répond pas
P.b(110, MK(4508), inn=1.0, c0=(0.5, 0.45, 1.0), big={115})                                                 # l'imprévu
P.sfx("riser_short", t(116) - 0.25, -6)

# ---- la solution : la rénovation de vos locaux (vraies photos des chantiers pro) ---------------------------------------------
P.b(116, P_("pro_sanitaires"), wipe=True, pin="aube", c0=(0.42, 0.5, 1.0), c1=(0.47, 0.5, 1.05),             # sanitaires d'un local pro
    seq=[dict(i=123, src=P_("pro_sanitaires2"), xf=8, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06))])
P.b(127, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0))                                                              # devis établi selon le cahier des charges
P.b(134, MK(1459), inn=1.0, c0=(0.5, 0.5, 1.0))                                                             # planning annoncé et respecté
P.b(138, MK(1442), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # interlocuteur joignable
P.b(141, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0))                                                             # facturation par situations
P.chip("situations", tw(143), t(146) - 0.1, 110, 640, cls="nuit", ic="euro")

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(146, **mk("usine2"), wipe=True, pin="aube")                                                             # entreprises et sites industriels
P.b(161, MK(25595), inn=1.0, c0=(0.5, 0.5, 1.0), big={169})                                                 # le besoin pas encore précisé

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(170, **mk("bureau"), wipe=True)                                                                         # « cliquez, décrivez votre besoin »
P.chip("En savoir plus", tw(172), t(175) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(183, **mk("envoi"))                                                                                     # le cahier des charges envoyé tôt
P.c(190, "fin", title=P.rows((190, 194, 60), (195, 198, 64), box={196, 198}, top=930), tlogo=tw(190) - 0.1,
    tbtn=tw(192), tclick=tw(196) + 0.05, by=1090, ly=520)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(45) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
