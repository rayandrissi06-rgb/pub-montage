#!/usr/bin/env python3
"""Alpes TCR — pub 01 « La peur de l'acompte » (script/alpes_tcr.md, script 1). Voix ENREGISTRÉE par l'utilisateur
   (voix off/alpes_voix.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le nom et le carton de fin ; les peurs en plans Mixkit « Free » (JAMAIS les
   chantiers du client comme mauvais exemple), la réponse sur les VRAIES vidéos et photos du client (dalle coulée, l'ouvrier au
   téléphone, la piscine en blocs, le patron qui montre le terrain). Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/alpes tcr/pubs/p01_peur_acompte/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MUSIQUES, ancre, pages_optimales, MK, PUCE_Y
ix = ancre(P)

# ---- accroche : la peur de verser un acompte --------------------------------------------------------------------------------------
P.b(0, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.05), big={ix("peur"), ix("acompte")})        # VIDÉO : la main qui signe : verser un acompte
dn = ix("et")
P.b(dn, MK(1587), inn=4.0, c0=(0.30, 0.5, 1.0), c1=(0.36, 0.5, 1.06), big={ix("artisan")})                  # ne plus jamais revoir votre artisan : le chantier déserté

# ---- le problème ------------------------------------------------------------------------------------------------------------------
cr = ix("cest")
P.b(cr, MK(4714), inn=1.0, wipe=True, c0=(0.66, 0.45, 1.0), c1=(0.66, 0.45, 1.05), big={ix("crainte"), ix("1")})   # la crainte numéro 1 : elle s'inquiète
vs = ix("vous", apres=ix("travaux")); vp = ix("vous", apres=vs + 1); en = ix("et", apres=vp)
P.b(vs, MK(25595), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("signez"), ix("payez")},       # vous signez, vous payez : le crayon sur le papier
    pages=[(vs, vp + 1)])                                                                                     # (dit en 0,8 s : un seul plan, une seule page)
P.b(en, MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03), big={ix("nouvelles")})                # et ensuite plus de nouvelles : elle appelle, personne
op = ix("ou")
P.b(op, MK(2459), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), big={ix("pire"), ix("mal")})          # ou pire, le chantier commence, mal : gravats et outils laissés
sa = ix("et", apres=ix("mal"))
P.b(sa, MK(28901), inn=2.0, big={ix("semaines")})                                                            # et s'arrête au bout de deux semaines : le sablier

# ---- qui : Alpes TCR, où, quoi ---------------------------------------------------------------------------------------------------
at = ix("alpes")
P.b(at, **V_("dalle", inn=4.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)), wipe=True, pin="grenoble · chambéry · annecy · lyon",
    big={ix("construit"), ix("renove")})                                                                     # VIDÉO du client : la dalle coulée, l'équipe à la pompe
cn = ix("construction")
P.b(cn, P_("neuf_montagne"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("neuve")},                    # construction neuve : la maison contemporaine, la montagne
    seq=[dict(i=ix("extension"), src=P_("veranda"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),            # extension : la véranda
         dict(i=ix("terrassement"), src=P_("terrassement"), c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), xf=4),   # terrassement : la mini-pelle
         dict(i=ix("facade"), src=P_("pierre_ouvertes"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),      # façade : la façade en pierre refaite
         dict(i=ix("piscine"), src=P_("maison_pisc"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4)])         # et piscine : la maison neuve et sa piscine

# ---- comment : chez Alpes TCR, ça se passe simplement -------------------------------------------------------------------------------
lg = ix("chez"); ca = ix("ca", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=640,
    title=P.rows((ca, ix("simplement"), 80), box={ix("simplement")}, top=1000)); P.said(lg, ca - 1)          # « [ALPES | TCR] ça se passe simplement. »
dv = ix("devis", apres=lg)
P.b(dv - 1, P_("neuf_gros_oeuvre"), c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.06), big={ix("clair"), ix("payez", apres=dv)})   # un devis clair, détaillé : le gros œuvre béton, la montagne (photo choisie par le client, 06/11 21:34, à la place du ferraillage)
ad = ix("assurance")
P.b(ad - 1, P_("pisc_fini"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("decennale")})                 # une assurance décennale : la piscine finie
it = ix("interlocuteur")
P.b(it - 1, MK(1442), inn=1.0, c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.05), big={ix("unique"), ix("lappelez")})   # un interlocuteur qui répond : il décroche sur l'échafaudage
ch = ix("chantier", apres=it); dt = ix("dtu")
P.b(ch - 2, **V_("wa_bassin", inn=4.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04)), big={ix("delais"), dt})   # un chantier mené dans les délais : le bassin en blocs à bancher

# ---- confiance ---------------------------------------------------------------------------------------------------------------------
on = ix("on", apres=dt)
P.b(on, MK(25592), inn=1.0, wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("fermes")})        # pas les yeux fermés : elle ferme les yeux
mo = ix("montre")
P.b(mo - 2, **V_("wa_terrain", inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04)), big={ix("montre"), ix("engagiez")})   # on vous montre comment on travaille : il montre le terrain

# ---- appel final -----------------------------------------------------------------------------------------------------------------
rp = ix("remplissez"); fo = ix("formulaire"); un = ix("un", apres=fo); ev = ix("et", apres=un)
P.b(rp, P_("maison_pisc2"), wipe=True, **KB)                                                                 # « Remplissez le formulaire » : la maison neuve, la piscine en contrebas
P.chip("Formulaire juste en dessous", tw(fo), tw(un) - 0.1, 110, 820, cls="or grand", ic="bas")
P.b(un, MK(4517), inn=1.0, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.05), big={ix("personnellement")})         # un responsable vous rappelle : elle reçoit l'appel, ses papiers devant elle
dv2 = ix("devis", apres=ev); der = len(P.words) - 1
P.c(ev, "fin", title=P.rows((ev, dv2 - 1, 56), (dv2, der, 64), box={dv2, der}, top=760), tlogo=tw(ev) - 0.1,
    tbtn=tw(dv2), tclick=tw(der) + 0.05, by=1060, ly=420, btn="Demander mon devis")   # « et vous recevez votre / devis sous 48 heures. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
