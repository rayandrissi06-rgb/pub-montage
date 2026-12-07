#!/usr/bin/env python3
"""TGC JF Toiture — pub 04 « Entretien préventif » (script/jf_toiture.md, script 4). Voix ENREGISTRÉE par l'utilisateur
   (voix off/jf_voix_scripts_2-4.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; la pluie et le toit qui se dégrade en plans
   Mixkit « Free », les tuiles moussues, la zinguerie et les toitures refaites sur les VRAIES photos (TGC). Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/tgc jf toiture/pubs/p04_entretien_preventif/plan.py"   puis kit_motion/bake.py, rendu, export."""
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

# ---- accroche : votre toit est vert ou noirci ? il se dégrade en silence --------------------------------------------------------
P.b(0, MK(2738), inn=0.5, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.08), pin="bouches-du-rhône",               # VIDÉO : un toit de tuiles sombres sous la pluie
    big={ix("vert"), ix("noirci")})
il = ix("il")
P.b(il, P_("toit_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("silence")})                     # il se dégrade en silence : un vieux toit (2209 : presque noir, illisible)

# ---- regardez de plus près : la mousse --------------------------------------------------------------------------------------------
rg = ix("regardez")
P.b(rg, P_("mousse"), wipe=True, c0=(0.24, 0.5, 1.0), c1=(0.27, 0.58, 1.35),                                # regardez de plus près, cette mousse : on plonge sur les
    big={ix("pres"), ix("mousse"), ix("moche")})                                                             # tuiles couvertes de mousse (bulle de légende hors cadre)
el = ix("elle")
P.b(el, MK(2846), inn=1.0, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.06), big={ix("lhumidite")})                   # elle retient l'humidité : la pluie sur la vitre (2716 = trop flou)

# ---- résultat ---------------------------------------------------------------------------------------------------------------------
rs = ix("resultat")
P.b(rs, P_("village_avant"), wipe=True, c0=(0.35, 0.5, 1.0), c1=(0.35, 0.5, 1.06), big={ix("sabime")})       # votre tuile s'abîme : la vieille moitié du toit
le = ix("leau")
P.b(le, MK(4701), inn=6.5, c0=(0.73, 0.45, 1.0), c1=(0.75, 0.45, 1.05), big={ix("sinfiltre")})                # l'eau s'infiltre : il se prend la tête (la fuite)
uj = ix("et", apres=le); fi = ix("financer")
P.b(uj, P_("toit_ouvert"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("complete")},                   # une réfection complète : la toiture déposée,
    seq=[dict(i=fi - 1, src=MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), xf=4)])              # à financer : la calculette
al = ix("alors")
P.b(al, MK(4508), inn=0.5, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("simple"), ix("suffi")})      # alors qu'un simple traitement aurait suffi

# ---- la solution : TGC JF Toiture ------------------------------------------------------------------------------------------------
lg = ix("chez"); nt = ix("nettoie")
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=470,
    title=P.rows((nt - 1, nt, 84), top=1000)); P.said(lg, nt - 2)                                            # « [écusson] on nettoie, » écrit sous le logo
dm = ix("on", apres=nt)
P.b(dm, P_("toit_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("demousse"), ix("hydrofuge")})    # on démousse, traitement hydrofuge : les tuiles propres
vt = ix("verifie"); so = ix("solins"); zg = ix("zinguerie")
P.b(vt - 1, P_("diag_toit"), c0=(0.55, 0.5, 1.0), c1=(0.57, 0.4, 1.2),          # on vérifie l'état des tuiles : sur le toit,
    seq=[dict(i=so - 1, src=P_("solin"), c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.06), xf=4),                   # des solins : la bande de zinc le long du mur,
         dict(i=zg - 1, src=P_("zinc_rive"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=4)],                 # de la zinguerie : la rive en zinc
    big={ix("tuiles", apres=vt), so, zg})
pr = ix("pour", apres=zg)
P.b(pr, P_("reparation"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.55, 1.07), big={ix("defauts"), ix("cher")})        # repérer les petits défauts : les tuiles reposées une à une

# ---- l'entretien coûte moins cher ---------------------------------------------------------------------------------------------------
en = ix("entretien"); rn = ix("renovation")
P.b(en - 1, P_("village_pendant"), wipe=True, c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.05), big={ix("cher", apres=en)})   # un entretien régulier coûte moins cher : le toit remis en état
pl = ix("prolonge")
P.b(pl - 2, P_("toit_ville"), **KB, big={ix("vie")}, pages=[(pl - 2, pl), (pl + 1, ix("toiture", apres=pl))])   # « et il prolonge | la durée de vie de votre toiture. » (dit en 0,7 s)                                                         # il prolonge la durée de vie de votre toiture

# ---- appel final -----------------------------------------------------------------------------------------------------------------
dd = ix("demandez"); fo = ix("formulaire"); ov = ix("et", apres=fo)
P.b(dd, P_("toit_deux_velux"), wipe=True, **KB, big={ix("diagnostic", apres=dd)})                            # « Demandez votre diagnostic gratuit » : une toiture refaite
P.chip("Formulaire ci-dessous", tw(fo), tw(ov) - 0.1, 110, 820, cls="or grand", ic="bas")
ex = ix("exactement", apres=ov); der = len(P.words) - 1
P.c(ov, "fin", title=P.rows((ov, ex, 64), (ex + 1, ex + 2, 64), (ex + 3, der, 64), box={ex + 4, der}, top=760), tlogo=tw(ov) - 0.1,
    tbtn=tw(ex + 1), tclick=tw(der) + 0.05, by=1080, ly=330, btn="Mon diagnostic gratuit")   # « Et on vous dit exactement / ce dont / votre toit a besoin. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p04"], fin=P.e(len(P.words) - 1)))
