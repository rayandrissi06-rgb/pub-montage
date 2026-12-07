#!/usr/bin/env python3
"""PRO&TOIT — pub 04 « Le test de 10 secondes » (script 4). Voix ENREGISTRÉE (voix off/), outils/voix_complete.sh.
   Les signes à chercher (tuile glissée, zone verte, gouttière, solin) = ses photos de toits ; l'accroche en plan libre de droits
   (quelqu'un sort et regarde la maison) ; cartes : logo, carte de la Manche, carton de fin.
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/pubs/p04_test_10_secondes/plan.py" """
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

# ---- accroche : sortez, regardez votre toit 10 secondes ------------------------------------------------------------------------
pe = ix("pendant"); DIX = ix("10", opt=True) or ix("dix")
P.b(0, PX(33476223), inn=0.5, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06), big={ix("sortez"), ix("toit")},      # VIDÉO : un homme sort et marche vers une maison
    seq=[dict(i=pe, src=P_("pignon_avant"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.06))])                    # il regarde le pignon et le toit
P.chip("10 secondes", tw(DIX), tw(ix("voici")) - 0.02, 110, 760, cls="or grand", ic="horloge")
vo = ix("voici")
P.b(vo, P_("maison_ardoise"), c0=(0.5, 0.4, 1.0), c1=(0.5, 0.36, 1.08), big={ix("chercher")})             # voici ce qu'il faut chercher : un toit vu de la rue

# ---- les signes ------------------------------------------------------------------------------------------------------------------
u1 = ix("une"); u2 = ix("une", apres=u1 + 1); u3 = ix("une", apres=u2 + 1); so = ix("solin")
P.b(u1, P_("toit_eventre"), wipe=True, c0=(0.62, 0.35, 1.25), c1=(0.6, 0.35, 1.32), big={ix("tuile"), ix("glisse")})     # une tuile qui a glissé
P.b(u2, P_("tuiles_mousse"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), big={ix("verte"), ix("noircie")})      # une zone verte ou noircie
P.b(u3, PX(38748309), inn=1.0, c0=(0.5, 0.55, 1.0), c1=(0.5, 0.55, 1.06), big={ix("gouttiere")})             # une gouttière
P.b(so - 2, P_("noue_ouverte"), c0=(0.6, 0.45, 1.0), c1=(0.6, 0.45, 1.08), big={so, ix("decolle")})          # un solin qui se décolle : le zinc, les liteaux à nu
ce = ix("ce", apres=so)
inf = ix("infiltration")
P.b(ce, PX(39918375), inn=0.5, wipe=True, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), big={ix("details"), inf})   # pas des détails : l'eau qui goutte
et = ix("et", apres=inf)
P.b(et, P_("maison_bois_avant"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.07), big={ix("rue")})                  # visibles de la rue : une maison vue de la rue

# ---- PRO&TOIT --------------------------------------------------------------------------------------------------------------------
cv = ix("couvreur"); dp = ix("depuis", apres=cv)
carton_logo(P, ix, cv, dp - 1)
VINGT = ix("20", opt=True) or ix("vingt")
pl = ix("plus")
P.b(dp, P_("faitage_ardoise"), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.42, 1.07), big={VINGT})
P.chip("20 ans · de père en fils", tw(VINGT), tw(pl) - 0.02, 110, 760, cls="or grand")
P.b(pl, P_("pose_ecran"), wipe=True, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.07), big={ix("tot"), ix("coute")})   # plus on repère tôt, moins ça coûte

# ---- son déplacement, son devis -----------------------------------------------------------------------------------------------
si = ix("si"); ex = ix("examine")
P.b(si, P_("rue_utilitaire"), wipe=True, c0=(0.5, 0.42, 1.0), c1=(0.5, 0.42, 1.06), big={ix("signes"), ix("gratuitement")},   # il se déplace : l'utilitaire
    seq=[dict(i=ex, src=P_("couvreur_toit"), c0=(0.5, 0.45, 1.0), c1=(0.52, 0.42, 1.07))])                  # examine votre toiture
dv = ix("devis"); et2 = ix("et", apres=ex + 1)
P.b(et2, MK(241), inn=1.0, c0=(0.4, 0.5, 1.0), c1=(0.4, 0.5, 1.05), big={dv, ix("detaille")})               # un devis écrit, clair
P.chip("Devis gratuit, clair et détaillé", tw(dv), tw(ix("assure")) - 0.02, 110, 760, cls="or grand", ic="check")
asr = ix("assure"); it = ix("intervention")
P.b(asr, P_("utilitaire_logo"), wipe=True, c0=(0.66, 0.55, 1.0), c1=(0.68, 0.55, 1.06), big={ix("decennale"), ix("rapide")})
P.chip("Assuré en décennale", tw(ix("decennale")), tw(it) - 0.02, 110, 760, cls="or grand", ic="check")
P.chip("Intervention rapide", tw(ix("rapide")), tw(ix("autour")) - 0.08, 110, 760, cls="or grand", ic="check")

# ---- la zone, le formulaire ------------------------------------------------------------------------------------------------------
au = ix("autour"); rp = ix("remplissez")
zone_photo(P, ix, au, P_("pignon_apres"), c0=(0.4, 0.45, 1.0), c1=(0.42, 0.42, 1.06))                                   # une réalisation finie (cartes : logo + fin seulement, retour v4)
carton_fin(P, ix, rp)

pages_optimales(P)

if __name__ == "__main__":
    P.build(aigus(versions(CLIENT, P.t(cv - 1) - 0.12, MUSIQUES["p04"], fin=P.e(len(P.words) - 1))))
