#!/usr/bin/env python3
"""Alpes TCR — pub 02 « Le devis clair » (script/alpes_tcr.md, script 2). Voix ENREGISTRÉE par l'utilisateur
   (voix off/alpes_voix.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le nom et le carton de fin ; le devis flou en plans Mixkit « Free », la méthode
   et les réalisations sur les VRAIES vidéos et photos du client. Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/alpes tcr/pubs/p02_devis_clair/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MUSIQUES, ancre, pages_optimales, MK, PUCE_Y
ix = ancre(P)

# ---- accroche : un devis trop flou, ou trop cher sans explication ? -----------------------------------------------------------------
P.b(0, MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("flou"), ix("cher")})             # VIDÉO : elle feuillette les devis
vp = ix("voila")
P.b(vp, MK(4508), inn=0.5, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("mal")})                      # tant de projets tournent mal : il se prend la tête

# ---- le problème ------------------------------------------------------------------------------------------------------------------
vr = ix("vous", apres=ix("mal")); pg = ix("un", apres=ix("lignes"))
P.b(vr, MK(241), inn=2.0, wipe=True, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.05), big={ix("lignes")}, pages=[(vr, ix("lignes"))])          # un document de trois lignes : la feuille
P.b(pg, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), big={ix("global"), ix("compris")})      # un prix global, aucune idée : la calculette
mt = ix("et", apres=ix("compris"))
P.b(mt, MK(25592), inn=1.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("supplements")})              # les suppléments arrivent : la tête dans les mains

# ---- la solution : chez Alpes TCR, on fait l'inverse -------------------------------------------------------------------------------
lg = ix("chez"); of = ix("on", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=640,
    title=P.rows((of, ix("linverse"), 80), box={ix("linverse")}, top=1000)); P.said(lg, of - 1)             # « [ALPES | TCR] on fait l'inverse. »
et = ix("etudie")
P.b(et - 1, **V_("wa_terrain", inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04)), big={ix("projet", apres=et), ix("deplace")})   # on étudie, on se déplace : il montre le terrain
px = ix("explique")
P.b(px - 2, P_("fondation"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.55, 1.07), big={ix("poste")})                  # on vous explique chaque poste : la tranchée ferraillée
rm = ix("remet")
P.b(rm - 3, MK(25595), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("transparent"), ix("heures")})   # un devis transparent sous 48 h : il écrit

# ---- tous les projets --------------------------------------------------------------------------------------------------------------
cn = ix("construction")
P.b(cn, P_("neuf_blanche"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("neuve")},
    seq=[dict(i=ix("agrandissement"), src=P_("veranda"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),
         dict(i=ix("terrasse"), src=P_("dalle"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),
         dict(i=ix("piscine"), src=P_("pisc_beige"), c0=(0.5, 0.42, 1.1), c1=(0.5, 0.42, 1.15), xf=4),
         dict(i=ix("facade"), src=P_("pierre_ouvertes2"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4)])
qs = ix("quel")
P.b(qs, P_("maison_pisc"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("euro"), ix("signer")})        # vous savez où va chaque euro : la maison neuve et sa piscine

# ---- le sérieux -------------------------------------------------------------------------------------------------------------------
tv = ix("travaille") - 2; mq = ix("avec", apres=tv); cp = ix("et", apres=mq)
P.b(tv, **V_("dalle", inn=4.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), wipe=True, big={ix("dtu")})       # dans le respect des DTU : la dalle coulée, l'équipe à la pompe
P.b(mq, **V_("wa_escalier", inn=2.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), big={ix("qualite")})         # des matériaux de qualité : l'escalier en béton
P.b(cp, P_("pierre_toit"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("propre")})                    # un chantier propre du début à la fin
qv = ix("que", apres=ix("fin")); cf = ix("confortable")
P.b(qv, P_("pisc_beton2"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("modeste")},                  # modeste : un bassin simple,
    seq=[dict(i=ix("plus", apres=qv), src=P_("neuf_montagne"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=6)])   # ou plus confortable : la grande maison
ms = ix("meme")
P.b(ms - 3, **V_("soutenement", inn=12.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), big={ms, ix("exigence")})   # le même sérieux, la même exigence : mur de soutènement et pool-house

# ---- appel final -----------------------------------------------------------------------------------------------------------------
dc = ix("decrivez"); fo = ix("formulaire"); vr2 = ix("vous", apres=fo)
P.b(dc, P_("pisc_verte"), wipe=True, c0=(0.5, 0.4, 1.12), c1=(0.5, 0.38, 1.18))                             # « Décrivez votre projet » : le bassin carrelé
P.chip("Formulaire ci-dessous", tw(fo), tw(vr2) - 0.1, 110, 820, cls="or grand", ic="bas")
ch = ix("chiffrage"); der = len(P.words) - 1
P.c(vr2, "fin", title=P.rows((vr2, ch - 1, 64), (ch, ix("clair", apres=ch), 72), (ix("sans", apres=ch), der, 64), box={ch, ix("clair", apres=ch)}, top=760),
    tlogo=tw(vr2) - 0.1, tbtn=tw(ch), tclick=tw(der) + 0.05, by=1080, ly=420, btn="Demander mon devis")   # « vous recevrez un / chiffrage clair, / sans surprise. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
