#!/usr/bin/env python3
"""TGC Rénovation — pub 03 « Direct et sélectif » (script /bruno.md, script 3). Voix ENREGISTRÉE par l'utilisateur.
   Méthode v4 Diagonales : cartes animées seulement pour le logo et le carton de fin ; accroche en VIDÉO ; problèmes en plans Mixkit
   « Free » ; solution sur les VRAIES photos du client. « Budget annoncé / budget final » demandé par le script : pas de montants
   fournis -> rien d'inventé. « avec un budget supérieur à … euros » : seulement si l'utilisateur l'a dit (montant à fournir).
   Mots visés par leur TEXTE (choix.ancre).
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/pubs/p03_direct_selectif/plan.py"   puis kit_motion/bake.py, rendu, export."""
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

# ---- accroche : extension, surélévation ou rénovation complète ; sans stress ni mauvaise surprise -----------------------------
P.b(0, **mk("accroche3"), pin="bouches-du-rhône")                                                           # VIDÉO : le geste d'artisan (« Extension, surélévation ou »)
P.b(ix("ou"), P_("appart_fini"), **KB, big={ix("complete")})                                                # « ou rénovation complète » : le séjour livré
vo = ix("voici")
P.b(vo, MK(4904), inn=1.0, c0=(0.55, 0.5, 1.0), big={ix("stress"), ix("surprise")})                         # la confier sans stress, sans mauvaise surprise

# ---- le problème -----------------------------------------------------------------------------------------------------------------
sg = ix("sur", apres=ix("surprise"))
P.b(sg, MK(600), inn=0.5, wipe=True, c0=(0.42, 0.5, 1.0), big={ix("chantier", apres=sg)})                  # sur un gros chantier : le casque devant l'immeuble en travaux
dr = ix("les", apres=sg)
P.b(dr, **mk("abandon"), big={ix("suivi", apres=dr)})                                                       # les dérapages, le manque de suivi : le chantier laissé en plan
dvf = ix("des", apres=ix("suivi", apres=dr))
P.b(dvf, MK(4517), inn=1.0, c0=(0.42, 0.5, 1.0), big={ix("flous")})                                         # des devis flous
ac = ix("et", apres=ix("flous"))
P.b(ac, MK(1436), inn=2.0, c0=(0.5, 0.45, 1.0), big={ix("coordonnes")})                                     # des artisans mal coordonnés

# ---- la solution : le nom n'est pas dit (enregistrement du 05/11 : pas de « Chez TGC Rénovation ») -> le logo arrive sur la 1re
#      promesse, écrite au-dessus de lui : « Devis gratuit / sous 48 heures »
lg = ix("devis", apres=ix("coordonnes")); hr = ix("heures", apres=lg); ren = hr
P.sfx("riser", t(lg) - 0.6, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=t(lg) - 0.05, nosfx=True, ly=700,
    title=P.rows((lg, lg + 1, 84), (lg + 2, hr, 84), box={hr - 1, hr}, top=400, text={hr: "heures"}))   # sans la virgule
P.b(hr + 1, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), big={ix("dombre")})                                       # détaillé et sans zones d'ombre : la signature
gar = ix("garantie", apres=ren)
P.b(gar, P_("toit_velux"), **KB, big={ix("decennale", apres=gar)})                                          # garantie décennale : une toiture neuve
sv = ix("suivi", apres=gar); fin = ix("fin", apres=sv)
P.b(sv, P_("indus_avant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                         # suivi du premier rendez-vous…
    seq=[dict(i=ix("rendez", apres=sv), src=P_("indus_pendant"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=6),   # … pendant le chantier…
         dict(i=fin, src=P_("indus_apres"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)],                # … à la fin des travaux : le même toit
    big={ix("travaux", apres=fin)})
q = ix("qualite", apres=fin); AV(sv, fin, q, "début", "fin")
cst = ix("constante", apres=q)
P.b(q, P_("parquet_pose"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04),                                         # qualité d'exécution : le parquet en pose,
    seq=[dict(i=cst, src=P_("parquet_fini"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), xf=8)])                # puis fini (la même pièce)
eq = ix("equipe", apres=cst); AV(q, cst, eq, "en cours", "fini")
P.b(eq, P_("couvreur"), **KB, big={ix("site", apres=eq)})                                                   # équipe présente sur site : le couvreur au travail

# ---- pour qui --------------------------------------------------------------------------------------------------------------------
pq = ix("projets", apres=eq); pas = ix("pas", apres=pq); bud = ix("budget", apres=pq, opt=True)              # « Projets définis, budget supérieur à 30 000 € »
# « Projets définis, budget supérieur à 30 000 € » : la PREUVE dès « Projets » (le plan d'architecte 1439 ne durait que 0,7 s, caché
# par la transition) -> la même maison avant (jusqu'à « 30 000 € »), puis après son extension
mt = ix("30000", apres=bud) if bud is not None and bud < pas else ix("definis", apres=pq)
P.b(pq, P_("ext_avant"), wipe=True, c0=(0.36, 0.5, 1.0), c1=(0.36, 0.5, 1.04),
    seq=[dict(i=mt, src=P_("ext_apres"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.06), xf=8)], big={ix("definis", apres=pq), mt})
AV(pq, mt, pas)
P.b(pas, MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), big={ix("bas", apres=pas)},                                 # pas pour qui cherche le prix le plus bas
    pages=[(pas, ix("cherchez", apres=pas)), (ix("uniquement", apres=pas), ix("bas", apres=pas))])          # dit très vite : 2 pages

# ---- appel final -----------------------------------------------------------------------------------------------------------------
cl = ix("cliquez"); en = ix("en", apres=cl); les = ix("les", apres=cl)
P.b(cl, P_("ossature_bois"), wipe=True, **KB,                                                               # « cliquez » : la maison à ossature bois livrée
    pages=[(cl, ix("plus", apres=cl)), (ix("devis", apres=cl), ix("heures", apres=cl))])   # « Cliquez sur « En savoir plus » : | devis gratuit sous 48 heures. »
P.chip("En savoir plus", tw(en), t(les) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(les, **mk("materiaux"), big={ix("evoluent")})                                                           # les tarifs des matériaux évoluent : les planches
ch = ix("et", apres=ix("evoluent"))
P.b(ch, MK(4526), inn=1.0, c0=(0.5, 0.5, 1.0), big={ix("chiffre", apres=ch)})                              # un devis chiffré aujourd'hui
fa = ix("vous", apres=ch); base = ix("base", apres=fa); der = len(P.words) - 1
P.c(fa, "fin", title=P.rows((fa, base, 64), (base + 1, der, 64), box={der}, top=790), tlogo=tw(fa) - 0.1,
    tbtn=tw(fa + 1), tclick=tw(der) + 0.05, by=1060, ly=310)   # écusson haut : logo 310-681, zone 705, titre 790, bouton 1060

pages_lisibles(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
