#!/usr/bin/env python3
"""Pub 08 — « C'est quand même fou que certaines personnes me disent que Meta Ads, ça ne fonctionne pas… » (aux sceptiques).
   Tournée au porche (rush 0082). Suite : « pas besoin de nous croire sur parole », T&T, Infiniment Bleu, la méthode, le bouton.
   Fil rouge visuel : le commentaire sceptique (bulle + pouce rouge), puis les résultats présentés comme un tableau de bord de campagne.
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
for f in ("tt-construction.png", "tt-construction-t.png", "chantier-interieur.jpg"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — ce que disent les sceptiques
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 9, layout=[("s", 0, 2), ("b", 3, 3), ("s", 4, 9)], size=130, small=44, y=1250)   # C'EST QUAND MÊME / FOU / QUE CERTAINES PERSONNES ME DISENT QUE
c.punch(t(3), 1.08)
c.sfx("cutzoom", f2t(25))
c.cam.hide_captions(t(10), t(16))
B.comment_bubble(c, c.cam, t(10) - 0.06, f2t(94) + 0.3, "Meta Ads, ça ne fonctionne pas", y=1190, t_down=t(13) - 0.04)   # la bulle tient lieu de sous-titre
B.shake(c, t(14) + 0.05, 8)
# plan large : le chantier, photo à l'appui
c.flash(f2t(94), 0.45, 0.26); c.sfx("whoosh", f2t(94), -2); c.sfx("shutter", f2t(94) + 0.01)
c.emph(16, 27, layout=[("s", 16, 19), ("b", 20, 20), ("s", 21, 23), ("b", 24, 27)], size=104, y=1400)
#                                                               ALORS QUE ÇA A / LITTÉRALEMENT / PERMIS DE GÉNÉRER / CE GENRE DE CHANTIER
B.photo_card(c, c.cam, "assets/chantier-interieur.jpg", t(23), f2t(175), 540, 470, 600, 345, rot=-3)
c.punch(t(20), 1.06)

# ───────────── 0:05.8 « Pas besoin de nous croire sur parole, il suffit de regarder où on est »
c.sfx("cutzoom", f2t(175))
c.emph(28, 36, layout=[("s", 28, 33), ("b", 34, 36)], size=96, y=1245)                # ET PUIS PAS BESOIN DE NOUS / CROIRE SUR PAROLE
c.punch(t(34), 1.07)
c.flash(f2t(231), 0.35, 0.22); c.sfx("whoosh", f2t(231), -3)
c.emph(37, 46, layout=[("s", 37, 40), ("b", 41, 41), ("s", 42, 46)], size=124, small=44, y=1390)   # IL SUFFIT JUSTE DE / REGARDER / OÙ EST-CE QU'ON EST ACTUELLEMENT
B.location_pin(c, c.cam, t(41), f2t(290), 540, 440, "Roquefort-les-Pins", "chantier en cours")

# ───────────── 0:09.7 T&T CONSTRUCTION — logo, tableau de bord de la campagne, puis les 400 €
c.sfx("cutzoom", f2t(290))
c.norm(47, 48)                                                # PAR EXEMPLE
c.cam.hide_captions(t(49), f2t(341))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(49) + 0.03, f2t(341), y=1150, width=250, ratio=1.182, hard_out=True)
c.sfx("cutzoom", f2t(311)); c.punch(t(50), 1.06, sfx=False)
with c.card(341, 552) as k:                                   # la carte reste jusqu'à juste avant « 400 »
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=345, width=160, ratio=1.182, hard_out=True, sfx=None)
    B.stat_tiles(c, k, title=("Campagne Meta Ads", 500, "megaphone"), header=(52, 54, 590), size=450,  # ON A APPORTÉ
                 tiles=[(55, 56, 61, [57, 59], "house"),                             # 5 | DEMANDES DE / CONSTRUCTION DE / MAISON NEUVE
                        (62, 63, 66, [64], "wrench")], y=900,                        # 8 | DEMANDES DE / RÉNOVATION COMPLÈTE
                 pre=(67, 69, 1215), footer=(70, 75, 1305, "calendar"))               # ET TOUT ÇA … EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(341) - 0.02); c.sfx("whoosh", f2t(341)); c.sfx("shutter", f2t(341) + 0.01); c.sfx("bass", f2t(341), -4)
c.sfx("whoosh", f2t(552), -2)
c.emph(76, 83, layout=[("s", 76, 77), ("b", 78, 79), ("s", 80, 83)], size=118, small=44, underline=True, y=1265,
       until=f2t(622), count={78: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(78)); c.sfx("impact", t(78), -3); c.sfx("money", t(79)); c.sfx("money", t(79) + 0.35, -4)
c.punch(t(78), 1.10, sfx=False); B.shake(c, t(78), 14); c.flash(t(78), 0.3, 0.22)
B.money_rain(c, c.cam, t(78) + 0.05, f2t(622), n=14, seed=17)
for j in range(8): c.sfx("tick", t(78) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:20.7 INFINIMENT BLEU : la pile de devis monte, puis le chantier signé
c.sfx("cutzoom", f2t(622))
c.norm(84, 87, text="AH OUI, ET AUSSI")
c.sfx("cutzoom", f2t(656))
c.emph(88, 92, layout=[("b", 88, 89), ("s", 90, 92)], size=84)                         # INFINIMENT BLEU / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1030, 120, t(88), f2t(688), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(688, 761) as k:
    B.big_counter(c, k, t(93) - 0.02, 0.6, 30, y=500, size=250, prefix="", suffix="", sub="demandes de devis", sub_t=t(94))
    B.doc_stack(c, k, t(93) + 0.02, k.t1, n=7, y=1080)
    k.norm(97, 102, y=1370, size=46, width=820)               # EN SEULEMENT UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(688) - 0.02); c.sfx("whoosh", f2t(688)); c.sfx("shutter", f2t(688) + 0.01); c.sfx("bass", f2t(688), -4)
c.sfx("whoosh", f2t(761))
c.emph(103, 113, layout=[("s", 103, 105), ("b", 106, 108), ("s", 109, 111), ("b", 112, 113)], size=92, y=1275)
#                                                               ET A SIGNÉ / SON PREMIER CHANTIER / EN MOINS DE / DEUX SEMAINES
B.stamp(c, c.cam, t(105) + 0.06, f2t(835), "Chantier signé", cy=318, rot=-5)
B.day_strip(c, c.cam, t(109) - 0.05, t(113) + 0.25, f2t(835), y=1000)

# ───────────── 0:27.8 « PAS DE LA CHANCE » barré → carte « MÉTHODE » : pub → demandes → chantiers
c.sfx("cutzoom", f2t(835))
c.emph(114, 119, big=119, size=104, strike={119: t(119) + 0.12}, until=f2t(875))        # ET C'EST PAS DE LA / CHANCE (barré)
c.sfx("slash", t(119) + 0.16); c.punch(t(119), 1.07, sfx=False)
with c.card(875, 940) as k:
    k.emph(120, 127, layout=[("s", 120, 121), ("b", 122, 122), ("s", 123, 124), ("b", 125, 127)], size=132, small=50, underline=True, y=560)
    #                                                           C'EST UNE / MÉTHODE / QU'ON APPLIQUE / À CHAQUE ENTREPRISE
    B.flow(c, k, t(123), 0.22, k.t1, ["Pub", "Demandes", "Chantiers"], y=1060)
c.sfx("riser_short", f2t(875) - 0.02); c.sfx("whoosh", f2t(875)); c.sfx("shutter", f2t(875) + 0.01); c.sfx("bass", f2t(875), -4)
c.sfx("bass", t(122) + 0.02); B.shake(c, t(122) + 0.02, 10)
c.sfx("whoosh", f2t(940))

# ───────────── 0:31.3 APPEL À L'ACTION
c.cam.hide_captions(f2t(940), t(135))
B.cta_button(c, t(128), t(133) + 0.1, t(135))
c.sfx("cutzoom", f2t(990))
c.emph(135, 144, layout=[("s", 135, 138), ("b", 139, 140), ("s", 141, 144)], size=118, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / QUEL CHANTIER / ON POURRAIT VOUS APPORTER
c.punch(t(139), 1.07)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(47)); c.sfx("textpop", t(84)); c.sfx("textpop", t(97))
for i in (3, 20, 24, 34, 41, 88, 106, 112, 125, 139): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot en italique
c.sfx("pop", t(128) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(78)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(144) + 0.4, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous), piano / beat doux ; la rythmique entre sur « 400 euros »
VERSIONS = {
    "A_champagnetoast": dict(track=M("ES_Champagne Toast (Instrumental Version) - Nbhd Nick.mp3"), start=29.85 - DROP, under_voice_db=14.5, boost=END),
    "B_palette": dict(track=M("ES_Palette - Dusty Decks.mp3"), start=60.70 - DROP, under_voice_db=13.5, boost=END),
    "C_rewardsofrisk": dict(track=M("ES_Rewards of Risk - Experia.mp3"), start=100.65 - DROP, under_voice_db=13.0, boost=END),
}
c.music = VERSIONS["A_champagnetoast"]
c.build()
c.mix_versions(VERSIONS)
