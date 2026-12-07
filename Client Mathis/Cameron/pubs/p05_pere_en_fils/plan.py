#!/usr/bin/env python3
"""PRO&TOIT — pub 05 « De père en fils » (script 5). Voix ENREGISTRÉE (voix off/), outils/voix_complete.sh.
   L'accroche en plan libre de droits ANONYME (silhouette sur une charpente dans la brume : on ne prétend pas que c'est Cameron ni
   son père) ; le métier, les garanties, les cinq métiers = ses photos ; cartes : logo, carton de fin.
   ⚠ « avec son père » : aucune photo présentée comme le père (on ne sait pas qui est qui) -> deux hommes au travail sur un hangar.
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/pubs/p05_pere_en_fils/plan.py" """
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, aigus, sons_sous_voix, pin_sous_logo, zone_photo, carton_fin
ix = ancre(P); pin_sous_logo(P); sons_sous_voix(P)

# ---- accroche : dans cette famille, on monte sur les toits ---------------------------------------------------------------------
VINGT = ix("20", opt=True) or ix("vingt")
P.b(0, PX(34704438), inn=0.5, c0=(0.42, 0.42, 1.0), c1=(0.42, 0.4, 1.06), big={ix("famille"), ix("toits")})   # VIDÉO : une silhouette grimpe sur une charpente
P.chip("20 ans · de père en fils", tw(ix("pere")), tw(ix("ce")) - 0.02, 110, 760, cls="or grand")
ce = ix("ce")
P.b(ce, P_("pose_ecran"), c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.07), big={ix("metier"), ix("hasard")})       # un métier : un couvreur pose les liteaux

# ---- PRO&TOIT : appris sur les toits, avec son père ----------------------------------------------------------------------------
ch = ix("chez"); cm = ix("appris") - 2                                                                       # « Chez PRO&TOIT, | Cameron a appris… »
P.sfx("riser", t(ch) - 0.05, -5)
P.c(ch, "logo", wipe=True, dark=True, title=P.rows((ch, cm - 1, 84), top=520), tlogo=tw(ch) + 0.25, nosfx=True, ly=760)
P.b(cm, P_("hangar"), c0=(0.45, 0.6, 1.35), c1=(0.47, 0.58, 1.42), big={ix("toits", apres=cm), ix("pere", apres=cm)})   # deux hommes au travail sur un toit
en = ix("en", apres=ix("pere", apres=cm))
P.b(en, P_("toit_repeint"), wipe=True, c0=(0.5, 0.66, 1.25), c1=(0.52, 0.66, 1.32), big={ix("faite"), ix("annees")})   # une toiture bien faite
pa = ix("pas", apres=ix("annees"))
P.b(pa, P_("maison_utilitaire"), c0=(0.62, 0.5, 1.4), c1=(0.62, 0.48, 1.46), big={ix("livraison")})   # pas le jour de la livraison : une maison finie (plaque de l'utilitaire hors cadre)

# ---- il explique tout avant de commencer ---------------------------------------------------------------------------------------
cp = ix("cest", apres=pa)
P.b(cp, PX(7822026), inn=0.5, wipe=True, c0=(0.42, 0.5, 1.0), c1=(0.42, 0.5, 1.05), big={ix("explique"), ix("commencer")})   # il explique : un document qu'on remplit ensemble
un = ix("un", apres=ix("commencer"))
P.b(un, MK(241), inn=1.0, c0=(0.4, 0.5, 1.0), c1=(0.4, 0.5, 1.05), big={ix("detaille")})                     # un devis détaillé
P.chip("Devis détaillé étape par étape", tw(ix("detaille")), tw(ix("une", apres=un + 1)) - 0.02, 110, 760, cls="or grand", ic="document")
mi = ix("une", apres=un + 1)
P.b(mi, P_("peinture_toit"), c0=(0.5, 0.5, 1.0), c1=(0.52, 0.48, 1.07), big={ix("chantier")})                # une mise en place de chantier claire
ga = ix("des", apres=ix("chantier"))
P.b(ga, P_("liteaux_neufs"), wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07), big={ix("ecrites"), ix("decennale")})
P.chip("Garanties écrites", tw(ix("ecrites")), tw(ix("assurance")) - 0.02, 110, 760, cls="or grand", ic="check")
P.chip("Assurance décennale", tw(ix("decennale")), tw(ix("couverture")) - 0.02, 110, 760, cls="or grand", ic="check")

# ---- ses métiers : un défilé, une photo par métier -----------------------------------------------------------------------------
co = ix("couverture"); zi = ix("zinguerie"); de = ix("demoussage"); rep = ix("reparation"); pe = ix("peinture")
P.b(co, P_("faitage_ardoise"), wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.5, 0.43, 1.05), big={co, zi, de, rep, pe},
    seq=[dict(i=zi, src=P_("noue_finie"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)),
         dict(i=de, src=P_("avant_apres_ardoise"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05)),
         dict(i=rep, src=P_("charpente_ouvrier"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.05)),
         dict(i=pe, src=P_("pignon_apres"), c0=(0.4, 0.45, 1.0), c1=(0.42, 0.45, 1.05))])
us = ix("un", apres=pe)
P.b(us, P_("rue_utilitaire"), c0=(0.5, 0.42, 1.0), c1=(0.5, 0.42, 1.06), big={ix("interlocuteur"), ix("fin")})   # un seul interlocuteur : l'homme et l'utilitaire

# ---- la zone, le formulaire ------------------------------------------------------------------------------------------------------
il = ix("il", apres=ix("fin")); rp = ix("remplissez")
zone_photo(P, ix, il, P_("facade_propre"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.43, 1.06))                         # il se déplace autour de… : une façade finie
P.chip("Déplacement gratuit", tw(ix("gratuitement", apres=il)), tw(ix("autour", apres=il)) + 0.9, 110, 760, cls="or grand", ic="check")
carton_fin(P, ix, rp)

pages_optimales(P)

if __name__ == "__main__":
    P.build(aigus(versions(CLIENT, P.t(ch) - 0.12, MUSIQUES["p05"], fin=P.e(len(P.words) - 1))))
