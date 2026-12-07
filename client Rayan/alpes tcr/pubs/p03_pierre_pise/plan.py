#!/usr/bin/env python3
"""Alpes TCR — pub 03 « La spécialité pierre et pisé » (script/alpes_tcr.md, script 3). Voix ENREGISTRÉE par l'utilisateur
   (voix off/alpes_voix.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le nom et le carton de fin ; tout le reste en VRAIES images du client (la maison
   en pierre sous échafaudage en vidéo, les ouvertures découpées dans la pierre, étais, encadrements neufs). Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/alpes tcr/pubs/p03_pierre_pise/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MUSIQUES, ancre, pages_optimales, MK, PUCE_Y
ix = ancre(P)

# ---- accroche : une maison en pierre ou en pisé, ouvrir un mur ------------------------------------------------------------------
P.b(0, **V_("pierre", inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06)), pin="grenoble · chambéry",        # VIDÉO : la maison en pierre sous échafaudage
    big={ix("pierre"), ix("pise")})
ov = ix("et", apres=ix("pise"))
P.b(ov, P_("pierre_ouv2"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), big={ix("ouvrir"), ix("mur")})          # vous voulez ouvrir un mur : l'ouverture découpée dans la pierre
nc = ix("ne")
P.b(nc, MK(4701), inn=6.5, c0=(0.73, 0.45, 1.0), c1=(0.75, 0.45, 1.05), big={ix("nimporte")},              # ne confiez pas ça à n'importe qui : il se prend la tête
    pages=[(nc, ix("nimporte") + 1)])

# ---- le risque ----------------------------------------------------------------------------------------------------------------------
um = ix("un", apres=ix("nimporte")); cm = ix("comme", apres=um)
P.b(um, P_("pierre_avant2"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("perce")},
    pages=[(um, ix("pise", apres=um)), (ix("pise", apres=um) + 1, cm - 1), (cm, ix("classique"))],          # un mur en pierre ne se perce pas…
    seq=[dict(i=cm, src=MK(39692), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4)])                  # … comme une cloison classique : la visseuse dans le panneau
mo = ix("une", apres=ix("classique"))
P.b(mo, MK(2459), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), big={ix("ouverture", apres=mo), ix("renfort")})   # une mauvaise ouverture, un mauvais renfort : gravats et outils laissés
st = ix("structure")
P.b(st - 4, MK(4714), inn=1.0, c0=(0.66, 0.45, 1.0), c1=(0.66, 0.45, 1.05), big={ix("fragilisee")})         # toute la structure fragilisée : elle s'inquiète

# ---- la solution : Alpes TCR -----------------------------------------------------------------------------------------------------
lg = ix("chez"); cs = ix("cest", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=640,
    title=P.rows((cs, ix("specialites"), 80), box={ix("specialites")}, top=1000)); P.said(lg, cs - 1)        # « [ALPES | TCR] c'est l'une des spécialités. »
eq = ix("lequipe")
P.b(eq, P_("pierre_echaf"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.45, 1.06), big={ix("structure", apres=eq)})       # l'équipe sait étudier la structure : la maison sous échafaudage
po = ix("poser")
P.b(po, P_("pierre_ouv3"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("renforts")})                   # poser les bons renforts : les étais sous les ouvertures
re = ix("realiser")
P.b(re - 1, P_("pierre_ouvertes"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("proprement")},          # réaliser l'ouverture proprement : les encadrements neufs
    pages=[(re - 1, ix("proprement")), (ix("avec", apres=re), ix("soignees")), (ix("qui", apres=ix("soignees")), ix("maison", apres=re))],
    seq=[dict(i=ix("respectent"), src=P_("pierre_toit"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=6)])   # le caractère de votre maison : la maison refaite, vue d'en haut

# ---- où, pour quoi --------------------------------------------------------------------------------------------------------------
it = ix("intervient") - 2; ext = ix("pour", apres=it)
P.b(it, P_("pierre_route"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.45, 1.06), pin="grenoble · chambéry · annecy · lyon",
    big={ix("lyon")})                                                                                         # autour de Grenoble… Lyon : la maison, la montagne derrière
P.b(ext, P_("veranda"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("extensions")},                     # des extensions : la véranda,
    seq=[dict(i=ix("renovations"), src=P_("plateau"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),            # des rénovations : le plateau à refaire (#26 = même façade que #25)
         dict(i=ix("ouvertures", apres=ext), src=P_("pierre_ouv1"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.55, 1.07), xf=4)],   # des ouvertures de murs porteurs : étais et gravats
    pages=[(ext, ix("extensions")), (ix("des", apres=ix("extensions")), ix("porteurs"))])
de = ix("lentreprise")
P.b(de, P_("pierre_fin"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("decennale")}, pages=[(de, ix("decennale"))])                   # assurée en décennale : la façade finie
sv = ix("suivi")
P.b(sv - 3, **V_("wa_terrain", inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04)), big={ix("interlocuteur")})   # un interlocuteur du début à la fin : il montre le terrain

# ---- appel final -----------------------------------------------------------------------------------------------------------------
pj = ix("vous", apres=ix("fin")); rp = ix("remplissez"); fo = ix("formulaire"); ev = ix("et", apres=fo)
P.b(pj, P_("mixte"), wipe=True, **KB, big={ix("renovation", apres=pj), ix("dextension", apres=pj)})           # un projet de rénovation ou d'extension : la maison pierre et enduit
P.chip("Formulaire ci-dessous", tw(fo), tw(ev) - 0.1, 110, 820, cls="or grand", ic="bas")
dv = ix("devis", apres=ev); der = len(P.words) - 1
P.c(ev, "fin", title=P.rows((ev, dv - 1, 56), (dv, der, 64), box={dv, der}, top=760), tlogo=tw(ev) - 0.1,
    tbtn=tw(dv), tclick=tw(der) + 0.05, by=1060, ly=420, btn="Demander mon devis")   # « et vous recevrez votre / devis sous 48 heures. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
