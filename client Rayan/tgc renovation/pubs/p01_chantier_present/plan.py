#!/usr/bin/env python3
"""TGC Rénovation — pub 01 « Le chantier qui ne disparaît pas » (script /bruno.md, script 1). Voix ENREGISTRÉE par l'utilisateur
   (voix off/, montée par diag renov /kit_diag/voix.py + mots.py : voir outils/voix_enregistree.sh).
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; les problèmes en plans Mixkit « Free », la solution
   sur les VRAIES photos du client (avant / après de la même maison, du même toit). Aucune preuve inventée (pas de phrase client).
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/pubs/p01_chantier_present/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, P_, KB, MUSIQUES, ancre, mk, pages_lisibles, MK, pin_sous_logo, PUCE_Y   # MK : plans du stock vus depuis stock_tgc/
ix = ancre(P); pin_sous_logo(P)
AV = lambda i0, i1, i2: (P.chip("avant", tw(i0), t(i1) - 0.1, 110, PUCE_Y, cls="nuit"),
                         P.chip("après", t(i1) - 0.1, t(i2) - 0.1, 110, PUCE_Y, cls="or", check=True))

# ---- accroche : extension ou surélévation dans les Bouches-du-Rhône ; le vrai risque ----------------------------------------
P.b(0, MK(1459), inn=1.0, pin="bouches-du-rhône", c0=(0.62, 0.5, 1.0))                                     # VIDÉO : une maison en travaux, l'équipe à l'ossature
vrai = ix("vrai") - 1
P.b(vrai, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), big={ix("prix")})                                          # « le vrai risque n'est pas le prix » : le chiffrage
cest = ix("cest", apres=vrai)
P.b(cest, **mk("abandon"), big={ix("semaines")},
    pages=[(cest, cest + 1), (cest + 2, ix("chantier", apres=cest)), (ix("au", apres=cest), ix("semaines"))])   # « qu'on ne voit plus sur le chantier » d'un bloc (dit vite)                                                            # l'entreprise qu'on ne voit plus : le chantier laissé en plan

# ---- le problème -----------------------------------------------------------------------------------------------------------------
ouv = ix("ouvriers") - 1
P.b(ouv, MK(1587), inn=4.0, wipe=True, c0=(0.30, 0.5, 1.0), c1=(0.33, 0.5, 1.04), pages=[(ouv, ix("deux", apres=ouv))])   # le chantier désert au soir (1457 = le sol seul : écarté)                                                  # les ouvriers un jour sur deux : briques et outils posés
chef = ix("chef") - 1
P.b(chef, MK(10452), inn=2.8, c0=(0.32, 0.5, 1.0), c1=(0.44, 0.5, 1.03))                                   # elle appelle, personne ne répond (le cadre la suit)                                                          # le chef de chantier ne répond plus
pers = ix("personne")
P.b(pers, MK(28901), inn=2.0, c0=(0.5, 0.5, 1.0), big={ix("finit")},                                       # personne ne sait quand ça finit : le sablier
    pages=[(pers, ix("finit"))])                                                                             # une seule page (dit vite)
et = ix("et", apres=ix("finit"))
P.b(et, MK(4714), inn=1.0, c0=(0.66, 0.45, 1.0), big={ix("couvre")})                                        # et si l'entreprise a un problème, qui vous couvre ?

# ---- la solution : TGC Rénovation ------------------------------------------------------------------------------------------------
lg = ix("couvre") + 1; ren = ix("renovation", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
# le nom est dit très vite (0,6 s de logo) -> la carte tient jusqu'à « gère », écrit SOUS le logo : « [TGC] gère… »
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(ren) - 0.1, nosfx=True, ly=480, title=P.rows((ren + 1, ren + 1, 84), top=1080)); P.said(lg, ren)
P.b(ren + 2, P_("appart_fini"), **KB)                                                                       # « …votre rénovation générale » : le séjour livré
ext = ix("extension", apres=ren)
P.b(ext, P_("ext_apres"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.06))                                        # « extension » : l'extension enduite livrée
sur = ix("surelevation", apres=ren)
P.b(sur, P_("surelev"), **KB, big={ix("z", apres=sur)})                                                     # « surélévation de A à Z » : la surélévation en cours
dv = ix("devis", apres=ren)
P.b(dv, MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0), big={ix("heures", apres=dv)})                                # devis gratuit sous 48 h
gar = ix("garantie", apres=dv); cou = ix("couvert", apres=gar)
P.b(gar, P_("toit_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                          # décennale : le même toit,
    seq=[dict(i=cou, src=P_("toit_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)], big={ix("ans", apres=gar)})   # avant puis après
inter = ix("interlocuteur", apres=gar); AV(gar, cou, inter - 1)
P.b(inter - 1, P_("echaf_maison"), **KB,                                                                    # un interlocuteur : la maison sous échafaudage,
    seq=[dict(i=ix("presence", apres=inter), src=P_("couvreur"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), xf=6)])   # présence sur site : le couvreur au travail
dv2 = ix("devis", apres=inter)
P.b(dv2, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), big={ix("poste", 2, apres=dv2)})                            # devis détaillé poste par poste

# ---- pour qui --------------------------------------------------------------------------------------------------------------------
pq = ix("proprietaires", apres=dv2); prj = ix("projet", apres=pq)                                             # il dit « Propriétaires… » (sans « Pour les »)
P.b(pq, P_("fac_avant"), wipe=True, pin="bouches-du-rhône", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),       # propriétaires, rénovation lourde : la même maison,
    seq=[dict(i=prj, src=P_("fac_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)], big={ix("lourde")})   # avant puis après
pas = ix("pas", apres=prj); AV(pq, prj, pas)
P.b(pas, MK(39692), inn=1.0, c0=(0.5, 0.5, 1.0), big={ix("travaux", apres=pas)})                            # pas adapté aux petits travaux : la visseuse

# ---- appel final -----------------------------------------------------------------------------------------------------------------
cl = ix("cliquez"); en = ix("en", apres=cl); plus = ix("plus", 2, apres=cl)
P.b(cl, P_("maison_blanche"), wipe=True, **KB,                                                              # « cliquez » : une maison livrée
    pages=[(cl, ix("plus", apres=cl)), (ix("devis", apres=cl), ix("heures", apres=cl))])   # « Cliquez sur « En savoir plus » : | devis gratuit sous 48 heures. »
P.chip("En savoir plus", tw(en), t(plus) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(plus, MK(28902), inn=1.0, c0=(0.5, 0.5, 1.0), big={ix("tot", apres=plus)})                              # « plus vous le demandez tôt » : le réveil
vite = ix("plus", apres=ix("tot", apres=plus))
P.b(vite, P_("echaf_rue"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.07), big={ix("demarrage")},
    pages=[(vite, vite + 5), (vite + 6, ix("demarrage"))])   # « on cale votre date de démarrage » : le chantier qui démarre (échafaudage, goulotte), vraie photo du client
chq = ix("et", apres=ix("demarrage"))
P.b(chq, P_("terrasse_toit"), **KB, pages=[(chq, chq + 3), (chq + 4, ix("plus", apres=chq))])                                                                         # chaque mois d'attente : la terrasse sur le toit
fa = ix("avant", apres=chq); fv = ix("vos", apres=fa); der = len(P.words) - 1
P.c(fa, "fin", title=P.rows((fa, fv - 1, 64), (fv, fv + 1, 64), (fv + 2, der, 64), box={der - 1, der}, top=790), tlogo=tw(fa) - 0.1,
    tbtn=tw(fa + 1), tclick=tw(der) + 0.05, by=1060, ly=310)   # écusson haut : logo 310-681, zone 705, titre 790 (3 lignes), bouton 1060

pages_lisibles(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
