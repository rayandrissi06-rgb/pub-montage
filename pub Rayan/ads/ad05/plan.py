#!/usr/bin/env python3
"""Pub 05 — « Vous construisez des maisons individuelles et vous recherchez plus de chantiers ? » (accroche tournée à l'intérieur du chantier,
   Rayan entre dans la pièce en parlant, t-shirt gris, rush 0080). L'accroche du script (« le bouche-à-oreille ne fera jamais grandir… »)
   n'a pas été tournée : on garde celle du tournage, suivie du système, de la promesse (devis chaque mois) et de la preuve T&T.
   Le bouton final est en voix off (prise du porche) sur un carton de fin : aucune prise du bouton n'existe dans cette tenue.
   Fil rouge visuel : la recherche (« plus de chantiers » tapé dans une barre de recherche, qui revient « trouvé » sur le carton de fin).
   t(i) = début du mot i de words.json (s), f2t(n) = image n du montage."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
c.sfx_duck_db = 4                                             # la voix d'abord : bruitages atténués sous la parole
for f in ("tt-construction.png", "tt-construction-t.png", "chantier-maison.jpg"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — Rayan entre dans la pièce : « vous construisez des maisons individuelles et vous recherchez plus de chantiers »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 4, layout=[("s", 0, 2), ("b", 3, 4)], size=112, small=48, y=1400)              # VOUS CONSTRUISEZ DES / MAISONS INDIVIDUELLES
B.icon(c, c.cam, "house", 540, 830, 170, 0.12, f2t(52), draw=True, hard_out=True, sfx=("write", -1), sw=2.0)
c.punch(t(3), 1.06)
c.sfx("cutzoom", f2t(52))
c.emph(5, 10, layout=[("s", 5, 7), ("b", 8, 10)], size=118, y=1255)                     # ET VOUS RECHERCHEZ / PLUS DE CHANTIERS
B.search_bar(c, c.cam, t(7) - 0.12, t(8) - 0.02, 0.62, f2t(100), "plus de chantiers", y=262)
c.punch(t(10), 1.06)

# ───────────── 0:03.3 LE SYSTÈME — la pièce « système » s'emboîte dans « votre entreprise »
c.sfx("cutzoom", f2t(100))
c.emph(11, 15, layout=[("b", 11, 13), ("s", 14, 15)], size=118, y=1255)                  # J'AI UN SYSTÈME / QUE J'IMPLÉMENTE
B.plug_in(c, c.cam, t(13) - 0.04, t(17), t(19), t(21) + 0.15, y=262)   # reste un peu sur le plan large
c.sfx("cutzoom", f2t(139))
c.emph(16, 19, layout=[("s", 16, 17), ("b", 18, 19)], size=110, y=1255)                  # DIRECTEMENT DANS / VOTRE ENTREPRISE
c.punch(t(18), 1.06)
# plan large dans la pièce, puis plan de coupe : le chantier
c.flash(f2t(188), 0.4, 0.24); c.sfx("whoosh", f2t(188), -2)
c.emph(20, 30, layout=[("s", 20, 23), ("b", 24, 26), ("s", 27, 29), ("b", 30, 30)], size=112, small=48, y=1290,
       until=f2t(258), across=True)                           # ET QUI A MÊME / PERMIS DE GÉNÉRER / CE GENRE DE / CHANTIER (une page, par-dessus la coupe)
c.flash(f2t(226), 0.45, 0.26); c.sfx("whoosh", f2t(226), -1); c.sfx("shutter", f2t(226) + 0.01)
B.tag_pill(c, c.cam, t(24), f2t(258), "Chantier généré", y=300, icon_name="check")   # arrive sur « permis de générer », reste sur le plan de coupe

# ───────────── 0:08.6 LA PROMESSE — des devis toutes les semaines, chaque mois
c.sfx("cutzoom", f2t(258))
c.norm(31, 33)                                                # AVEC CE SYSTÈME
with c.card(286, 371) as k:
    k.emph(34, 40, layout=[("s", 34, 36), ("b", 37, 37), ("b", 38, 40)], size=104, small=50, y=330, until=k.t1)
    #                                                           VOUS ALLEZ RECEVOIR / PLUSIEURS / DEMANDES DE DEVIS
    B.week_timeline(c, k, t(37), t(40), counts=(2, 1, 2, 2), y=1040, month=(t(41) - 0.25, "chaque mois"))
c.sfx("riser_short", f2t(286) - 0.02); c.sfx("whoosh", f2t(286)); c.sfx("shutter", f2t(286) + 0.01); c.sfx("bass", f2t(286), -4)
c.sfx("whoosh", f2t(371), -2)

# ───────────── 0:12.4 LA PREUVE — T&T Construction : la publicité, puis les demandes reçues
c.sfx("cutzoom", f2t(371))
c.norm(43, 44)                                                # PAR EXEMPLE
c.cam.hide_captions(t(45), f2t(424))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(45) - 0.02, f2t(424), y=1150, width=250, ratio=1.182, hard_out=True)
c.punch(t(46), 1.06, sfx=False)
with c.card(424, 574) as k:                                   # la carte reste jusqu'à juste avant « 400 »
    B.ad_post(c, k, k.t0 + 0.05, "assets/chantier-maison.jpg", "assets/tt-construction-t.png", top=220, w=720, img_h=300)
    B.stat_tiles(c, k, header=(48, 50, 790), size=420, gap=36, y=1055,                     # ON A APPORTÉ
                 tiles=[(51, 52, 57, [53, 55], "house"),                                  # 5 | DEMANDES DE / CONSTRUCTION DE / MAISON NEUVE
                        (58, 59, 62, [60], "wrench")],                                    # 8 | DEMANDES DE / RÉNOVATION COMPLÈTE
                 footer=(63, 66, 1370, "calendar"))                                       # EN MOINS D'UN MOIS
c.sfx("riser_short", f2t(424) - 0.02); c.sfx("whoosh", f2t(424)); c.sfx("shutter", f2t(424) + 0.01); c.sfx("bass", f2t(424), -4)
c.sfx("whoosh", f2t(574), -2)
c.emph(67, 74, layout=[("s", 67, 68), ("b", 69, 70), ("s", 71, 74)], size=118, small=44, underline=True, y=1265,
       until=f2t(659), count={69: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(69)); c.sfx("impact", t(69), -3); c.sfx("money", t(70)); c.sfx("money", t(70) + 0.35, -4)
c.punch(t(69), 1.10, sfx=False); B.shake(c, t(69), 14); c.flash(t(69), 0.3, 0.22)
B.money_rain(c, c.cam, t(69) + 0.05, f2t(659), n=14, seed=31)
for j in range(8): c.sfx("tick", t(69) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:22.0 APPEL À L'ACTION — Rayan au porche (autre tenue : c'est la seule prise du bouton) ;
#               la recherche « plus de chantiers » revient au-dessus de sa tête et aboutit au clic
c.flash(f2t(659), 0.5, 0.28); c.sfx("whoosh", f2t(659), -2); c.sfx("shutter", f2t(659) + 0.01)
c.cam.hide_captions(f2t(659), t(82))
B.cta_button(c, t(75) - 0.04, t(81) + 0.12, t(82))
B.search_bar(c, c.cam, f2t(659) + 0.1, f2t(659) + 0.3, 0.6, c.dur, "plus de chantiers", y=262, t_found=t(81) + 0.12, found="trouvé", hard_out=True)
c.sfx("cutzoom", f2t(709))
c.emph(82, 91, layout=[("s", 82, 85), ("b", 86, 87), ("s", 88, 91)], size=118, y=1255, until=c.dur)
#                                                               ET ON REGARDE ENSEMBLE / QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(86), 1.07)
c.sfx("pop", t(75) - 0.05, -2)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(31)); c.sfx("textpop", t(43))
for i in (3, 8, 11, 18, 24, 30, 37, 38, 69, 86): c.sfx("swoosh", t(i) + 0.03, -3)        # chaque gros mot en italique
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur l'arrivée de la carte « vous allez recevoir »)
c.cam_moves(intro=1.2)
DROP = f2t(286)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(91) + 0.4, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous) ; la rythmique entre avec la carte « vous allez recevoir »
VERSIONS = {
    "A_kidsontheporch": dict(track=M("ES_Kids on the Porch (Instrumental Version) - Iso Indies.mp3"), start=161.00 - DROP, under_voice_db=13.0, boost=END),
    "B_onmyway": dict(track=M("ES_On My Way - Aiyo.mp3"), start=101.85 - DROP, under_voice_db=12.5, boost=END),
    "C_letsjustforget": dict(track=M("ES_Let's Just Forget (Instrumental Version) - Windshield.mp3"), start=106.65 - DROP, under_voice_db=13.0,
                             breaks=[(DROP - 1.0, DROP)], boost=END),
}
c.music = VERSIONS["A_kidsontheporch"]
c.build()
c.mix_versions(VERSIONS)
