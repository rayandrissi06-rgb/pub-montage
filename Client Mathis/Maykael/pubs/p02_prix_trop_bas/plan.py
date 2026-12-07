#!/usr/bin/env python3
"""M.Y Rénovation — pub 02 « Le prix trop bas » (script 2). Voix ENREGISTRÉE par l'utilisateur (outils/voix_complete.sh) ; en attendant :
   voix MAQUETTE (outils/maquette.py, voix/p02.prevu.txt).
   Méthode : cartes seulement pour le logo et le carton de fin ; la méfiance et les pièges du prix bas en plans libres de droits (la même
   femme du début à la fin de l'histoire : 4526 puis 4517) ; sa méthode et son forfait sur SES vidéos (brossage, gouttières, DALEP,
   pulvérisation) ; aucune preuve inventée. Ancres par le TEXTE (choix.ancre), jamais sur « Michael », « M.Y », « DALEP ».
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/pubs/p02_prix_trop_bas/plan.py\""""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, pin_sous_logo, flash, PUCE_Y
ix = ancre(P); pin_sous_logo(P)

# ---- accroche : un devis à moitié prix -------------------------------------------------------------------------------------------
vs = ix("vous")
P.b(0, MK(4526), inn=2.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06), big={ix("moitie"), ix("prix")})          # VIDÉO : elle feuillette un devis, la calculette
P.b(vs, MK(4737), inn=1.0, c0=(0.62, 0.42, 1.0), c1=(0.62, 0.42, 1.05), big={ix("mefier")})                    # « vous devriez vous méfier » : lui, perplexe

# ---- pourquoi un prix très bas ----------------------------------------------------------------------------------------------------
qd = ix("quand")
pq = ix("prix", apres=qd); tq = ix("toiture", apres=qd)
P.b(qd, MK(4533), inn=3.0, wipe=True, c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.05), big={ix("bas")},           # on fait le prix : calculette, stylo
    pages=[(qd, ix("bas")), (ix("bas") + 1, tq), (tq + 1, ix("raison"))])                                    # (14/11 : « prix très bas » d une traite)
pi = ix("produit")
P.b(pi - 1, PX(6612138), inn=1.5, c0=(0.50, 0.55, 1.0), c1=(0.55, 0.55, 1.06), big={ix("inadapte")})         # un produit inadapté : le flacon blanc
tf = ix("travail")
P.b(tf - 1, MK(28901), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("vite")})                   # un travail fait trop vite : le sablier
ou = ix("ou", apres=ix("vite") + 1)
P.b(ou, MK(4517), inn=8.2, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("supplements")})                # les suppléments : la même femme, la tête dans les mains

# ---- la solution : M.Y Rénovation -------------------------------------------------------------------------------------------------
lg = ix("cest"); fa_ = ix("fait", apres=lg + 1)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg) + 0.3, nosfx=True, ly=380,                                 # « C'est pour ça que Michael, de M.Y Rénovation, »
    title=P.rows((fa_, fa_ + 2, 80), (fa_ + 3, fa_ + 3, 92), box={fa_ + 3}, top=1000)); P.said(lg, fa_ - 1)  # sous le logo : « fait les choses / autrement. »

# ---- sa méthode --------------------------------------------------------------------------------------------------------------------
il = ix("il", apres=fa_ + 4)
P.b(il, P_("materiel"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.52, 1.06), big={ix("place")})             # il passe sur place : chez le client, l'échelle posée
ex = ix("il", apres=ix("place") + 1)
P.b(ex, V_("ardoises_mousse"), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("examine")})        # il examine votre toiture : vue de près
ph = ix("il", apres=ix("examine") + 1)
P.b(ph, P_("mousse"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.06), big={ix("photos")})                          # il prend des photos : éclair + déclic
flash(P, tw(ix("photos")) + 0.05)
pu = ix("puis")
P.b(pu, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.04), big={ix("clair")},                   # un prix clair : le devis écrit
    pages=[(pu, ix("clair"))])                                                                                 # (14/11 : dit vite, une seule page : « prix » restait 0,10 s seul)
