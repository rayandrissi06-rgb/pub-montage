#!/usr/bin/env python3
"""PRO&TOIT — pub 03 « Ne passez pas le Kärcher sur votre toit » (script 3). Voix ENREGISTRÉE (voix off/), outils/voix_complete.sh.
   Le nettoyeur haute pression en plans libres de droits (jamais une photo du client : p039, lance sur un toit, est ÉCARTÉE ici) ;
   la mousse, le démoussage, la zinguerie = ses photos ; cartes : logo, carte de la Manche, carton de fin.
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/pubs/p03_karcher/plan.py" """
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, aigus, sons_sous_voix, pin_sous_logo, zone_photo, carton_logo, carton_fin
ix = ancre(P); pin_sous_logo(P); sons_sous_voix(P)
ALERTE = P.theme("alerte")

# ---- accroche : le nettoyeur haute pression sur le toit, arrêtez -------------------------------------------------------------------
ne = ix("nettoyeur"); su = ix("sur"); ar = ix("arretez")
P.b(0, PX(9245565), inn=0.8, c0=(0.68, 0.45, 1.0), c1=(0.66, 0.45, 1.06), big={ne, ix("pression")},          # VIDÉO : la lance haute pression, le jet
    seq=[dict(i=su, src=P_("maison_ardoise"), c0=(0.5, 0.35, 1.0), c1=(0.5, 0.33, 1.08))])                   # « sur votre toit » : le toit d'une maison
P.chip("Arrêtez tout de suite", tw(ar), P.t(ix("cest")) - 0.1, 110, 760, cls="nuit grand", ic="croix", icColor=ALERTE)
P.sfx("stamp", tw(ar) + 0.05, -3)

# ---- le réflexe ------------------------------------------------------------------------------------------------------------------
ce = ix("cest"); mo = ix("mousse")
P.b(ce, P_("tuiles_mousse"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), big={ix("reflexe"), mo})   # le réflexe… la mousse arrive : des tuiles moussues
on = ix("on", apres=mo + 1)
P.b(on, PX(8242982), inn=1.0, c0=(0.4, 0.58, 1.25), c1=(0.42, 0.56, 1.3), big={ix("projette"), ix("propre")})   # on monte avec le nettoyeur et on projette

# ---- ce que fait le jet --------------------------------------------------------------------------------------------------------
sa = ix("sauf")
P.b(sa, PX(5018919), inn=0.2, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("abime"), ix("poreuses")},   # le jet abîme la surface des tuiles (plan de 3,7 s)
    seq=[dict(i=ix("rend") - 1, src=P_("ardoises_pente"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.55, 1.08))])     # plus poreuses : des ardoises tachées
do = ix("donc")
P.b(do, P_("grange_mousse"), c0=(0.5, 0.4, 1.0), c1=(0.5, 0.38, 1.08), big={ix("revient")})               # la mousse revient plus vite : un toit couvert de mousse
il = ix("et", apres=ix("revient"))
P.b(il, PX(39918375), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("infiltre")})                # l'eau s'infiltre : elle goutte du toit

# ---- PRO&TOIT fait autrement -------------------------------------------------------------------------------------------------
cv = ix("couvreur"); br = ix("brossage")
carton_logo(P, ix, cv, br - 1)                                                                              # « Cameron, couvreur chez PRO&TOIT, fait autrement : »
pr = ix("produit")
P.b(br, P_("maison_bois_chantier"), c0=(0.36, 0.42, 1.15), c1=(0.3, 0.38, 1.35), big={br, ix("demoussage")},   # brossage et démoussage : sur le toit, le traitement
    seq=[dict(i=pr - 2, src=P_("avant_apres_ardoise"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])           # avant | après : les mêmes ardoises propres
P.chip("Produit pro · fabriqué en France", tw(ix("france")), tw(ix("puis")) - 0.02, 110, 760, cls="or grand", ic="check")
pu = ix("puis"); zi = ix("zinguerie")
P.b(pu, P_("couvreur_toit"), wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.52, 0.42, 1.07), big={ix("controle")},    # contrôle des tuiles : un couvreur sur le toit
    seq=[dict(i=zi - 3, src=P_("noue_finie"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))])                    # et de la zinguerie : la noue en zinc
le = ix("le", apres=zi)
VINGT = ix("20", opt=True) or ix("vingt")
P.b(le, P_("faitage_ardoise"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.07), big={VINGT, ix("experience")})
P.chip("20 ans · de père en fils", tw(VINGT), P.t(ix("et", apres=VINGT + 1)) - 0.12, 110, 760, cls="or grand")

# ---- l'offre ---------------------------------------------------------------------------------------------------------------------
et = ix("et", apres=VINGT + 1)
QZ = ix("15", opt=True) or ix("quinze")
P.b(et, P_("toit_repeint"), wipe=True, c0=(0.5, 0.66, 1.25), c1=(0.52, 0.66, 1.32), big={QZ, ix("remise")})        # le toit propre, fini
P.chip("−15 % sur le démoussage", tw(QZ), tw(ix("avec", apres=QZ)) - 0.02, 110, 760, cls="or grand")
P.sfx("money", tw(QZ) + 0.05, -3)
P.chip("Devis et déplacement gratuits", tw(ix("devis", apres=QZ)), tw(ix("autour")) - 0.08, 110, 760, cls="or grand", ic="check")

# ---- la zone, le formulaire ------------------------------------------------------------------------------------------------------
au = ix("autour"); rp = ix("remplissez")
zone_photo(P, ix, au, P_("terrasse_apres"))                                   # une réalisation finie (cartes : logo + fin seulement, retour v4)
carton_fin(P, ix, rp)

pages_optimales(P)

if __name__ == "__main__":
    P.build(aigus(versions(CLIENT, P.t(cv - 1) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1))))
