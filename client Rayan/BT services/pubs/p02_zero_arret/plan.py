#!/usr/bin/env python3
"""BT Services — pub 02 « Industrie et professionnels : zéro arrêt de production » (script/taoufik.md, script 2). Voix ENREGISTRÉE par l'utilisateur
   (voix off/bt_voix.m4a, pubs/<pub>/voix.json -> outils/voix_enregistree.sh). Numéros de mots = texte PRÉVU
   (voix/p02_zero_arret.prevu.txt), recalés sur les mots réellement dits par o() (choix.recale).
   Méthode v4 Diagonales : cartes animées seulement pour le logo, le bouton du milieu et le carton de fin ; problèmes en plans Mixkit ;
   la solution sur les vraies photos des chantiers pro du client (couloir de bureaux, sanitaires), avec leurs engagements en puces.
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/pubs/p02_zero_arret/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, P_, KB, KB_PRO, MUSIQUES, recale, pages_optimales
o = recale(P, f"{CLIENT}/voix/p02_zero_arret.prevu.txt")
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)

# ---- accroche : un local pro à rénover, chaque jour de retard coûte -----------------------------------------------------------
P.b(o(0), **mk("usine"), pin="aube")                                                                           # un site industriel en activité
P.b(o(9), **mk("calendrier2"))                                                                                 # chaque jour de retard
P.b(o(16), **mk("arret"), big={o(18), o(19)})                                                                        # l'activité perdue
P.b(o(20), MK(4648), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # sur un site pro : le coût
P.b(o(33), **mk("equipes"), big={o(43), o(44)})                                                                      # les équipes qui ne peuvent pas travailler
P.sfx("riser", t(o(45)) - 0.05, -5)

# ---- la promesse : BT Services et ses trois engagements ----------------------------------------------------------------------
P.c(o(45), "logo", wipe=True, dark=True, tlogo=tw(o(46)) - 0.1, nosfx=True, ly=640,
    title=P.rows((o(47), o(50), 76), top=980, box={o(50)}))
P.said(o(45), o(46))
P.b(o(51), P_("pro_salle"), **KB_PRO)                                                                          # un local pro rénové par BT Services
P.chip("réactivité", tw(o(54)), t(o(59)) - 0.1, 110, 560, cls="nuit", ic="eclair", check=True)
P.chip("professionnalisme", tw(o(55)), t(o(59)) - 0.1, 110, 660, cls="nuit", ic="bouclier", check=True)
P.chip("respect des délais", tw(o(56)), t(o(59)) - 0.1, 110, 760, cls="nuit", ic="horloge", check=True)
P.b(o(59), MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0), big={o(65), o(67)})                                                 # devis selon votre cahier des charges
P.b(o(68), P_("pro_osb"), c0=(0.5, 0.42, 1.12), c1=(0.5, 0.41, 1.15),                                           # le paiement suit l'avancement : le même couloir,
    seq=[dict(i=o(72), src=P_("pro_couloir"), xf=8, **KB_PRO)])                                                 # en cours puis livré
P.chip("en cours", tw(o(68)), t(o(72)) - 0.1, 110, 470, cls="nuit")
P.chip("livré", t(o(72)) - 0.1, t(o(75)) - 0.1, 110, 470, cls="or", check=True)

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(o(75), MK(1437), inn=2.0, wipe=True, c0=(0.5, 0.5, 1.0))                                                   # le cahier des charges
P.c(o(81), "cta", title=P.rows((o(81), o(82), 84), (o(86), o(89), 64), box={o(89)}, top=400), tbtn=tw(o(83)), tclick=tw(o(85)) + 0.05,
    tdoc=tw(o(87)), tstamp=tw(o(89)), by=640, stamp="VOTRE BESOIN", stampSize=46, stampLeft=150)
P.said(o(83), o(85))

# ---- le problème : planning flou, coordination, prestataire injoignable ------------------------------------------------------
P.b(o(90), MK(600), inn=2.0, wipe=True, c0=(0.42, 0.5, 1.0))                                                   # un chantier professionnel
P.b(o(94), **mk("planning2"), big={o(99)})                                                                        # le planning flou
# voix dite vite : « d'une mauvaise coordination » seule = 0,6 s -> un plan jusqu'à « prestataire » ; la page « quand » seule (0,18 s)
# disparaît : « qui ne répond pas » / « quand il y a un imprévu » sur la femme qui appelle sans réponse (10452, recadré comme TGC)
P.b(o(100), MK(4701), inn=1.0, c0=(0.6, 0.45, 1.0))                                                            # la mauvaise coordination, un prestataire
P.b(o(106), MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03), big={o(115)})                         # qui ne répond pas quand il y a un imprévu
P.sfx("riser_short", t(o(116)) - 0.25, -6)

# ---- la solution : la rénovation de vos locaux (vraies photos des chantiers pro) ---------------------------------------------
P.b(o(116), P_("pro_sanitaires"), wipe=True, pin="aube", c0=(0.42, 0.5, 1.0), c1=(0.47, 0.5, 1.05),             # sanitaires d'un local pro
    seq=[dict(i=o(123), src=P_("pro_sanitaires2"), xf=8, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06))])
P.b(o(127), MK(241), inn=2.0, c0=(0.38, 0.5, 1.0))                                                              # devis établi selon le cahier des charges
P.b(o(134), MK(1459), inn=1.0, c0=(0.66, 0.5, 1.0))                                                             # planning annoncé et respecté : l'équipe derrière l'ossature (cadre sur l'ouvrier, sans la poutre floue)
P.b(o(138), MK(1442), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # interlocuteur joignable
P.b(o(141), MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0))                                                             # facturation par situations
P.chip("situations", tw(o(143)), t(o(146)) - 0.1, 110, 640, cls="nuit", ic="euro")

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(o(146), **mk("usine2"), wipe=True, pin="aube")                                                             # entreprises et sites industriels
P.b(o(161), MK(25595), inn=1.0, c0=(0.5, 0.5, 1.0), big={o(169)})                                                 # le besoin pas encore précisé

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(o(170), **mk("bureau"), wipe=True)                                                                         # « cliquez, décrivez votre besoin »
P.chip("En savoir plus", tw(o(172)), t(o(175)) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(o(183), **mk("envoi"))                                                                                     # le cahier des charges envoyé tôt
# carton de fin (instantanés 06/11) : « l'intervention sans gêner votre activité » passait sous le bouton -> quatre lignes courtes
P.c(o(190), "fin", title=P.rows((o(190), o(193), 60), (o(194), o(194), 60), (o(195), o(196), 60), (o(197), o(198), 60), box={o(196), o(198)},
    top=800), tlogo=tw(o(190)) - 0.1, tbtn=tw(o(192)), tclick=tw(o(196)) + 0.05, by=1090, ly=470)

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(o(45)) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