jm = ix("jour") - 1
P.b(jm, MK(4908), inn=2.0, c0=(0.82, 0.5, 1.0), c1=(0.82, 0.5, 1.04), big={ix("heures")})                    # le jour même ou sous 24-48 h : le devis arrive sur le téléphone

# ---- le forfait ----------------------------------------------------------------------------------------------------------------------
nt = ix("nettoyage")
P.b(nt, V_("brossage"), inn=4.0, wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("brossage")})  # nettoyage avec brossage : LUI, la brosse
go = ix("gouttieres")
tr = ix("traitement", apres=go + 1)   # (13/11 : sur « et », la photo des gouttières ne restait que 0,57 s)
P.b(go, P_("gouttiere"), c0=(0.6, 0.5, 1.0), c1=(0.62, 0.5, 1.06), big={go, ix("traitement")},                # gouttières (« gouttières » seul : 0,6 s -> défilé
    seq=[dict(i=tr, src=P_("dalep"), c0=(0.56, 0.53, 1.35), c1=(0.615, 0.53, 1.75), xf=4)])                    #  dans le même plan) puis « et traitement DALEP » : le bidon
ap = ix("partir") - 1; NB = ix("12", opt=True) or ix("douze")
P.b(ap, V_("pulverisation"), inn=40.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={NB, ix("euros", opt=True) or NB + 1})       # à partir de 12 €/m² : la pulvérisation
P.chip("dès 12 € / m²", tw(NB), tw(ix("reactif")) - 0.02, 110, 760, cls="or grand")
P.sfx("money", tw(NB) + 0.05, -3)

# ---- réactif, ponctuel, sérieux, décennale ----------------------------------------------------------------------------------------
re_ = ix("reactif"); po = ix("ponctuel"); se = ix("serieux"); ea = ix("et", apres=se + 1)
P.b(re_, V_("tuiles_neuves"), inn=0.0, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={re_, po, se},   # les trois qualités : un mot en gros à la fois
    pages=[(re_, re_), (po, po), (se, se)])                                                                       # (pas de puces en plus : le mot serait affiché deux fois)
for m in (re_, po, se): P.sfx("check", tw(m) + 0.1, -4)
P.b(ea, V_("maison_finie"), inn=0.2, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("decennale")})          # et assuré en décennale : une maison finie, toit refait

# ---- la zone ---------------------------------------------------------------------------------------------------------------------
tv = ix("travaille")
P.b(tv - 1, V_("echaf_rue"), inn=8.0, wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05),                  # un chantier en ville, sa bâche
    pin="verneuil-sur-seine · 40 km", big={ix("40", opt=True) or ix("quarante"), ix("kilometres", opt=True) or ix("km")},
    seq=[dict(i=ix("verneuil", apres=tv), src=V_("bache_echaf"), inn=1.0, c0=(0.5, 0.45, 1.0), c1=(0.52, 0.45, 1.04), xf=3)])   # (14/11 : voix plus lente,
                                                                                              #  v215 au-delà de 11 s = bâche de près, numéro lisible)
P.sfx("ping", tw(tv) + 0.2, -4)

# ---- appel final -----------------------------------------------------------------------------------------------------------------
rp = ix("remplissez")
P.b(rp, P_("faitage_neuf"), wipe=True, **KB, big={ix("formulaire")})                                         # « Remplissez le formulaire ci-dessous »
fa = ix("et", apres=rp + 1); der = len(P.words) - 1
P.chip("Formulaire ci-dessous", tw(ix("formulaire")), tw(fa) - 0.1, 110, 760, cls="or grand", ic="bas")
dm = ix("demande", apres=fa)
q = ix("que", apres=fa + 1)
P.c(fa, "fin", title=P.rows((fa, q, 60), (q + 1, dm, 60), (dm + 1, der, 72), box={der}, top=790), tlogo=tw(fa) - 0.1,   # « et il vous dit ce que / votre toit demande / vraiment. »
    tbtn=tw(dm), tclick=tw(der) + 0.6, by=1060, ly=310, btn="Remplir le formulaire")

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
