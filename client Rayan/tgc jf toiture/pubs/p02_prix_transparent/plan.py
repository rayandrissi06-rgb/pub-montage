#!/usr/bin/env python3
"""TGC JF Toiture — pub 02 « Prix transparent » (script/jf_toiture.md, script 2). Voix ENREGISTRÉE par l'utilisateur
   (voix off/jf_voix_scripts_2-4.m4a, montée par diag renov /kit_diag/voix.py + mots.py : outils/voix_complete.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; les doutes du client en plans Mixkit « Free »,
   la réponse sur les VRAIES photos de toitures (toiture déposée, liteaux, avant / après du même toit). Le script ne dit pas le nom :
   le logo arrive sur la 1re promesse (« On passe voir votre toit »), écrite sous lui. Aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/tgc jf toiture/pubs/p02_prix_transparent/plan.py"   puis kit_motion/bake.py, rendu, export."""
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

# ---- accroche : combien coûte vraiment une toiture autour d'Aix et de Marseille ? ------------------------------------------------
au = ix("autour")
P.b(0, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.06), big={ix("coute"), ix("toiture")}, pages=[(0, au)])   # VIDÉO : « Combien coûte vraiment une toiture » : la calculette
P.b(au + 1, P_("toit_ville"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.45, 1.08), pin="aix · marseille",              # « d'Aix et de Marseille ? » : une toiture refaite, la ville derrière
    big={ix("marseille")})                                                                                   # (4201 = Ibiza, 4161 = Florence : écartés)

# ---- le problème : trois devis, trois prix ---------------------------------------------------------------------------------------
dm = ix("vous")
P.b(dm, MK(4526), inn=1.0, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), big={ix("devis")})           # vous avez demandé des devis : elle les reçoit
tp = ix("trois")
P.b(tp, MK(4517), inn=1.0, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.05), big={tp, ix("differents")})          # trois prix complètement différents : elle compare les devis
im = ix("impossible")
P.b(im, MK(25592), inn=1.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("vrai"), ix("compris")})    # impossible de savoir qui dit vrai : la tête dans les mains

# ---- le vrai prix -----------------------------------------------------------------------------------------------------------------
sa = ix("sachez"); cu = ix("coute", apres=sa); sel = ix("selon")
P.b(sa, P_("toit_ouvert"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("refection")})       # une réfection de toiture : la toiture déposée
P.b(cu, P_("couvreur"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("100"), ix("250")})                 # 100 à 250 € le m² : le couvreur pose les tuiles
P.chip("100 à 250 € / m²", tw(ix("100")), t(sel) - 0.1, 110, 820, cls="or grand")
P.b(sel, P_("liteaux"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.45, 1.06), big={ix("support")})                       # selon le matériau et l'état du support : écran et liteaux
si = ix("si")
P.b(si, MK(4904), inn=1.0, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.04), big={ix("mefiez")})                    # un prix très en dessous : ils comparent sur l'écran
cs = ix("cest", apres=si); sp = ix("supplements")
P.b(cs, MK(2459), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), big={ix("bacle")},                    # un travail bâclé : gravats et outils laissés,
    seq=[dict(i=sp - 1, src=MK(4508), inn=0.5, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), xf=4)])            # puis les suppléments : il se prend la tête

# ---- la réponse : on passe voir votre toit (le logo, écrit dessous) --------------------------------------------------------------
lg = ix("passe") - 1; ex = ix("on", apres=lg + 1)                                                      # (« Si on vous propose » vient avant)
P.sfx("riser", t(lg) - 0.6, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=t(lg) - 0.05, nosfx=True, ly=400,
    title=P.rows((lg, lg + 1, 84), (lg + 2, ex - 1, 84), box={ex - 1}, top=1000))                          # « On passe voir / votre toit, » sous l'écusson
fa = ix("faire")
P.b(ex, P_("village_avant"), c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05),                                        # ce qu'il faut vraiment faire et ce qui peut attendre :
    seq=[dict(i=ix("et", apres=fa), src=P_("village_pendant"), c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.06), xf=6)],   # le toit à moitié refait, puis presque fini
    big={fa, ix("attendre")})
dl = ix("et", apres=ix("attendre"))
P.b(dl, MK(25595), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("ligne", 2)})                 # un devis détaillé, ligne par ligne : il écrit
ps = ix("pas"); ld = ix("lances")
P.b(ps, P_("toit_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                          # pas de surprise, pas de rallonge : le même toit,
    seq=[dict(i=ld, src=P_("toit_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)], big={ix("surprise"), ix("rallonge")})   # avant puis après (preuve)
ql = ix("qualite"); AV(ps, ld, ql)
P.b(ql, P_("toit_fini"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ql, ix("rapidite"), ix("serieux")},  # qualité, rapidité, sérieux : trois toitures neuves
    seq=[dict(i=ix("serieux"), src=P_("toit_cheminee"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4)])      # (3 images : la 1re ne tenait que 0,47 s)
pr = ix("prend")
av = ix("avant", apres=pr); qu = ix("quoi")
P.b(pr - 1, MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03), big={ix("ecouter")},
    pages=[(pr - 1, av - 1), (av, qu - 1), (qu, ix("soit"))])                                                 # « on prend le temps de vous écouter | avant de vous chiffrer | quoi que ce soit. »            # on prend le temps de vous écouter : elle appelle

# ---- appel final -----------------------------------------------------------------------------------------------------------------
dc = ix("decriveznous"); fo = ix("formulaire"); fv = ix("et", apres=fo)
P.b(dc, P_("toit_velux"), wipe=True, **KB, big={ix("projet")})                                              # « Décrivez-nous votre projet » : une toiture refaite
P.chip("Formulaire ci-dessous", tw(fo), tw(fv) - 0.1, 110, 820, cls="or grand", ic="bas")
dg = ix("devis", apres=fv); der = len(P.words) - 1
P.c(fv, "fin", title=P.rows((fv, dg - 1, 64), (dg, dg + 1, 72), (dg + 2, der, 64), box={dg, dg + 1}, top=790), tlogo=tw(fv) - 0.1,
    tbtn=tw(dg + 2), tclick=tw(der) + 0.05, by=1080, ly=310, btn="Demander mon devis")   # « Et vous recevez votre / devis gratuit / sous 24 à 48 heures. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
