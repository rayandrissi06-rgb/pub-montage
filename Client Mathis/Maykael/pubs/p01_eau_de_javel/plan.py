#!/usr/bin/env python3
"""M.Y Rénovation — pub 01 « Le client qui voulait de l'eau de javel » (script 1 de « Script 1 _ Le client qui voulait de l'eau de
   javel.md »). Voix ENREGISTRÉE par l'utilisateur (voix off/), montée par outils/voix_complete.sh ; en attendant : voix MAQUETTE
   (outils/maquette.py, texte voix/p01.prevu.txt) pour essayer le plan, le cadrage et les cartes.
   Méthode (règles v4 Diagonales, JF Toiture) : cartes animées seulement pour le logo et le carton de fin ; ses VRAIES vidéos de chantier
   partout (brossage, pulvérisation, toits) ; l'histoire du client (appel, javel) en plans libres de droits ; aucune preuve inventée.
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée. Le nom (« Michael », « M.Y »,
   « DALEP ») n'est jamais une ancre : Whisper l'écrit de dix façons.
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/pubs/p01_eau_de_javel/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, V_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, pin_sous_logo, PUCE_Y
ix = ancre(P); pin_sous_logo(P)
ALERTE = P.theme("alerte")

# ---- accroche : traiter sa toiture pas cher -------------------------------------------------------------------------------------
P.b(0, V_("pulverisation"), inn=30.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06), big={ix("toiture"), ix("cher")})   # VIDÉO : la lance pulvérise le toit, le jardin en bas

# ---- l'histoire : le client et l'eau de javel ------------------------------------------------------------------------------------
un = ix("un")
P.b(un, MK(10452), inn=4.0, wipe=True, c0=(0.36, 0.45, 1.0), c1=(0.36, 0.45, 1.05), big={ix("appele")})     # un client appelle : téléphone à l oreille (39803 : on ne voit pas le téléphone)
cv = ix("couvreur")
P.b(cv, V_("bache_echaf"), inn=0.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), pin="verneuil-sur-seine",     # couvreur à Verneuil : SA bâche sur un échafaudage
    big={ix("couvreur")})
pr = ix("pour", apres=cv + 1)
P.b(pr, P_("mousse"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.08), big={ix("traitement")})                    # un traitement de toiture : des tuiles moussues
jv = ix("leau") - 1                                                                                          # « à l'eau de javel. »
rf = ix("refuse")
P.b(jv, PX(6612138), inn=1.5, c0=(0.50, 0.55, 1.0), c1=(0.55, 0.55, 1.06), big={ix("javel"), rf})            # une main tend un flacon blanc SANS étiquette (10566665 : mur blanc ; 10566654 : « FABRIC SOFTENER » lisible)
P.chip("Refusé", tw(rf), tw(ix("il", apres=rf + 1)) - 0.02, 110, 760, cls="nuit grand", ic="croix", icColor=ALERTE)   # « Michael a refusé. » : la puce tombe, part avec le plan
P.sfx("stamp", tw(rf) + 0.05, -2)

# ---- la vérité ---------------------------------------------------------------------------------------------------------------------
il = ix("il", apres=rf + 1)
pm = ix("promesses")
P.b(il, V_("ardoises_mousse"), inn=0.5, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={pm, ix("verite")},   # il dit la vérité : le toit vu de près
    pages=[(il, pm), (pm + 1, ix("verite"))])                                                                    # (14/11 : « fait » restait 0,14 s seul)
ab = ix("leau", 2)
P.b(ab, P_("faitiere_croute"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.52, 1.1), big={ix("abime")})                   # l'eau de javel abîme les tuiles
et = ix("et", apres=ix("tuiles"))
P.b(et, V_("toit_ouvert"), inn=1.0, c0=(0.5, 0.40, 1.18), c1=(0.5, 0.40, 1.22), big={ix("reparation")})      # la réparation : toiture déposée (autocollant en bas hors cadre)

# ---- la solution : M.Y Rénovation, produit DALEP ---------------------------------------------------------------------------------
lg = ix("chez"); nu = ix("nutilise")
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=470); P.said(lg, nu - 1)       # « Chez M.Y Rénovation, Michael »
P.b(nu, P_("dalep"), c0=(0.5, 0.5, 1.0), c1=(0.615, 0.53, 1.75), big={ix("professionnel")})                 # de la maison au BIDON « DALEP 2100 »
ag = ix("et", apres=nu + 1)
P.b(ag, P_("materiel"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.55, 1.06), big={ix("agree")})                         # agréé : le matériel prêt au pied de la maison
P.chip("Agréé DALEP", tw(ix("agree")), tw(ix("ensuite")) - 0.02, 110, 760, cls="or grand", ic="check")   # coche foncée (check=True : jaune sur jaune, invisible)

# ---- il s'occupe de tout -----------------------------------------------------------------------------------------------------------
en = ix("ensuite")
P.b(en, P_("pulve_large"), wipe=True, c0=(0.62, 0.45, 1.0), c1=(0.64, 0.42, 1.08), big={ix("tout")})          # il s'occupe de tout : sur l'échelle, au travail
br = ix("brossage")
P.b(br, V_("brossage"), inn=4.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={br})                          # brossage : LUI, la brosse sur les tuiles
ne = ix("nettoyage")
P.b(ne, P_("gouttiere"), c0=(0.6, 0.5, 1.0), c1=(0.62, 0.5, 1.08), big={ix("gouttieres")})                    # les gouttières
pu = ix("pulverisation")
P.b(pu, V_("pulverisation"), inn=8.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={pu})                       # la pulvérisation du traitement (gros plan)

# ---- le prix, la garantie, le délai -----------------------------------------------------------------------------------------------
fo = ix("forfait"); NB = ix("12", opt=True) or ix("douze")         # Whisper écrit « 12 » ou « douze »
P.b(fo, P_("lance"), wipe=True, c0=(0.45, 0.5, 1.0), c1=(0.47, 0.5, 1.08), big={NB, ix("euros", opt=True) or NB + 1})       # forfait : la lance sur les tuiles
P.chip("dès 12 € / m²", tw(NB), tw(ix("assurance")) - 0.02, 110, 760, cls="or grand")
P.sfx("money", tw(NB) + 0.05, -3)
asr = ix("assurance")
P.b(asr, V_("ardoises_echelle"), inn=0.3, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("decennale")})     # décennale : ardoises neuves, l'échelle du couvreur
dv = ix("devis")
P.b(dv, MK(241), inn=2.0, c0=(0.38, 0.5, 1.0), c1=(0.38, 0.5, 1.04), big={ix("heures")})                     # un devis écrit sous 24 à 48 h

# ---- le bon client ---------------------------------------------------------------------------------------------------------------
si = ix("si", 2)
P.b(si, V_("maison_blanche"), inn=0.0, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.52, 0.5, 1.05), big={ix("proprement")})   # un travail propre : la maison repeinte
vo = ix("vous", apres=ix("proprement") + 1)
P.b(vo, V_("maison_finie"), inn=0.2, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("rencontrer")})        # le client qu'il veut : une maison finie, toit refait

# ---- appel final -----------------------------------------------------------------------------------------------------------------
rp = ix("remplissez")
P.b(rp, P_("faitage_neuf"), wipe=True, **KB, big={ix("formulaire")})                                         # « Remplissez le formulaire ci-dessous » : faîtage neuf
fa = ix("et", apres=rp + 1); der = len(P.words) - 1
P.chip("Formulaire ci-dessous", tw(ix("formulaire")), tw(fa) - 0.1, 110, 760, cls="or grand", ic="bas")
P.c(fa, "fin", title=P.rows((fa, der - 1, 66), (der, der, 76), box={der}, top=790), tlogo=tw(fa) - 0.1,
    tbtn=tw(der), tclick=tw(der) + 0.6, by=1060, ly=310, btn="Remplir le formulaire")                         # « et il vous rappelle personnellement. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
