#!/usr/bin/env python3
"""Pub 14 — « le chantier de Benjamin » (script du 27/10), précédée de l'accroche selfie tournée juste après (rush 0239).
   Vlog sur le chantier d'un client qui préfère rester discret : 100 000 € de chiffre d'affaires par chantier, premier rendez-vous à
   32 € de publicité, première visite en moins d'une semaine, puis le formulaire. Rush 0237 = copie basse définition (.LRF).
   Rayan a refusé au tournage d'affirmer que c'est Signé qui a décroché CE chantier : rien à l'écran ne le dit.
   Fil rouge visuel : la conversation des sceptiques, le bandeau « chantier de Benjamin », la fiche anonyme, l'invitation, le dossier
   confidentiel (qui s'ouvre à la fin), l'étiquette 32 €, la chronologie jour par jour, le formulaire.
   t(i) = début du mot i de words.json (s), f2t(n) = image n du montage (timemap à l'identité : écrit après le resserrage)."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
c.sfx_duck_db = 4                                             # la voix d'abord : bruitages atténués sous la parole

# ───────────── 0:00 ACCROCHE SELFIE — « je trouve ça vraiment fou… »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 8, layout=[("s", 0, 6), ("b", 7, 8)], size=134, small=44, y=1330)                  # ALORS ENCORE UNE FOIS, JE TROUVE ÇA / VRAIMENT FOU
c.punch(t(7), 1.07)
c.sfx("whoosh", f2t(66), -3)                                  # le téléphone se tourne vers le chantier
c.emph(9, 21, layout=[("s", 9, 13), ("b", 14, 17), ("s", 18, 21)], size=104, y=1330)        # QU'AUJOURD'HUI IL Y AIT ENCORE / DES ENTREPRENEURS DU BÂTIMENT / QUI ME DISENT QUE
c.cam.hide_captions(t(22) + 0.25, t(33))                      # la conversation tient lieu de sous-titre
B.chat_thread(c, c.cam, [(t(22) - 0.05, "La pub, ça marche pas.", t(26) + 0.1),
                         (t(27) - 0.05, "Ça m'apportera jamais de projet.", t(30) + 0.12)], t(33), y=1150, w=760)
B.shake(c, t(26) + 0.1, 6)
c.emph(33, 40, layout=[("s", 33, 37), ("b", 38, 40)], size=112, small=42, y=1330)             # ALORS QU'AUJOURD'HUI AVEC LA PUBLICITÉ, / ON PEUT APPORTER
c.punch(t(38), 1.06)
c.emph(41, 44, layout=[("b", 41, 44)], size=120, y=1380, until=f2t(339))                     # CE GENRE DE CHANTIER
B.snapshot_frame(c, c.cam, f2t(270) + 0.05, f2t(339), label="Ce genre de chantier")

# ───────────── 0:11.3 « Je suis actuellement sur le chantier de Benjamin, l'un de nos partenaires » (trépied, plan d'ensemble)
c.flash(f2t(339), 0.5, 0.28); c.sfx("whoosh", f2t(339), -2); c.sfx("shutter", f2t(339) + 0.01)
c.emph(45, 48, layout=[("s", 45, 47), ("b", 48, 48)], size=110, y=1270)                      # ALORS JE SUIS / ACTUELLEMENT
c.cam.hide_captions(t(49) - 0.05, f2t(438))
B.lower_third(c, c.cam, t(49) - 0.05, f2t(438), "Chantier de Benjamin", "l'un de nos partenaires", y=1210, sub_t=t(54) - 0.05)

# ───────────── 0:14.6 « Benjamin préfère rester discret et ne souhaite pas forcément apparaître en vidéo »
c.sfx("cutzoom", f2t(438))
c.emph(58, 62, layout=[("s", 58, 59), ("b", 60, 62)], size=108, y=1265)                      # ALORS BENJAMIN / PRÉFÈRE RESTER DISCRET
B.anon_card(c, c.cam, t(59) - 0.05, t(62), f2t(537), cy=985)
c.emph(63, 70, layout=[("s", 63, 67), ("b", 68, 70)], size=108, y=1265)                      # ET NE SOUHAITE PAS FORCÉMENT / APPARAÎTRE EN VIDÉO
c.punch(t(68), 1.05)

# ───────────── 0:17.9 « mais du coup il m'a invité à venir voir un des chantiers qu'il réalise… sur la Côte d'Azur »
c.sfx("cutzoom", f2t(537))
c.emph(71, 78, layout=[("s", 71, 75), ("b", 76, 78)], size=112, y=1265)                      # MAIS DU COUP IL M'A / INVITÉ À VENIR
B.invitation(c, c.cam, t(76) - 0.1, t(78), t(86) - 0.05, cy=1000)
c.sfx("cutzoom", f2t(587))
c.emph(79, 89, layout=[("s", 79, 82), ("s", 83, 85), ("b", 86, 89)], size=104, small=42, y=1275)   # VOIR UN DES CHANTIERS / QU'IL RÉALISE ACTUELLEMENT / SUR LA CÔTE D'AZUR
B.chips(c, c.cam, [(t(88) - 0.1, "pin", "Côte d'Azur")], f2t(675), y=1010)

# ───────────── 0:22.5 « ce type de chantier peut représenter plus de 100 000 euros… » — plan d'ensemble puis carte
c.flash(f2t(675), 0.3, 0.2); c.sfx("whoosh", f2t(675), -3)
c.emph(90, 96, layout=[("s", 90, 94), ("b", 95, 96)], size=112, y=1300)                      # ALORS CE TYPE DE CHANTIER / PEUT REPRÉSENTER
with c.card(729, 840) as k:
    k.norm(97, 98, y=390, size=54, text="PLUS DE")
    B.big_counter(c, k, t(99) - 0.05, 0.7, 100000, y=620, size=190, prefix="", suffix=" €", sub="de chiffre d'affaires", sub_t=t(101) - 0.05)
    B.money_rain(c, k, t(99) + 0.1, k.t1, n=12, seed=53)
    B.icon_row(c, k, "house", 3, 1060, 130, t(104) - 0.05, 0.2, k.t1, gap=40)
    B.chips(c, k, [(t(111) - 0.05, "calendar", "Plusieurs par mois")], k.t1, y=1260)
c.sfx("riser_short", f2t(729) - 0.02); c.sfx("whoosh", f2t(729)); c.sfx("shutter", f2t(729) + 0.01); c.sfx("bass", f2t(729), -4)
c.sfx("impact", t(99) + 0.6, -4); c.sfx("money", t(100), -2); B.shake(c, t(99) + 0.6, 10)
c.sfx("whoosh", f2t(840), -2)

# ───────────── 0:28 « je vais pas dévoiler ici du coup tous les détails de notre système… » — le dossier confidentiel
c.emph(113, 123, layout=[("s", 113, 117), ("s", 118, 121), ("b", 122, 123)], size=112, small=42, y=1280)   # ALORS JE VAIS PAS DÉVOILER / ICI DU COUP TOUS / LES DÉTAILS
B.redacted_doc(c, c.cam, t(117) - 0.05, f2t(981), cy=960, w=270)
c.sfx("cutzoom", f2t(898))
c.emph(124, 136, layout=[("s", 124, 125), ("b", 126, 126), ("s", 127, 132), ("s", 133, 136)], size=112, small=40, y=1290)
#                                                               DE NOTRE / SYSTÈME / QUI PERMET DE GÉNÉRER DU COUP / CE GENRE DE CHANTIER
c.punch(t(126), 1.05, sfx=False)

# ───────────── 0:32.7 « son premier rendez-vous… nous a coûté seulement 32 euros en publicité » (temps fort de la musique)
c.sfx("cutzoom", f2t(981))
c.emph(137, 144, layout=[("s", 137, 140), ("b", 141, 144)], size=100, y=1265)                # MAIS TOUT CE QUE / JE PEUX VOUS DIRE
c.sfx("cutzoom", f2t(1014))
c.emph(145, 154, layout=[("s", 145, 147), ("b", 148, 149), ("s", 150, 154)], size=112, small=42, y=1270)   # C'EST QUE SON / PREMIER RENDEZ-VOUS / SUR CE TYPE DE CHANTIER
B.icon(c, c.cam, "calendar", 540, 1000, 124, t(148) - 0.05, f2t(1092), draw=True, sfx=("write", -2), sw=2.0)
c.sfx("cutzoom", f2t(1092))
c.emph(155, 162, layout=[("s", 155, 158), ("b", 159, 160), ("s", 161, 162)], size=132, small=44, underline=True, y=1290,
       until=f2t(1153), count={159: (0, 32, 0.4)})            # NOUS A COÛTÉ SEULEMENT / 32 EUROS / EN PUBLICITÉ
B.price_tag(c, c.cam, t(158) - 0.1, 0.4, f2t(1153), 32, sub="1er rendez-vous", cy=930)
c.sfx("riser", t(159) - 0.9, -2); c.sfx("impact", t(159), -3); c.sfx("money", t(160)); c.sfx("money", t(160) + 0.35, -4)
c.punch(t(159), 1.08, sfx=False); B.shake(c, t(159), 12); c.flash(t(159), 0.28, 0.2)

# ───────────── 0:38.4 « Et le plus intéressant… en moins d'une semaine, … sa première visite sur le terrain » — la chronologie
c.sfx("cutzoom", f2t(1153))
c.emph(163, 170, layout=[("s", 163, 164), ("b", 165, 166), ("s", 167, 170)], size=116, y=1265)   # ET LE / PLUS INTÉRESSANT / DE TOUT ÇA, C'EST
B.icon(c, c.cam, "clock", 540, 1000, 120, t(165) - 0.05, f2t(1201), draw=True, sfx=("write", -3), sw=2.0)
with c.card(1201, 1404) as k:
    k.emph(171, 179, layout=[("s", 171, 174), ("s", 175, 177), ("b", 178, 179)], size=100, small=44, y=360)   # QU'EN SEULEMENT QUELQUES JOURS / APRÈS LE LANCEMENT / DES CAMPAGNES
    k.emph(180, 184, layout=[("s", 180, 181), ("b", 182, 184)], size=110, small=44, y=360)                     # DONC EN / MOINS D'UNE SEMAINE
    k.emph(185, 195, layout=[("s", 185, 189), ("b", 190, 192), ("s", 193, 195)], size=104, small=42, y=360, until=f2t(1404))   # BENJAMIN, ON LUI AVAIT DÉCROCHÉ / SA PREMIÈRE VISITE / SUR LE TERRAIN
    B.day_timeline(c, k, k.t0 + 0.05, t(177) - 0.1, t(191) - 0.1, k.t1, days=7, y=1000, w=860, end_label="1re visite")
c.sfx("riser_short", f2t(1201) - 0.02); c.sfx("whoosh", f2t(1201)); c.sfx("shutter", f2t(1201) + 0.01); c.sfx("bass", f2t(1201), -4)
c.sfx("whoosh", f2t(1404), -2)

# ───────────── 0:46.8 « Donc imaginez… quand ce type d'opportunité se répète plusieurs fois par mois »
c.emph(196, 202, layout=[("s", 196, 196), ("b", 197, 197), ("s", 198, 202)], size=124, small=44, y=1265)   # DONC / IMAGINEZ / CE QUE ÇA PEUT REPRÉSENTER
c.punch(t(197), 1.05)
c.sfx("cutzoom", f2t(1458))
c.emph(203, 212, layout=[("s", 203, 206), ("b", 207, 208), ("s", 209, 212)], size=118, small=42, y=1275)   # QUAND CE TYPE D'OPPORTUNITÉ / SE RÉPÈTE / PLUSIEURS FOIS PAR MOIS
B.multiplier(c, c.cam, t(205) - 0.05, 0.22, f2t(1552), n=4, cy=930, size=140)   # pas de « ×4 » : Rayan dit « plusieurs fois »

# ───────────── 0:51.7 « Donc si vous voulez découvrir exactement quel système… » — le dossier s'ouvre
c.sfx("cutzoom", f2t(1552))
with c.card(1569, 1673) as k:
    k.emph(213, 220, layout=[("s", 213, 218), ("b", 219, 220)], size=110, small=42, y=380)    # DONC SI VOUS VOULEZ DÉCOUVRIR EXACTEMENT / QUEL SYSTÈME
    k.emph(221, 230, layout=[("s", 221, 225), ("b", 226, 227), ("s", 228, 230)], size=110, small=42, y=380, until=f2t(1673))   # ON A MIS EN PLACE / CHEZ BENJAMIN / POUR LUI PERMETTRE
    B.redacted_doc(c, k, k.t0 + 0.05, k.t1, cy=1000, w=360, reveal=t(220) - 0.05)
c.sfx("riser_short", f2t(1569) - 0.02); c.sfx("whoosh", f2t(1569)); c.sfx("shutter", f2t(1569) + 0.01); c.sfx("bass", f2t(1569), -4)
c.sfx("whoosh", f2t(1673), -2)
c.emph(231, 234, layout=[("s", 231, 232), ("b", 233, 234)], size=112, y=1265)                # D'AVOIR DES / PROSPECTS QUALIFIÉS
B.icon_row(c, c.cam, "lead", 3, 1000, 120, t(233) - 0.1, 0.12, f2t(1741), gap=36)
c.flash(f2t(1741), 0.3, 0.2); c.sfx("whoosh", f2t(1741), -3)
c.emph(235, 241, layout=[("s", 235, 238), ("b", 239, 241)], size=112, y=1340)                # ET DE DÉCROCHER DES / PROJETS COMME CELUI-CI
TIP, LAB = (115, 900), (600, 360)                             # l'étai de gauche, l'étiquette au-dessus de la tête (réglés sur l'image à 58,5 s)
B.pointer_label(c, c.cam, t(239) - 0.05, f2t(1789), TIP, LAB, "Comme celui-ci", icon_name="house")

# ───────────── 0:59.6 APPEL À L'ACTION — le formulaire (Rayan face caméra, sous-titres en haut)
c.sfx("cutzoom", f2t(1789))
c.emph(242, 245, layout=[("s", 242, 243), ("b", 244, 245)], size=96, small=44, y=330)        # REMPLISSEZ LE / FORMULAIRE CI-DESSOUS
B.lead_form(c, t(242) - 0.05, t(244), t(249), c.dur, y=1040, w=600)
c.sfx("cutzoom", f2t(1838))
c.emph(246, 252, layout=[("s", 246, 249), ("b", 250, 252)], size=96, small=44, y=330, until=c.dur)   # ET ON VOUS EXPLIQUE / COMMENT ÇA FONCTIONNE

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(97))
for i in (7, 14, 38, 41, 48, 60, 68, 76, 86, 95, 122, 126, 141, 148, 165, 178, 182, 190, 197, 207, 219, 226, 233, 239, 244, 250):
    c.sfx("swoosh", t(i) + 0.03, -3)                          # chaque gros mot
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 32 euros »)
c.cam_moves(intro=1.12, moves={k: (1.0, 1.0) for k in (1, 2, 3, 4)})   # selfie continu : pas de travelling qui repart à chaque plan
DROP = t(159)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(252) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
