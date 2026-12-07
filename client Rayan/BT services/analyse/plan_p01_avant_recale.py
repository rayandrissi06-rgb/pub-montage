#!/usr/bin/env python3
"""BT Services — pub 01 « Particuliers : les délais tenus » (script/taoufik.md, script 1). Voix : Edward (Epidemic Voices, fr),
   voix/p01_delais_tenus.Edward.mp3 montée par kit_motion/voix_ia.py.
   Méthode v4 Diagonales (« moins de motion design, plus de visuel ») : cartes animées seulement pour le logo, le bouton du milieu et le
   carton de fin ; les problèmes en plans Mixkit, la solution sur les VRAIES images du client (visite de l'appartement rénové,
   avant / après de la même pièce).
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/pubs/p01_delais_tenus/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, V, VISITE, P_, KB, MUSIQUES
vis = lambda k, **o: dict(src=V(), inn=VISITE[k][0], **o)

# ---- accroche : rénover dans l'Aube, trouver un artisan qui tient ses délais -------------------------------------------------
P.b(0, **vis("sejour"), pin="aube", c0=(0.5, 0.5, 1.0))                                                    # vidéo en mouvement : le vrai séjour rénové (Aube)
P.b(3, MK(1440), inn=0.5, c0=(0.5, 0.45, 1.0))                                                             # un artisan met son casque
P.b(12, MK(28902), inn=1.0, c0=(0.5, 0.5, 1.0), big={19})                                                   # le réveil : « ses délais »

# ---- le scénario : « on commence lundi », puis plus de nouvelles --------------------------------------------------------------
P.b(20, MK(39803), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # l'artisan au téléphone : « on commence lundi »
P.b(27, S["calendrier"], inn=S["calendrier_in"], c0=S.get("calendrier_c0", (0.5, 0.5, 1.0)))                # « puis lundi suivant »
P.b(30, MK(39790), inn=1.5, c0=(0.42, 0.5, 1.0))                                                            # elle rappelle : plus de nouvelles
P.b(34, P_("salon_avant"), **KB)                                                                            # le logement en travaux (vraie photo, avant)
P.b(42, MK(4534), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # la vie en pause
P.sfx("riser", t(47) - 0.05, -5)

# ---- la promesse : BT Services ------------------------------------------------------------------------------------------------
P.c(47, "logo", wipe=True, dark=True, tlogo=tw(48) - 0.1, nosfx=True, ly=760); P.said(47, 49)
P.b(50, MK(1442), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # l'artisan qui décroche : « on répond vite »
P.b(53, S["proprement"], inn=S["proprement_in"], c0=S["proprement_c0"])                                    # « on travaille proprement » : la salle de bain nettoyée
P.b(56, **vis("sdb"), c0=(0.5, 0.5, 1.0), big={60})                                                         # « les délais annoncés » : la salle de bain livrée
P.b(62, MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0))                                                              # ce qui sera fait : les plans
P.b(71, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0))                                                              # quand et pour combien : le chiffrage
P.b(75, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), big={78, 82})                                                # le devis détaillé qu'on signe

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(84, P_("sdb2_apres"), wipe=True, **KB)                                                                  # un vrai projet livré : la salle de bain du 2e chantier
P.c(88, "cta", title=P.rows((88, 89, 84), (93, 96, 60), (97, 98, 76), box={98}, top=330), tbtn=tw(90), tclick=tw(92) + 0.05,
    tdoc=tw(94), tstamp=tw(97), by=680, stamp="SANS ENGAGEMENT", stampSize=40, stampLeft=96)
P.said(90, 92)

# ---- le problème : devis flou, planning jamais fixé, artisan injoignable -----------------------------------------------------
P.b(99, MK(4517), inn=1.0, wipe=True, c0=(0.42, 0.5, 1.0), big={105})                                        # le devis flou
P.b(106, S["planning"], inn=S["planning_in"], c0=S.get("planning_c0", (0.5, 0.5, 1.0)))                      # le planning jamais fixé
P.b(111, MK(10452), inn=0.5, c0=(0.55, 0.5, 1.0), big={114})                                                 # l'artisan injoignable
P.b(115, MK(28901), inn=2.0, c0=(0.5, 0.5, 1.0))                                                            # le chantier s'étire : le sablier
P.b(119, MK(4508), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # et le budget aussi
P.sfx("riser_short", t(123) - 0.25, -6)

# ---- la solution : la rénovation dans l'Aube, sur les vraies images du client -------------------------------------------------
P.b(123, **vis("cuisine"), wipe=True, pin="aube", c0=(0.5, 0.5, 1.0))                                        # la cuisine livrée (visite)
P.b(132, S["reponse"], inn=S["reponse_in"], c0=S.get("reponse_c0", (0.5, 0.5, 1.0)))                         # réactivité : téléphone ou e-mail
P.chip("téléphone", tw(138), t(142) - 0.1, 110, 640, cls="nuit", ic="tel")
P.chip("e-mail", tw(141), t(142) - 0.1, 110, 740, cls="nuit", ic="enveloppe")
P.b(142, **vis("bain"), c0=(0.5, 0.5, 1.0))                                                                 # respect des délais : la baignoire livrée
P.b(146, P_("cuisine_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                       # devis adapté à VOTRE projet : la même cuisine,
    seq=[dict(i=148, src=P_("cuisine_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)])               # avant puis après
P.chip("avant", tw(146), t(148) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(148) - 0.1, t(152) - 0.1, 110, 470, cls="or", check=True)
P.b(152, MK(1437), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # paiement clair : un acompte
P.chip("acompte", tw(155), t(156) - 0.1, 110, 640, cls="nuit", ic="euro")
P.b(156, P_("sdb_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                          # puis selon l'avancement : la salle de bain,
    seq=[dict(i=159, src=P_("sdb_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)])                  # avant puis après
P.chip("avant", tw(156), t(159) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(159) - 0.1, t(163) - 0.1, 110, 470, cls="or", check=True)

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(163, MK(4904), inn=1.0, wipe=True, c0=(0.55, 0.5, 1.0))                                                 # les particuliers et leur projet
P.b(173, MK(39692), inn=1.0, c0=(0.5, 0.5, 1.0), big={177})                                                 # pas les très petites interventions

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(179, P_("sejour_apres"), wipe=True, **KB)                                                               # « cliquez » : le séjour livré
P.chip("En savoir plus", tw(181), t(187) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(187, S["hiver"], inn=S["hiver_in"], c0=S.get("hiver_c0", (0.5, 0.5, 1.0)))                               # les plannings se remplissent avant l'hiver
P.b(195, **vis("chambre"), c0=(0.5, 0.5, 1.0))                                                              # décrivez votre projet
P.c(202, "fin", title=P.rows((202, 205, 64), (206, 210, 64), box={208, 210}, top=930), tlogo=tw(202) - 0.1,
    tbtn=tw(204), tclick=tw(208) + 0.05, by=1090, ly=520)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(47) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
