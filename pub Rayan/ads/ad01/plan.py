#!/usr/bin/env python3
"""Pub 01 — « Vous construisez des maisons neuves… » (rush 0082, chantier de Roquefort-les-Pins).
   v2 : chaque phrase illustrée (photo, icônes, téléphone, compteur, tampon…), punch zooms, vrais bruitages, 3 musiques.
   Les numéros sont les index des mots de words.json ; t(i) = début du mot i (secondes), f2t(n) = image n."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B
import sfxlib   # pub 01 validée avec le « ka-ching » Epidemic sur les 400 € : on le fige ici (les autres pubs utilisent les pièces Mixkit)
sfxlib.ROLES["money"] = (["kaching", "coins_drop"], "peak", -23, 1.6)

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
for f in ("tt-construction.png", "tt-construction-t.png", "site-house.jpg", "infiniment-bleu.png"):
    if os.path.exists(f"{ROOT}/kit/img/{f}"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")
HAS_IB_LOGO = os.path.exists(f"{AD}/assets/infiniment-bleu.png")

# ───────────── 0:00 ACCROCHE
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 5, big=3, y=1240)                                   # SI VOUS CONSTRUISEZ / DES MAISONS NEUVES
c.sfx("swoosh", t(3) + 0.05)
B.photo_card(c, c.cam, "assets/site-house.jpg", t(3) - 0.04, t(9) + 0.12, 540, 930, 600, 306, rot=-3)
c.sfx("cutzoom", f2t(41))
c.emph(6, 11, big=10, y=1240)                                 # ET QUE VOTRE CARNET / DE COMMANDES
B.icon(c, c.cam, "clipboard", 540, 960, 150, t(9) + 0.14, t(12), draw=True, sw=1.6, sfx=("pop", -1))
c.emph(12, 17, big=14, y=1240)                                # DÉPEND ENCORE / DU BOUCHE À OREILLE
B.word_of_mouth(c, c.cam, t(14) - 0.02, f2t(116), y=985)
c.sfx("swoosh", t(14) + 0.05, -2)
c.punch(t(15), 1.08)

# ───────────── 0:03.9 LE SYSTÈME
c.sfx("cutzoom", f2t(116))
c.emph(18, 23, layout=[("s", 18, 19), ("b", 20, 20), ("s", 21, 23)], size=104, underline=True, y=1195)
c.punch(t(20), 1.10, sfx=False); c.sfx("bass", t(20)); c.sfx("swoosh", t(20) + 0.02, -2); B.shake(c, t(20), 9)
c.norm(24, 26)                                                # DANS VOTRE ENTREPRISE

# ───────────── 0:06.6 CARTE 1 — le téléphone reçoit les demandes de devis
with c.card(199, 345) as k:
    k.emph(27, 32, big=31, y=330)                             # ET QUI VOUS PERMETTRAIT / DE RECEVOIR
    k.emph(33, 38, big=35, y=330)                             # CHAQUE SEMAINE / DES DEMANDES DE DEVIS
    k.emph(39, 45, big=43, y=330)                             # POUR DE LA CONSTRUCTION / DE MAISONS NEUVES
    B.phone_notifs(c, k, k.t0 + 0.12, [
        (t(36) - 0.05, "Nouvelle demande de devis", "Construction maison neuve"),
        (t(38) + 0.05, "Nouvelle demande de devis", "Construction maison neuve"),
        (t(42) - 0.05, "Nouvelle demande de devis", "Construction maison neuve")], top=540, h=980)
c.sfx("whoosh", f2t(199)); c.sfx("shutter", f2t(199) + 0.01)
c.sfx("whoosh", f2t(345))

# ───────────── 0:11.5 LA PREUVE — « regardez où on est »
c.norm(46, 49)                                                # ET PUIS PAS BESOIN
c.norm(50, 54)                                                # DE NOUS CROIRE SUR PAROLE
c.punch(t(52), 1.07)
c.sfx("whoosh", f2t(399), -3)
c.norm(55, 59)                                                # IL SUFFIT JUSTE DE REGARDER
c.emph(60, 64, big=64, size=72)                               # OÙ EST-CE QU'ON EST / ACTUELLEMENT
B.location_pin(c, c.cam, t(59) + 0.05, f2t(458), 540, 470, "Roquefort-les-Pins", "Côte d'Azur")
c.sfx("swoosh", t(64) + 0.05, -2)

# ───────────── 0:15.3 T&T CONSTRUCTION
c.sfx("cutzoom", f2t(458))
c.norm(65, 66)                                                # PAR EXEMPLE
c.cam.hide_captions(t(67), f2t(505))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(67) + 0.02, f2t(505), y=1150, width=250, ratio=1.182, hard_out=True)
c.punch(t(67), 1.06, sfx=False)
with c.card(505, 704) as k:                                   # liste des résultats
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=335, width=190, ratio=1.182, hard_out=True, sfx=None)
    B.bullet_list(c, k, header=(70, 72, 560),
                  items=[(73, 79, 720, [76]),                 # 5 DEMANDES DE CONSTRUCTION / DE MAISONS NEUVES
                         (80, 84, 905, [83]),                 # 8 DEMANDES DE RÉNOVATION / COMPLÈTE
                         (88, 93, 1090, [91])])               # EN MOINS D'UN MOIS / DE CAMPAGNE
c.sfx("whoosh", f2t(505)); c.sfx("shutter", f2t(505) + 0.01)
c.sfx("notif", t(73), -3); c.sfx("notif", t(80), -3)

# ───────────── 0:23.5 LES 400 € — riser, drop de la musique, compteur, pluie de billets
c.sfx("whoosh", f2t(704), -2)
c.sfx("riser", t(96)); c.sfx("impact", t(96)); c.sfx("hit", t(96), -4); c.sfx("money", t(97)); c.sfx("money", t(97) + 0.35, -4)
c.emph(94, 101, layout=[("s", 94, 95), ("b", 96, 97), ("s", 98, 101)], size=118, small=44, underline=True, y=1265,
       until=f2t(791), count={96: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.punch(t(96), 1.11, sfx=False); B.shake(c, t(96), 18)
c.flash(t(96), 0.35, 0.25)
B.money_rain(c, c.cam, t(96) + 0.05, f2t(791), n=14)

# ───────────── 0:26.4 INFINIMENT BLEU
c.sfx("cutzoom", f2t(791))
c.norm(102, 105, text="AH OUI, ET AUSSI")
if HAS_IB_LOGO:
    c.cam.hide_captions(t(106), f2t(842))
    B.logo_pop(c, c.cam, "assets/infiniment-bleu.png", t(106), f2t(842), y=1150, width=420, ratio=0.5, hard_out=True)
else:
    c.emph(106, 107, big=106, size=78)                        # INFINIMENT BLEU (+ pictogramme piscine)
    B.icon(c, c.cam, "wave", 540, 1040, 120, t(106), f2t(842), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
c.sfx("cutzoom", f2t(842))
c.emph(108, 114, big=111, lines=[(111, 112), (113, 114)], y=1225, size=86, count={111: (0, 30, 0.4)})   # QUI A REÇU / 30 DEMANDES / DE DEVIS
B.icon_row(c, c.cam, "doc", 3, 1010, 104, t(110), 0.12, t(115), gap=36)
c.sfx("notif", t(111)); c.sfx("notif", t(111) + 0.14, -3); c.sfx("notif", t(111) + 0.28, -5)
c.punch(t(111), 1.08, sfx=False)
c.norm(115, 120)                                              # EN SEULEMENT UN MOIS DE CAMPAGNE

# ───────────── 0:31 plan de coupe chantier : tampon « CHANTIER SIGNÉ »
c.flash(f2t(931), 0.6, 0.3); c.sfx("whoosh", f2t(931)); c.sfx("shutter", f2t(931) + 0.01)
c.norm(121, 123)                                              # ET A SIGNÉ
B.stamp(c, c.cam, t(123) + 0.04, f2t(1003), "Chantier signé", cy=700)
c.norm(124, 126)                                              # SON PREMIER CHANTIER
c.emph(127, 131, big=130, size=84)                            # EN MOINS DE / DEUX SEMAINES
c.sfx("swoosh", t(130))

# ───────────── 0:33.4 « PAS DE LA CHANCE » barré en rouge → carte 3 « MÉTHODE »
c.sfx("cutzoom", f2t(1003))
c.emph(132, 137, big=137, size=104, strike={137: t(137) + 0.05})  # ET C'EST PAS DE LA / CHANCE (barré)
c.sfx("slash", t(137) + 0.09); c.punch(t(137), 1.07, sfx=False)
with c.card(1040, 1141) as k:
    k.emph(138, 144, layout=[("s", 138, 139), ("b", 140, 140), ("s", 141, 144)], size=130, underline=True, y=620)
    #                                                           C'EST UNE / MÉTHODE / QU'ON APPLIQUE À CHAQUE
    k.emph(145, 149, layout=[("b", 145, 145), ("b", 146, 147), ("s", 148, 149)], size=92, small=52, y=620)
    #                                                           CONSTRUCTEUR / DE MAISON / QU'ON ACCOMPAGNE
    B.house_row(c, k, 5, 1080, t(144), 0.1, t(149) + 0.05)
c.sfx("whoosh", f2t(1040)); c.sfx("shutter", f2t(1040) + 0.01); c.sfx("bass", t(140)); B.shake(c, t(140), 10)
c.sfx("whoosh", f2t(1141))

# ───────────── 0:38 APPEL À L'ACTION
c.cam.hide_captions(f2t(1141), t(157))
B.cta_button(c, t(150), t(155) + 0.1, t(157))
c.sfx("cutzoom", f2t(1190))
c.norm(157, 160)                                              # ET ON REGARDE ENSEMBLE
c.norm(161, 162)                                              # QUEL CHANTIER
c.emph(163, 166, big=165, size=84, until=c.dur)               # ON POURRAIT / VOUS APPORTER
c.punch(t(165), 1.06)

# ───────────── couche de bruitages supplémentaires (v3)
for i in (24, 46, 50, 55, 65, 102, 115, 121, 124, 157, 161):          # chaque sous-titre « normal » : petit pop
    c.sfx("textpop", t(i))
for i in (10, 31, 35, 43, 145, 165):                                   # chaque gros mot en italique : swoosh
    c.sfx("swoosh", t(i) + 0.03, -3)
for t0, n, d in ((t(96), 8, 0.45), (t(111), 6, 0.40)):                 # compteurs 0→400 et 0→30 : tic-tic
    for k in range(n): c.sfx("tick", t0 + d * (k / n) ** 1.6, -k * 0.6)
for f in (199, 505, 1040): c.sfx("bass", f2t(f), -4)                   # coup grave à l'entrée de chaque carte
c.sfx("swoosh", t(70), -4)                                             # « ON A APPORTÉ »
for f in (199, 505, 931, 1040): c.sfx("riser_short", f2t(f) - 0.02)    # petite montée qui culmine sur chaque entrée de carte / plan de coupe
c.sfx("pop", t(150) - 0.05, -2); c.sfx("bass", c.dur - 0.45, -3); c.sfx("whoosh", c.dur - 0.2, -6)   # fin

# ───────────── caméra + musique (3 versions au choix)
c.cam_moves(intro=1.2)
DROP = t(96); BRK = [(DROP - 1.15, DROP)]
VERSIONS = {
    "A_hiphop":  dict(track=768, start=18.12 - t(20), under_voice_db=8, breaks=BRK, boost=[(42.36, c.dur, 4)]),
    "B_trap":    dict(track=301, start=89.82 - DROP, under_voice_db=10, breaks=BRK, boost=[(42.36, c.dur, 4)]),
    "C_upbeat":  dict(track=973, start=43.67 - DROP, under_voice_db=10, breaks=BRK, boost=[(42.36, c.dur, 4)]),
    # musique choisie par l'utilisateur (Epidemic Sound) : sa coupure naturelle tombe juste avant « 400 », le drop pile dessus
    "D_sportsrocker": dict(track=f"{ROOT}/pub Rayan/musique/ES_Sports Rocker - Taelimb.wav", start=43.04 - DROP, under_voice_db=10,
                           breaks=[], boost=[(42.36, c.dur, 4)]),
}
# 3 musiques Epidemic Sound (demandées le 2026-10-13), drop calé sur « 400 euros »
EPI = {
    "E1_stuckinmyhead": dict(track=f"{ROOT}/pub Rayan/musique/ES_Stuck in My Head (Instrumental) - Bankston.mp3", start=60.15 - DROP, under_voice_db=10,
                             breaks=[], boost=[(42.36, c.dur, 4)]),
    "E2_allonthefloor": dict(track=f"{ROOT}/pub Rayan/musique/ES_All on the Floor (Instrumental) - Nyck Caution.mp3", start=67.37 - DROP, under_voice_db=8,
                             breaks=[], boost=[(42.36, c.dur, 4)]),
    "E3_awkwardsilence": dict(track=f"{ROOT}/pub Rayan/musique/ES_Awkward Silence - TAGE.mp3", start=104.02 - DROP, under_voice_db=11,
                              breaks=BRK, boost=[(42.36, c.dur, 4)]),
}
VERSIONS.update(EPI)
# 3 autres musiques Epidemic Sound (demandées le 2026-10-13) : chacune a une coupure naturelle juste avant « 400 », le drop pile dessus
EPI2 = {
    "F1_invictus": dict(track=f"{ROOT}/pub Rayan/musique/ES_Invictus - Lennon Hutton.mp3", start=48.12 - DROP, under_voice_db=8.5,
                        breaks=[], boost=[(42.36, c.dur, 4)]),
    "F2_siberiantiger": dict(track=f"{ROOT}/pub Rayan/musique/ES_Siberian Tiger - Pure Indigo.mp3", start=109.86 - DROP, under_voice_db=9.5,
                             breaks=[(DROP - 0.7, DROP)], boost=[(42.36, c.dur, 4)]),
    "F3_ballbreaker": dict(track=f"{ROOT}/pub Rayan/musique/ES_Ballbreaker - Rymdklang Soundtracks.mp3", start=130.69 - DROP, under_voice_db=10.5,
                           breaks=[], boost=[(42.36, c.dur, 4)]),
}
VERSIONS.update(EPI2)
c.music = VERSIONS["D_sportsrocker"]
c.build()
c.mix_versions(EPI2 if "--epidemic2" in sys.argv else EPI if "--epidemic" in sys.argv else VERSIONS)
