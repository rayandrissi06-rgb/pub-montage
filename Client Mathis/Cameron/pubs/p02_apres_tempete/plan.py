#!/usr/bin/env python3
"""PRO&TOIT — pub 02 « Après la tempête, on sonne à votre porte » (script 2). Voix ENREGISTRÉE par l'utilisateur (voix off/),
   montée par outils/voix_complete.sh ; avant : voix MAQUETTE pour essayer à sec.
   L'histoire (tempête, l'inconnu au portail, le prix sur le pas de la porte) en plans libres de droits ; PRO&TOIT = ses photos ;
   cartes : logo, devis détaillé (les 4 étapes dites), carte de la Manche, carton de fin. Aucune photo présentée comme « Cameron ».
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/pubs/p02_apres_tempete/plan.py" """
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import (P_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, aigus, sons_sous_voix, pin_sous_logo, zone_photo, carton_logo, carton_fin)
ix = ancre(P); pin_sous_logo(P); sons_sous_voix(P)
ALERTE = P.theme("alerte")

# ---- accroche : après la tempête, des inconnus sonnent -------------------------------------------------------------------------
so = ix("sonnent")
P.b(0, PX(3864101), inn=1.0, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.06), big={ix("tempete")},             # VIDÉO : les arbres dans la tempête
    seq=[dict(i=ix("inconnus") - 1, src=PX(5470906), inn=0.5, c0=(0.62, 0.5, 1.0), c1=(0.62, 0.5, 1.06))])          # un doigt sur la sonnette
po = ix("pour")
fa = ix("faites")
P.b(po, PX(6406114), inn=1.0, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.05), big={ix("toit"), ix("attention")})   # un inconnu au portail d'une maison
P.chip("Attention", tw(ix("attention")), tw(ix("le", apres=fa)) - 0.02, 110, 760, cls="nuit grand", ic="alerte", icColor=ALERTE)
P.sfx("stamp", tw(ix("attention")) + 0.05, -4)

# ---- l'histoire ------------------------------------------------------------------------------------------------------------------
le = ix("le", apres=fa)
tu = ix("tuiles")
P.b(le, PX(3610831), inn=1.0, wipe=True, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), big={ix("vent")},         # le vent est tombé : les nuages qui filent
    seq=[dict(i=tu - 1, src=P_("toit_eventre"), c0=(0.5, 0.45, 1.0), c1=(0.47, 0.45, 1.08))])              # les tuiles sont par terre : le toit éventré
qu = ix("et", apres=tu)
P.b(qu, PX(6406085), inn=1.0, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.05), big={ix("porte"), ix("passait")})   # quelqu'un se présente au portail, un bloc à la main
il = ix("il", apres=ix("vu"))
pr = ix("prix")
P.b(il, PX(38949053), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("monter")},                 # il propose de monter : un homme et son échelle
    seq=[dict(i=pr - 2, src=PX(8478946), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])               # un prix griffonné sur un papier
P.chip("Prix sur le pas de la porte", tw(ix("pas", apres=pr)), tw(ix("cest", apres=pr)) - 0.02, 110, 760, cls="nuit grand", ic="croix", icColor=ALERTE)
ce = ix("cest", apres=pr)
P.b(ce, MK(4737), inn=1.0, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05), big={ix("souvent")})                    # trop souvent : un couple inquiet

# ---- PRO&TOIT : un couvreur d'ici ---------------------------------------------------------------------------------------------
cv = ix("couvreur"); lu = ix("lui")
dp = ix("depuis", apres=cv)
carton_logo(P, ix, cv, dp - 1, cm=lu - 1, titre_fin=cv)                                                    # « Cameron, lui, est couvreur chez PRO&TOIT »
VINGT = ix("20", opt=True) or ix("vingt")
asr = ix("assure")
P.b(dp, P_("faitage_ardoise"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.07), big={VINGT, ix("decennale")})
P.chip("20 ans · de père en fils", tw(VINGT), tw(asr) - 0.02, 110, 760, cls="or grand")
P.chip("Assuré en décennale", tw(asr), tw(ix("et", apres=asr)) - 0.02, 110, 760, cls="or grand", ic="check")
et = ix("et", apres=asr)
P.b(et, P_("rue_utilitaire"), wipe=True, c0=(0.5, 0.42, 1.0), c1=(0.5, 0.42, 1.06), big={ix("region"), ix("passage")}, pin="manche")   # dans votre région : l'utilitaire et la maison

# ---- son déplacement, son devis -----------------------------------------------------------------------------------------------
dg = ix("deplace")
ex = ix("examine")
P.b(dg - 2, P_("pignon_avant"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.55, 1.06), big={ix("gratuitement")},         # il se déplace : un homme PRO&TOIT devant la maison
    seq=[dict(i=ex, src=P_("couvreur_toit"), c0=(0.5, 0.45, 1.0), c1=(0.52, 0.42, 1.07))])                  # examine la toiture : sur le toit
d0 = ix("et", apres=ex); de = ix("description")
P.b(d0, MK(241), inn=1.0, wipe=True, c0=(0.4, 0.5, 1.0), c1=(0.4, 0.5, 1.05), big={ix("detaille"), ix("chantier"), ix("garanties")},   # un devis écrit, détaillé
    seq=[dict(i=ix("mise"), src=P_("liteaux_neufs"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))])             # mise en place du chantier : la couverture en cours
P.chip("Devis détaillé étape par étape", tw(ix("detaille")), tw(ix("mise")) - 0.02, 110, 760, cls="or grand", ic="document")
vs = ix("vous", apres=ix("garanties"))
P.b(vs, P_("logo_van_37"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.56, 1.1), big={ix("affaire")})          # vous savez à qui vous avez affaire : son logo

# ---- la zone, le formulaire ------------------------------------------------------------------------------------------------------
au = ix("autour"); rp = ix("remplissez")
zone_photo(P, ix, au, P_("pignon_apres"), c0=(0.4, 0.45, 1.0), c1=(0.42, 0.42, 1.06))                                   # une réalisation finie (cartes : logo + fin seulement, retour v4)
carton_fin(P, ix, rp)

pages_optimales(P)

if __name__ == "__main__":
    P.build(aigus(versions(CLIENT, P.t(lu - 1) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1))))
