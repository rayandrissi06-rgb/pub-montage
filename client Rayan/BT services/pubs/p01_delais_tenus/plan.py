#!/usr/bin/env python3
"""BT Services — pub 01 « Particuliers : les délais tenus » (script/taoufik.md, script 1). Voix ENREGISTRÉE par l'utilisateur
   (voix off/bt_voix.m4a, pubs/<pub>/voix.json -> outils/voix_enregistree.sh). Numéros de mots = texte PRÉVU
   (voix/p01_delais_tenus.prevu.txt), recalés sur les mots réellement dits par o() (choix.recale).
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
from choix import S, V, VISITE, P_, KB, MUSIQUES, recale, pages_optimales
o = recale(P, f"{CLIENT}/voix/p01_delais_tenus.prevu.txt")
vis = lambda k, **o: dict(src=V(), inn=VISITE[k][0], **o)

# ---- accroche : rénover dans l'Aube, trouver un artisan qui tient ses délais -------------------------------------------------
P.b(o(0), **vis("sejour"), pin="aube", c0=(0.5, 0.5, 1.0))                                                    # vidéo en mouvement : le vrai séjour rénové (Aube)
P.b(o(3), MK(1440), inn=0.5, c0=(0.5, 0.45, 1.0))                         # un artisan met son casque (sous-titres : « le plus dur n'est pas » / « de trouver un artisan »)
P.b(o(12), MK(28902), inn=1.0, c0=(0.5, 0.5, 1.0), big={o(19)})                                                   # le réveil : « ses délais »

# ---- le scénario : « on commence lundi », puis plus de nouvelles --------------------------------------------------------------
P.b(o(20), MK(39803), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # l'artisan au téléphone : « on commence lundi »
P.b(o(27), S["calendrier"], inn=S["calendrier_in"], c0=S.get("calendrier_c0", (0.5, 0.5, 1.0)))                # « puis lundi suivant »
P.b(o(30), MK(39790), inn=1.5, c0=(0.42, 0.5, 1.0))                                                            # elle rappelle : plus de nouvelles
P.b(o(34), P_("salon_avant"), **KB)                                                                            # le logement en travaux (vraie photo, avant)
P.b(o(42), MK(4534), inn=1.0, c0=(0.5, 0.45, 1.0))                                                             # la vie en pause
P.sfx("riser", t(o(47)) - 0.05, -5)

# ---- la promesse : BT Services ------------------------------------------------------------------------------------------------
# voix dite vite (05/11) : « on répond vite » (0,7 s) écrit SOUS le logo plutôt qu'un plan de 0,7 s (comme TGC) ; « proprement » puis
# « les délais annoncés » dans un même plan (images ≥ 0,6 s)
P.c(o(47), "logo", wipe=True, dark=True, tlogo=tw(o(48)) - 0.1, nosfx=True, ly=640,
    title=P.rows((o(50), o(52), 76), top=980, box={o(52)})); P.said(o(47), o(49))
P.b(o(53), S["proprement"], inn=S["proprement_in"], c0=S["proprement_c0"], big={o(60)},                          # « on travaille proprement » : la salle de bain nettoyée,
    seq=[dict(i=o(56), src=V(), inn=VISITE["sdb"][0], c0=(0.5, 0.5, 1.0), xf=6)])                              # « on respecte les délais annoncés » : la salle de bain livrée
P.b(o(62), MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0))                                                              # ce qui sera fait : les plans
P.b(o(71), MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0))                                                              # quand et pour combien : le chiffrage
P.b(o(75), MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), big={o(78), o(82)})                                                # le devis détaillé qu'on signe

# ---- appel intermédiaire ----------------------------------------------------------------------------------------------------
P.b(o(84), P_("sdb2_apres"), wipe=True, **KB)                                                                  # un vrai projet livré : la salle de bain du 2e chantier
P.c(o(88), "cta", title=P.rows((o(88), o(89), 84), (o(93), o(96), 60), (o(97), o(98), 76), box={o(98)}, top=400), tbtn=tw(o(90)), tclick=tw(o(92)) + 0.05,
    tdoc=tw(o(94)), tstamp=tw(o(97)), by=680, stamp="SANS ENGAGEMENT", stampSize=40, stampLeft=96)
P.said(o(90), o(92))

# ---- le problème : devis flou, planning jamais fixé, artisan injoignable -----------------------------------------------------
P.b(o(99), MK(4517), inn=1.0, wipe=True, c0=(0.42, 0.5, 1.0), big={o(105)})                                        # le devis flou
P.b(o(106), S["planning"], inn=S["planning_in"], c0=S.get("planning_c0", (0.5, 0.5, 1.0)))                      # le planning jamais fixé
P.b(o(111), MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03), big={o(114)})                                                 # l'artisan injoignable
P.b(o(115), MK(28901), inn=2.0, c0=(0.5, 0.5, 1.0))                                                            # le chantier s'étire : le sablier
P.b(o(119), MK(4508), inn=1.0, c0=(0.5, 0.45, 1.0))                                                            # et le budget aussi
P.sfx("riser_short", t(o(123)) - 0.25, -6)

# ---- la solution : la rénovation dans l'Aube, sur les vraies images du client -------------------------------------------------
P.b(o(123), **vis("cuisine"), wipe=True, pin="aube", c0=(0.5, 0.5, 1.0))                                        # la cuisine livrée (visite)
P.b(o(132), S["reponse"], inn=S["reponse_in"], c0=S.get("reponse_c0", (0.5, 0.5, 1.0)))                         # réactivité : « on vous répond vite »
P.b(o(142), **vis("bain"), c0=(0.5, 0.5, 1.0))                                                                 # respect des délais : la baignoire livrée
P.b(o(146), P_("cuisine_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                       # devis adapté à VOTRE projet : la même cuisine,
    seq=[dict(i=o(148), src=P_("cuisine_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)])               # avant puis après
P.chip("avant", tw(o(146)), t(o(148)) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(o(148)) - 0.1, t(o(152)) - 0.1, 110, 470, cls="or", check=True)
P.b(o(152), MK(1437), inn=2.0, c0=(0.5, 0.5, 1.0))                                                             # paiement clair : un acompte
P.chip("acompte", tw(o(155)), t(o(156)) - 0.1, 110, 640, cls="nuit", ic="euro")
P.b(o(156), P_("sdb_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                          # puis selon l'avancement : la salle de bain,
    seq=[dict(i=o(160), src=P_("sdb_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)])                  # avant puis après
P.chip("avant", tw(o(156)), t(o(160)) - 0.1, 110, 470, cls="nuit")
P.chip("après", t(o(160)) - 0.1, t(o(163)) - 0.1, 110, 470, cls="or", check=True)

# ---- pour qui -----------------------------------------------------------------------------------------------------------------
P.b(o(163), MK(4904), inn=1.0, wipe=True, c0=(0.55, 0.5, 1.0))                                                 # les particuliers et leur projet
P.b(o(173), MK(39692), inn=1.0, c0=(0.5, 0.5, 1.0), big={o(177)})                                                 # pas les très petites interventions

# ---- appel final --------------------------------------------------------------------------------------------------------------
P.b(o(179), P_("sejour_apres"), wipe=True, **KB)                                                               # « cliquez » : le séjour livré
P.chip("En savoir plus", tw(o(181)), t(o(187)) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(o(187), S["hiver"], inn=S["hiver_in"], c0=S.get("hiver_c0", (0.5, 0.5, 1.0)))                               # les plannings se remplissent avant l'hiver
P.b(o(195), **vis("chambre"), c0=(0.5, 0.5, 1.0))                                                              # décrivez votre projet
# carton de fin (instantanés 06/11) : « caler une date de démarrage » passait sur deux lignes, sous le bouton -> trois lignes courtes
P.c(o(202), "fin", title=P.rows((o(202), o(205), 64), (o(206), o(208), 64), (o(209), o(210), 64), box={o(208), o(210)}, top=860),
    tlogo=tw(o(202)) - 0.1, tbtn=tw(o(204)), tclick=tw(o(208)) + 0.05, by=1090, ly=480)

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(o(47)) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
