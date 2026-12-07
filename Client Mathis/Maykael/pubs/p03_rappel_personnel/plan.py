#!/usr/bin/env python3
"""M.Y Rénovation — pub 03 « Le rappel personnel » (script 3). Voix ENREGISTRÉE par l'utilisateur (outils/voix_complete.sh) ; en attendant :
   voix MAQUETTE (outils/maquette.py, voix/p03.prevu.txt).
   Méthode : cartes seulement pour le logo et le carton de fin ; l'attente du devis en plans libres de droits ; l'engagement, la visite et
   les métiers sur SES vidéos (bâche, toits, peinture, pulvérisation, DALEP) ; aucune preuve inventée. Ancres par le TEXTE.
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/pubs/p03_rappel_personnel/plan.py\""""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, pin_sous_logo, PUCE_Y
ix = ancre(P); pin_sous_logo(P)

# ---- accroche : le devis qu'on attend des semaines -----------------------------------------------------------------------------
P.b(0, MK(39790), inn=1.0, c0=(0.40, 0.45, 1.0), c1=(0.40, 0.45, 1.05), big={ix("attendre")})               # VIDÉO : au téléphone, la main au front
pd = ix("pendant")
P.b(pd, MK(28901), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("semaines"), ix("secondes")})   # des semaines… écoutez-moi 30 s : le sablier

# ---- l'engagement --------------------------------------------------------------------------------------------------------------
lg = ix("chez"); on1 = ix("on", apres=lg + 1); pr = ix("promesses")
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=380,                            # « Chez M.Y Rénovation, on ne vous fait pas
    title=P.rows((on1, on1 + 3, 78), (on1 + 4, pr, 78), top=1000)); P.said(lg, on1 - 1)                     #   de grandes promesses, » sous le logo
en = ix("on", apres=pr + 1)
P.b(en, V_("bache_echaf"), inn=0.0, wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("engagement")})   # un engagement : SA bâche, son nom, sur un chantier
qd = ix("quand")
P.b(qd, MK(4908), inn=1.0, c0=(0.82, 0.5, 1.0), c1=(0.82, 0.5, 1.04), big={ix("formulaire")})                 # vous remplissez le formulaire : le téléphone en main (4827 : mains sur le clavier, comme 242 juste après)
ce = ix("cest", apres=qd + 1); LM = ix("luimeme", opt=True) or ix("meme", apres=ce)
P.b(ce, V_("brossage"), inn=12.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={LM})                       # c'est Michael lui-même : LUI, sur un toit
qr = ix("qui", apres=ce + 1)
P.b(qr, MK(242), inn=4.2, c0=(0.30, 0.55, 1.0), c1=(0.30, 0.55, 1.05), big={ix("rappelle", opt=True) or ix("appelle")})   # qui vous (r)appelle : le téléphone sonne
P.sfx("notif", tw(qr) + 0.2, -4)

# ---- la visite, le devis ---------------------------------------------------------------------------------------------------------
il = ix("il", apres=qr + 1)
P.b(il, P_("bidons"), wipe=True, c0=(0.62, 0.55, 1.0), c1=(0.64, 0.57, 1.08), big={ix("deplace")})           # il se déplace : le matériel dans la cour du client
ex = ix("il", apres=ix("deplace") + 1)
P.b(ex, V_("toit_abime"), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("examine")})             # il examine la toiture : de près, liteaux et ardoises
et = ix("et", apres=ix("examine") + 1)
P.b(et, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.04), big={ix("heures")})                     # vous recevez un devis sous 24 à 48 h

# ---- les métiers -----------------------------------------------------------------------------------------------------------------
co = ix("couverture"); pe = ix("peinture"); ne = ix("nettoyage")
P.b(co, V_("tuiles_plates"), inn=0.0, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={co, pe, ne},   # défilé de ses métiers :
    seq=[dict(i=pe, src=V_("peinture_volet"), inn=4.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.04), xf=3),       #   couverture, peinture,
         dict(i=ne, src=V_("pulverisation"), inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), xf=3)])         #   nettoyage et traitement
av = ix("avec")
P.b(av, P_("dalep"), c0=(0.5, 0.5, 1.0), c1=(0.615, 0.53, 1.75), big={ix("professionnels")})                 # produits professionnels : le bidon DALEP

# ---- garanties, zone, ponctualité ------------------------------------------------------------------------------------------------
mi = ix("assure") - 2                                                                                         # « Michael est assuré en décennale, »
P.b(mi, V_("maison_finie"), inn=0.2, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("decennale")})
etr = ix("et", apres=ix("decennale") + 1)
P.b(etr, V_("echaf_rue"), inn=7.4, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), pin="verneuil-sur-seine · 40 km",
    big={ix("40", opt=True) or ix("quarante"), ix("kilometres", opt=True) or ix("km")})
P.sfx("ping", tw(ix("rayon")) + 0.1, -4)   # (14/11 : bâche v215 de 7,4 à 10,4 s : au-delà de 10,5 s elle grossit et son numéro se lit)
po = ix("pour", apres=(ix("kilometres", opt=True) or ix("km")) + 1)
P.b(po, MK(28902), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("ponctuel")})                   # pour être ponctuel : le réveil

# ---- appel final : le carton de fin porte toute la phrase -----------------------------------------------------------------------
rp = ix("remplissez", 2); der = len(P.words) - 1;   # (le 1er « remplissez » : « quand vous remplissez le formulaire »)
fo = ix("formulaire", apres=rp)
P.c(rp, "fin", wipe=True, title=P.rows((rp, fo, 64), (fo + 1, der, 64), box={fo}, top=790), tlogo=tw(rp) - 0.1,   # « Remplissez le formulaire / ci-dessous en 30 secondes. »
    tbtn=tw(fo + 1), tclick=tw(der) + 0.6, by=1060, ly=310, btn="Remplir le formulaire")

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
