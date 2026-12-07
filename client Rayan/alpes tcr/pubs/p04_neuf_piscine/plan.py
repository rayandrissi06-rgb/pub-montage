#!/usr/bin/env python3
"""Alpes TCR — pub 04 « Construction neuve et piscine » (script/alpes_tcr.md, script 4). Voix ENREGISTRÉE par l'utilisateur
   (voix off/alpes_voix.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh). « construction neuve,
   extension » : morceaux du script 1 (le script 4 dit « construction d'œuvre »).
   Méthode v4 Diagonales : cartes animées seulement pour le nom et le carton de fin ; les peurs en plans Mixkit « Free », tout le reste
   en VRAIES vidéos et photos du client (piscine en construction puis finie, maisons neuves, dalle). Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/alpes tcr/pubs/p04_neuf_piscine/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MUSIQUES, ancre, pages_optimales, MK, PUCE_Y
ix = ancre(P)

# ---- accroche : construire sa maison ou sa piscine, le projet d'une vie ----------------------------------------------------------
P.b(0, **V_("wa_bassin", inn=4.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), pin="grenoble · chambéry · annecy · lyon",
    big={ix("maison"), ix("piscine")})                                                                        # VIDÉO : la piscine en construction, un ouvrier
pv = ix("cest")
P.b(pv, P_("maison_pisc"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("vie")})                         # le projet d'une vie : la maison neuve et sa piscine
ec = ix("et", apres=ix("vie"))
P.b(ec, MK(4714), inn=1.0, c0=(0.66, 0.45, 1.0), c1=(0.66, 0.45, 1.05), big={ix("peur")}, pages=[(ec, ec + 3), (ec + 4, ix("peur"))])                    # celui qui fait le plus peur : elle s'inquiète

# ---- les peurs ----------------------------------------------------------------------------------------------------------------------
p1 = ix("peur", 2); p2 = ix("peur", 3); p3 = ix("peur", 4)
P.b(p1, MK(28901), inn=2.0, wipe=True, big={ix("retards")})                                                 # peur des retards : le sablier
P.b(p2, MK(2459), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), big={ix("bacle")})                    # peur d'un travail bâclé : gravats et outils laissés
P.b(p3, MK(4508), inn=0.5, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("tard"), ix("arriere")})      # découvrir le problème trop tard : il se prend la tête

# ---- la solution : chez Alpes TCR, on s'occupe de tout -----------------------------------------------------------------------------
lg = ix("chez"); oc = ix("on", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=640,
    title=P.rows((oc, ix("tout", apres=oc), 80), box={ix("tout", apres=oc)}, top=1000)); P.said(lg, oc - 1)   # « [ALPES | TCR] on s'occupe de tout, »
dt = ix("du", apres=oc)
P.b(dt, P_("terrassement"), c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), big={ix("terrassement")},              # du terrassement : la mini-pelle,
    seq=[dict(i=ix("jusquaux"), src=P_("pisc_fini"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=6)])   # jusqu'aux finitions : la piscine finie
cn = ix("construction")
P.b(cn, P_("neuf_blanche"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("neuve")},
    seq=[dict(i=ix("extension"), src=P_("veranda"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),
         dict(i=ix("terrasse", apres=cn), src=P_("dalle"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),
         dict(i=ix("facade"), src=P_("pierre_ouvertes"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),
         dict(i=ix("piscine", apres=cn), src=P_("pisc_beige"), c0=(0.5, 0.42, 1.1), c1=(0.5, 0.42, 1.15), xf=4)])
us = ix("seul")
P.b(us - 1, **V_("wa_terrain", inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04)), big={ix("interlocuteur")})   # un seul interlocuteur : il montre le terrain

# ---- ce qui compte, dans cet ordre --------------------------------------------------------------------------------------------------
cq = ix("ce", apres=ix("projet", apres=us)); sg = ix("soigner"); ch = ix("choisir"); rs = ix("rester")
P.b(cq, **V_("dalle", inn=4.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), wipe=True,                          # respecter les délais, maîtriser la technique :
    big={ix("ordre"), ix("delais"), ix("technique")})                                                         # la dalle coulée, l'équipe à la pompe
P.b(sg, P_("neuf_montagne"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("design"), ix("finitions", apres=sg)})   # soigner le design et les finitions
P.b(ch, P_("bassin_pierre"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("qualite")})                   # des matériaux de qualité : le bassin en pierre verte
P.b(rs - 1, MK(1442), inn=1.0, c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.05), big={ix("disponible")})          # rester disponible après la livraison : il décroche

# ---- garanties ----------------------------------------------------------------------------------------------------------------------
at = ix("alpes", apres=rs)
P.b(at, P_("maison_pisc2"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("decennale")},     # assuré en décennale : la maison neuve,
    seq=[dict(i=ix("laisse"), src=P_("pierre_toit"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=6)])        # un chantier propre : la maison en pierre refaite

# ---- appel final -----------------------------------------------------------------------------------------------------------------
vt = ix("vous", apres=ix("propre")); rp = ix("remplissez"); fo = ix("formulaire"); un = ix("un", apres=fo); ev = ix("et", apres=un)
P.b(vt, P_("terrain"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("terrain", apres=vt)},
    pages=[(vt, ix("projet", apres=vt)), (ix("projet", apres=vt) + 1, ix("tete", apres=vt))])    # un terrain ou un projet en tête : le terrain terrassé
P.b(rp, P_("pisc_verte"), c0=(0.5, 0.4, 1.12), c1=(0.5, 0.38, 1.18))                                         # « Remplissez le formulaire » : le bassin carrelé
P.chip("Formulaire en dessous", tw(fo), tw(un) - 0.1, 110, 820, cls="or grand", ic="bas")
P.b(un, MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03), big={ix("personnellement")})        # un responsable vous rappelle : elle décroche
dv = ix("devis", apres=ev); der = len(P.words) - 1
P.c(ev, "fin", title=P.rows((ev, dv - 1, 56), (dv, der, 64), box={dv, der}, top=760), tlogo=tw(ev) - 0.1,
    tbtn=tw(dv), tclick=tw(der) + 0.05, by=1060, ly=420, btn="Demander mon devis")   # « et vous recevez votre / devis sous 48 heures. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p04"], fin=P.e(len(P.words) - 1)))
