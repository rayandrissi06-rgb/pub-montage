#!/usr/bin/env python3
"""PRO&TOIT — pub 01 « Le seau dans le salon » (script 1 de « Script 1 _ cameronn.md »). Voix ENREGISTRÉE par l'utilisateur
   (voix off/Script Cameron.m4a), montée par outils/voix_complete.sh ; avant : voix MAQUETTE (outils/maquette.py) pour essayer à sec.
   Méthode (Maykael / JF Toiture) : l'histoire (la nuit, la pluie, le seau, le temps qui passe) en plans libres de droits ; les
   dégâts et le travail = SES photos de chantiers ; cartes : logo, carte de la Manche, carton de fin. Aucune preuve inventée ;
   aucune photo présentée comme « Cameron » (on ne sait pas qui il est sur les photos).
   Les mots sont visés par leur TEXTE (choix.ancre) : le plan se recale tout seul sur la prise gardée.
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/pubs/p01_seau_salon/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import P_, KB, MK, PX, MUSIQUES, ancre, pages_optimales, aigus, sons_sous_voix, pin_sous_logo, zone_photo, carton_logo, carton_fin
ix = ancre(P); pin_sous_logo(P); sons_sous_voix(P)

# ---- accroche : 3 h du matin, la pluie, la goutte dans le seau --------------------------------------------------------------------
H3 = ix("3", opt=True) or ix("trois")
P.b(0, PX(6944077), inn=0.0, c0=(0.25, 0.5, 1.0), c1=(0.27, 0.5, 1.05), big={H3, ix("heures")})           # VIDÉO : la nuit, un homme réveillé dans son lit (son réveil dit 4:40 -> hors cadre, x 0,78)
pl = ix("il", apres=ix("matin") + 1)
go = ix("goutte")
P.b(pl, PX(4458918), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("pleut"), go, ix("seau")},     # il pleut : la pluie sur la vitre, la nuit
    seq=[dict(i=go, src=PX(26793259), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05))])                   # une goutte qui tombe (ralenti)

# ---- on remet à demain -------------------------------------------------------------------------------------------------------------
vo = ix("vous", apres=ix("seau") + 1)
P.b(vo, PX(6944078), inn=6.0, wipe=True, c0=(0.66, 0.55, 1.0), c1=(0.66, 0.55, 1.05), big={ix("seau", 2), ix("coucher")})   # « avant d'aller vous coucher » : le même homme se couche (3696025 = seau DEHORS dans un jardin : écarté)
en = ix("en", apres=ix("coucher"))
P.b(en, MK(28902), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("demain")})                    # « on regardera demain » : le réveil
pu = ix("puis")
P.b(pu, MK(28901), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), big={ix("semaine"), ix("prochaine")}) # demain devient la semaine prochaine : le sablier (2847 / 2848 : « MONEY », « HOLIDAY » écrits)

# ---- pendant ce temps : l'eau fait son chemin ---------------------------------------------------------------------------------------
pe = ix("pendant")
iso = ix("isolation")
P.b(pe, PX(39918375), inn=0.5, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={iso},              # l'eau qui goutte du toit
    seq=[dict(i=iso - 2, src=P_("noue_ouverte"), c0=(0.35, 0.55, 1.0), c1=(0.33, 0.55, 1.08))])              # « dans l'isolation » : liteaux et isolant à nu
at = ix("atteint")
P.b(at, P_("charpente_pourrie"), c0=(0.5, 0.5, 1.0), c1=(0.52, 0.48, 1.08), big={ix("charpente")})          # la charpente : planches pourries
ce = ix("et", apres=ix("charpente") + 1)
P.b(ce, P_("toit_eventre"), c0=(0.5, 0.45, 1.0), c1=(0.47, 0.45, 1.08), big={ix("reparation"), ix("renovation")})   # la réparation devient une rénovation

# ---- PRO&TOIT ----------------------------------------------------------------------------------------------------------------------
cv = ix("couvreur"); vt = ix("voit")
carton_logo(P, ix, cv, vt - 1)                                                                              # « Cameron, couvreur chez PRO&TOIT, »
VINGT = ix("20", opt=True) or ix("vingt")
P.b(vt, P_("faitage_ardoise"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.07), big={VINGT, ix("ans")})           # 20 ans de métier : un couvreur au faîtage
P.chip("20 ans · de père en fils", tw(VINGT), P.t(ix("et", apres=VINGT + 1)) - 0.12, 110, 760, cls="or grand")
et = ix("et", apres=VINGT + 1)
fu = ix("fuite")
P.b(et, PX(38748309), inn=1.0, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={fu, ix("attendre")})   # une petite fuite : l'eau qui déborde du toit

# ---- sa méthode : chercher d'où vient l'eau, réparer ce qui doit l'être ---------------------------------------------------------
ch = ix("chez", apres=fu)
P.b(ch, P_("couvreur_toit"), wipe=True, c0=(0.5, 0.45, 1.0), c1=(0.52, 0.42, 1.07), big={ix("neuve")})      # pas une toiture neuve : un couvreur monte voir
on = ix("on", apres=ix("neuve") + 1); re_ = ix("repare")
P.b(on, P_("ardoises_pente"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), big={ix("vient"), re_},              # d'où vient l'eau : sur le toit
    seq=[dict(i=re_, src=P_("noue_finie"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))])                       # on répare ce qui doit l'être : la noue refaite
                                                                                                             # (un seul plan : « l'eau, et on répare » dit d'un souffle)

# ---- garanties ---------------------------------------------------------------------------------------------------------------------
it = ix("intervention"); asr = ix("assurance"); dp = ix("deplacement")
P.b(it, P_("utilitaire_logo"), wipe=True, c0=(0.66, 0.55, 1.0), c1=(0.68, 0.55, 1.06), big={ix("rapide")},   # le logo de l'utilitaire entier dans le cadre
    seq=[dict(i=asr, src=P_("liteaux_neufs"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07)),
         dict(i=dp, src=P_("rue_utilitaire"), c0=(0.5, 0.42, 1.0), c1=(0.5, 0.42, 1.06))])
P.chip("Intervention rapide", tw(ix("rapide")), tw(asr) - 0.02, 110, 760, cls="or grand", ic="check")
P.chip("Assurance décennale", tw(ix("decennale")), tw(dp) - 0.02, 110, 760, cls="or grand", ic="check")
P.chip("Devis gratuit", tw(ix("gratuits")), tw(ix("autour")) - 0.08, 110, 760, cls="or grand", ic="check")

# ---- la zone, le formulaire ------------------------------------------------------------------------------------------------------
au = ix("autour"); rp = ix("remplissez")
zone_photo(P, ix, au, P_("toit_repeint"), c0=(0.5, 0.66, 1.25), c1=(0.52, 0.66, 1.32))                                   # une réalisation finie (cartes : logo + fin seulement, retour v4)
carton_fin(P, ix, rp)

pages_optimales(P)

if __name__ == "__main__":
    P.build(aigus(versions(CLIENT, P.t(cv - 1) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1))))
