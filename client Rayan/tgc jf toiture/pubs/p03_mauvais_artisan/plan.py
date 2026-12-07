#!/usr/bin/env python3
"""TGC JF Toiture — pub 03 « La peur du mauvais artisan » (script/jf_toiture.md, script 3). Voix ENREGISTRÉE par l'utilisateur
   (voix off/jf_voix_scripts_2-4.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; les peurs en plans Mixkit « Free » (personnes),
   la méthode sur les VRAIES photos de toitures (avant / après du même toit, couvreur au travail). Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/tgc jf toiture/pubs/p03_mauvais_artisan/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, KB, MUSIQUES, ancre, pages_optimales, MK, pin_sous_logo, PUCE_Y   # MK : plans du stock vus depuis stock_jf/
ix = ancre(P); pin_sous_logo(P)
AV = lambda i0, i1, i2, a="avant", b="après": (P.chip(a, tw(i0), t(i1) - 0.1, 110, PUCE_Y, cls="nuit"),
                                              P.chip(b, t(i1) - 0.1, t(i2) - 0.1, 110, PUCE_Y, cls="or", check=True))

# ---- accroche : la peur du couvreur qui disparaît -------------------------------------------------------------------------------
P.b(0, MK(4714), inn=1.0, c0=(0.66, 0.45, 1.0), c1=(0.66, 0.45, 1.06), big={ix("peur")})                   # VIDÉO : « Vous avez peur » : elle s'inquiète
de = ix("sur")                                                                                                # (« Vous avez peur » seul = 0,7 s : trop court)
P.b(de, MK(1587), inn=4.0, c0=(0.30, 0.5, 1.0), c1=(0.36, 0.5, 1.06), pin="bouches-du-rhône",              # VIDÉO : le chantier déserté au couchant
    big={ix("couvreur"), ix("chantier")})

# ---- le problème : l'histoire du voisin -------------------------------------------------------------------------------------------
vs = ix("vous", 2)
P.b(vs, MK(4504), inn=1.0, wipe=True, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.04), big={ix("voisin")})         # il raconte l'histoire du voisin
rt = ix("des", apres=ix("voisin"))
P.b(rt, MK(28901), inn=2.0, big={ix("retards")})                                                            # des retards : le sablier
ch = ix("un", apres=rt)
P.b(ch, MK(2459), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), big={ix("sale")})                     # un chantier laissé sale : gravats et outils laissés
ap = ix("des", apres=ch)
P.b(ap, MK(39790), inn=1.0, c0=(0.32, 0.45, 1.0), c1=(0.37, 0.45, 1.05), big={ix("reponse")})                  # des appels sans réponse : au téléphone, la main au front
al = ix("alors")
P.b(al, MK(4701), inn=6.5, c0=(0.73, 0.45, 1.0), c1=(0.75, 0.45, 1.05), big={ix("hesitez")})                # alors vous hésitez : il se prend la tête

# ---- c'est normal : un gros investissement, ce qui protège la famille ------------------------------------------------------------
et = ix("et", apres=ix("travaux"))
une = ix("une", apres=et)
P.b(et, P_("toit_ville"), wipe=True, **KB, big={ix("investissement")},
    pages=[(et, une + 1), (une + 2, ix("investissement"))])                                                  # « Et c'est normal. Une toiture, | c'est un gros investissement, » (« Une toiture, » seul : 0,33 s)                                      # « Et c'est normal. Une toiture… » : une toiture neuve, la ville derrière
fam = ix("et", apres=ix("investissement"))
P.b(fam, MK(4523), inn=1.0, c0=(0.52, 0.5, 1.0), c1=(0.52, 0.5, 1.05), big={ix("famille")})                   # ce qui protège toute votre famille : la mère et ses filles sur le canapé (4762 = des enfants aux échecs)

# ---- la solution : TGC JF Toiture ------------------------------------------------------------------------------------------------
lg = ix("chez"); vo = ix("voila")
P.sfx("riser", t(lg) - 0.05, -5)
# le nom est dit vite : la carte tient jusqu'à « …ça se passe. », écrit SOUS le logo
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=400,
    title=P.rows((vo, vo + 1, 84), (vo + 2, vo + 4, 84), top=1000)); P.said(lg, vo - 1)
dg = ix("diagnostic")
P.b(dg - 1, P_("diag_toit"), c0=(0.55, 0.5, 1.0), c1=(0.57, 0.4, 1.2), big={ix("place")})                   # un diagnostic sur place : sur le toit, les vieilles tuiles
dv = ix("devis")
P.b(dv - 1, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.04), big={ix("heures")})               # un devis écrit sous 24 à 48 h
tr = ix("travaux", apres=dv)
P.b(tr - 1, P_("couvreur"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("professionnel")})             # matériel professionnel : le couvreur pose les tuiles
cn = ix("chantier", apres=tr); rd = ix("rende")
P.b(cn - 1, P_("toit_fini2"), **KB, big={ix("nettoye")})                                                    # un chantier nettoyé : la toiture finie, propre
su = ix("surtout")
P.b(su - 1, MK(1442), inn=1.0, c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.05), big={ix("telephone")})          # quelqu'un qui décroche : le chef de chantier répond, sur l'échafaudage

# ---- avant de vous engager ------------------------------------------------------------------------------------------------------
qs = ix("vous", apres=ix("appelez"))
P.b(qs, MK(4517), inn=1.0, wipe=True, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.04), big={ix("questions")})     # vous nous posez vos questions : au téléphone, les papiers devant elle
on = ix("on", apres=qs); se = ix("serein")
P.b(on, P_("toit_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                          # serein plutôt que pressé : le même toit,
    seq=[dict(i=se, src=P_("toit_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)], big={se})        # avant puis après (preuve)
pa = ix("parlez"); AV(on, se, pa)

# ---- appel final -----------------------------------------------------------------------------------------------------------------
fo = ix("formulaire")
P.b(pa, P_("toit_deux_velux"), wipe=True, **KB, big={ix("toiture", apres=pa)})                               # « Parlez-nous de votre toiture » : une toiture refaite
P.chip("Formulaire ci-dessous", tw(fo), tw(ix("devis", apres=pa)) - 0.1, 110, 820, cls="or grand", ic="bas")
fa = ix("devis", apres=pa); der = len(P.words) - 1
P.c(fa, "fin", title=P.rows((fa, fa + 1, 76), (fa + 2, der, 60), box={fa, fa + 1}, top=790), tlogo=tw(fa) - 0.1,
    tbtn=tw(fa + 2), tclick=tw(der) + 0.05, by=1060, ly=310, btn="Demander mon devis")   # écusson complet (numéro toiture, 06/11 soir) 310-681, zone 705, titre 790, bouton 1060

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
