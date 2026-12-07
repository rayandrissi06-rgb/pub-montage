#!/usr/bin/env python3
"""TGC Rénovation — pub 02 « Gagner de la surface sans déménager » (script /bruno.md, script 2). Voix ENREGISTRÉE par l'utilisateur.
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; accroche en VIDÉO ; problèmes en plans Mixkit
   « Free » ; solution et preuve sur les VRAIES photos du client (même maison avant / après). Surface gagnée et durée : pas de chiffres
   fournis -> rien d'inventé. Mots visés par leur TEXTE (choix.ancre).
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/pubs/p02_surface/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, P_, KB, MUSIQUES, ancre, mk, pages_lisibles, MK, pin_sous_logo, PUCE_Y   # MK : plans du stock vus depuis stock_tgc/
ix = ancre(P); pin_sous_logo(P)
AV = lambda i0, i1, i2, a="avant", b="après": (P.chip(a, tw(i0), t(i1) - 0.1, 110, PUCE_Y, cls="nuit"),
                                              P.chip(b, t(i1) - 0.1, t(i2) - 0.1, 110, PUCE_Y, cls="or", check=True))

# ---- accroche : maison trop petite ? avant de payer notaire et crédit -----------------------------------------------------------
P.b(0, **mk("petite"), big={ix("petite")})                                                                   # VIDÉO : une famille à l'étroit
av = ix("avant")
P.b(av, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), big={ix("notaire")},                                        # frais de notaire : la signature
    pages=[(av, ix("notaire"))])                                                                             # dit vite : « Avant de payer frais de notaire » d'un bloc
cr = ix("et", apres=av)
P.b(cr, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), big={ix("credit")})                                          # et nouveau crédit : le calcul
dec = ix("decouvrez"); sur = ix("surelevation", apres=dec)
P.b(dec, P_("ext_avant"), c0=(0.36, 0.5, 1.0), c1=(0.36, 0.5, 1.04),                                         # ce qu'une extension peut vous apporter :
    seq=[dict(i=sur, src=P_("ext_apres"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.06), xf=8)], big={ix("apporter")},   # la même maison, avant puis après
    pages=[(dec, ix("extension", apres=dec)), (ix("ou", apres=dec), sur), (sur + 1, ix("apporter"))])
dem = ix("demenager"); AV(dec, sur, dem)

# ---- le problème -----------------------------------------------------------------------------------------------------------------
P.b(dem, **mk("cartons"), wipe=True, big={ix("cher")})                                                       # déménager coûte cher : les cartons
eloi = ix("et", apres=dem)
P.b(eloi, **mk("quartier"), big={ix("quartier")})                                                           # et vous éloigne de votre quartier
agr = ix("agrandir")
P.b(agr, MK(4737), inn=1.0, c0=(0.6, 0.45, 1.0), big={ix("gros")})                                          # agrandir fait peur : à qui confier un projet aussi gros
gq = ix("et", apres=ix("gros"))
P.b(gq, MK(4701), inn=6.5, c0=(0.66, 0.45, 1.0), c1=(0.68, 0.45, 1.04), big={ix("resultat")})   # son visage, main au front                                       # et qui garantit le résultat ?

# ---- la solution : TGC Rénovation ------------------------------------------------------------------------------------------------
lg = ix("resultat") + 1; ren = ix("renovation", apres=lg)
P.sfx("riser", t(lg) - 0.05, -5)
# le nom est dit très vite (0,5 s de logo) -> la carte tient jusqu'à « conçoit, », écrit SOUS le logo : « [TGC] conçoit, »
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(ren) - 0.1, nosfx=True, ly=480, title=P.rows((ren + 1, ren + 1, 84), top=1080)); P.said(lg, ren)
rea = ix("realise", apres=ren)
P.b(rea, P_("surelev"), **KB, big={ix("agrandissement")})                                                  # « réalise votre agrandissement » : la surélévation
dv = ix("devis", apres=ren)
P.b(dv, MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0), big={ix("heures", apres=dv)})                                # devis gratuit sous 48 h
gar = ix("garantie", apres=dv)
P.b(gar, P_("toit_fini2"), **KB, big={ix("decennale", apres=gar)})                                          # garantie décennale sur les travaux : une toiture livrée
un = ix("un", apres=gar); fin = ix("a", apres=ix("debut", apres=un))   # « à la fin » : 2e image dès « à » (0,5 s sinon)
P.b(un, P_("village_avant"), c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.04),                                     # un seul interlocuteur du début à la fin :
    seq=[dict(i=fin, src=P_("village_pendant"), c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.06), xf=8)])           # le même toit au début puis à la fin
sv = ix("suivi", apres=fin); AV(un, fin, sv, "début", "fin")
P.b(sv, P_("couvreur"), **KB, big={ix("chantier", apres=sv)})                                               # suivi régulier du chantier : le couvreur au travail

# ---- pour qui --------------------------------------------------------------------------------------------------------------------
pq = ix("proprietaires", apres=sv); ag = ix("agrandir", apres=pq)                                              # il dit « Propriétaires… » (sans « Pour les »)
P.b(pq, P_("fac_avant"), wipe=True, pin="bouches-du-rhône", c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),       # décidés à agrandir : la même maison,
    seq=[dict(i=ag, src=P_("fac_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)], big={ix("profondeur")})   # avant puis après
cl = ix("cliquez"); AV(pq, ag, cl)

# ---- appel final -----------------------------------------------------------------------------------------------------------------
en = ix("en", apres=cl); une = ix("une", apres=cl)
P.b(cl, P_("garage_etage"), wipe=True, **KB,                                                                # « cliquez » : le garage avec son étage, livré
    pages=[(cl, ix("plus", apres=cl)), (ix("devis", apres=cl), ix("heures", apres=cl))])
P.chip("En savoir plus", tw(en), t(une) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(une, MK(1439), inn=1.0, c0=(0.4, 0.5, 1.0), big={ix("semaines", apres=une)})                            # les démarches d'autorisation : les plans
com = ix("commencer")
P.b(com, P_("surelev_bois"), **KB, big={ix("maintenant")})                                                  # commencer maintenant, être prêt : les poutres posées
fa = ix("lancer", apres=com) - 1; pas = ix("pas", apres=fa); der = len(P.words) - 1   # le carton de fin part de « à lancer… »
P.c(fa, "fin", title=P.rows((fa, pas - 1, 64), (pas, der, 64), box={der - 1, der}, top=790), tlogo=tw(fa) - 0.1,
    tbtn=tw(fa + 1), tclick=tw(der) + 0.05, by=1060, ly=310)   # écusson haut : logo 310-681, zone 705, titre 790, bouton 1060

pages_lisibles(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
