#!/usr/bin/env python3
"""Pub 21 — IMMOBILIER, script 1 « Direct » (rush 0027, bureau de jour, polo blanc, micro à la main). Même écriture que les pubs webinaire
   (FACE / PARTAGÉ / CARTE) ; cadrage serré (visage haut dans l'image) -> pas d'élément au-dessus de la tête : les animations passent par
   l'écran partagé et les cartes, la face cam garde les sous-titres. Fil : appel interdit, « mandats ? », logo Signé + système sur mesure,
   panneau À VENDRE -> publicité vue -> demande de rappel, agenda qui se remplit + projet qualifié, numéros froids / temps perdu barrés,
   mandat signé, contact exclusif, bouton EN SAVOIR PLUS, appel de Rayan."""
import os, sys, shutil, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B
import blocks_webi as WB

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t, te = c.t, c.te
c.sfx_duck_db = 4
os.makedirs(f"{AD}/assets", exist_ok=True)
shutil.copyfile(f"{ROOT}/kit/img/signe-white.png", f"{AD}/assets/signe-white.png")
E = json.load(open(f"{AD}/edl.json"))
BND = [0]
for s in E["segments"]: BND.append(BND[-1] + s["frames"])
def _k(i): f = round(t(i) * 30) + 1; return max(j for j in range(len(BND) - 1) if BND[j] <= f)
deb = lambda i: f2t(BND[_k(i)])
fin = lambda i: f2t(BND[_k(i) + 1])
CAP, SY = 1160, 770
RED, GREEN, BLUE = WB.RED, WB.GREEN, "#0A84FF"
def couleur(layer, i, col): (layer.add if hasattr(layer, "extra_html") else c.add)("", f'tl.set(\'[id$="w{i}"]\',{{color:"{col}"}},0);')

# ════════ 0:00 FACE — « Agent immobilier, comme vous le savez, »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 1, layout=[("b", 0, 1)], size=150, y=CAP)                                              # AGENT IMMOBILIER,
c.punch(t(1), 1.06)
c.emph(2, 5, layout=[("s", 2, 5)], size=80, small=62, y=CAP)                                     # COMME VOUS LE SAVEZ,
# v2 (19/11) : plus d'écran partagé (« le truc noir qui coupe l'image en deux, ça fait bizarre ») -> Rayan en plein écran avec des icônes
# qui se dessinent à côté du visage, et 3 cartes plein écran espacées pour les schémas.
# ════════ FACE — « appeler un propriétaire sans son accord, c'est désormais interdit. »  (téléphone qui se dessine, puis barré)
c.emph(6, 11, layout=[("s", 6, 8), ("b", 9, 11)], size=110, small=50, y=CAP)                    # APPELER UN PROPRIÉTAIRE / SANS SON ACCORD,
c.emph(12, 14, layout=[("s", 12, 13), ("b", 14, 14)], size=130, small=50, y=CAP)                # C'EST DÉSORMAIS / INTERDIT. (rouge)
couleur(c.cam, 14, RED)
B.icon(c, c.cam, "phoneup", 915, 640, 110, t(6) - 0.05, fin(14), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.red_slash(c, c.cam, t(14) - 0.08, fin(14), 915, 640, 180)
c.punch(t(14), 1.06)

# ════════ FACE — « Alors comment continuer à rentrer des mandats ? »
c.sfx("cutzoom", deb(15))
c.emph(15, 21, layout=[("s", 15, 18), ("b", 19, 21)], size=124, small=52, y=CAP, text={21: "MANDATS ?"})   # ALORS COMMENT CONTINUER À / RENTRER DES MANDATS ?
B.icon(c, c.cam, "question", 915, 640, 110, t(16) - 0.05, fin(21), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(20), 1.06)

# ════════ CARTE A — « Chez Signé, c'est exactement ce qu'on fait. On crée pour vous un système d'acquisition sur mesure. »
with c.card(BND[_k(22)], BND[_k(37) + 1]) as k:
    k.emph(22, 23, layout=[("s", 22, 22), ("b", 23, 23)], size=130, small=52, y=1150)          # CHEZ / SIGNÉ,
    k.emph(24, 28, layout=[("b", 24, 28)], size=80, y=1150)                                     # C'EST EXACTEMENT CE QU'ON FAIT.
    k.emph(29, 35, layout=[("s", 29, 33), ("b", 34, 35)], size=96, small=48, y=1150)           # ON CRÉE POUR VOUS UN / SYSTÈME D'ACQUISITION
    k.emph(36, 37, layout=[("b", 36, 37)], size=130, y=1150)                                    # SUR MESURE.
    B.logo_pop(c, k, "assets/signe-white.png", t(23) - 0.08, t(29) - 0.05, y=600, width=400, ratio=0.707, hard_out=True)
    B.gear_install(c, k, t(29), t(35), fin(37), y=620, s=1.0)
c.sfx("riser_short", f2t(BND[_k(22)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(22)])); c.sfx("bass", f2t(BND[_k(22)]), -4)

# ════════ FACE — « Concrètement, on vous amène des propriétaires qui pensent à vendre, qui voient votre agence et qui vous demandent
#          eux-mêmes d'être rappelés. »  (maison -> mégaphone -> téléphone, à côté du visage)
c.sfx("whoosh", deb(38), -2)
c.emph(38, 47, layout=[("s", 38, 42), ("b", 43, 43), ("s", 44, 47)], size=110, small=46, y=CAP) # CONCRÈTEMENT, ON VOUS AMÈNE DES / PROPRIÉTAIRES / QUI PENSENT À VENDRE,
c.emph(48, 51, layout=[("s", 48, 49), ("b", 50, 51)], size=120, small=50, y=CAP)                # QUI VOIENT / VOTRE AGENCE
c.emph(52, 58, layout=[("s", 52, 56), ("b", 57, 58)], size=116, small=46, y=CAP)                # ET QUI VOUS DEMANDENT EUX-MÊMES / D'ÊTRE RAPPELÉS.
B.icon(c, c.cam, "house", 915, 640, 110, t(43) - 0.05, t(48) - 0.08, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "megaphone", 915, 640, 110, t(48) - 0.05, t(52) - 0.08, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "phoneup", 915, 640, 110, t(52) - 0.05, fin(58), draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(57), 1.05)

# ════════ CARTE B — « Le but, c'est que vous recevez des rendez-vous directement dans votre agenda avec des propriétaires dont le projet
#          est déjà qualifié. »
with c.card(BND[_k(59)], BND[_k(79) + 1]) as k:
    k.emph(59, 66, layout=[("s", 59, 63), ("b", 64, 66)], size=96, small=48, y=1150)           # LE BUT, C'EST QUE VOUS / RECEVEZ DES RENDEZ-VOUS
    k.emph(67, 70, layout=[("s", 67, 69), ("b", 70, 70)], size=124, small=50, y=1150)          # DIRECTEMENT DANS VOTRE / AGENDA
    k.emph(71, 79, layout=[("s", 71, 76), ("b", 77, 79)], size=104, small=42, y=1150)          # AVEC DES PROPRIÉTAIRES DONT LE PROJET / EST DÉJÀ QUALIFIÉ.
    B.agenda(c, k, t(64), [(t(66), 1, 0, "RDV"), (t(68), 3, 1, "RDV"), (t(70), 0, 1, "RDV"), (t(73), 4, 0, "RDV")],
             top=430, rows=2, cell_w=168, cell_h=112, gap=10)
    WB.pill(c, k, t(78) - 0.05, fin(79), "Projet qualifié", y=760, color=GREEN, icon_name="check")
c.sfx("riser_short", f2t(BND[_k(59)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(59)])); c.sfx("bass", f2t(BND[_k(59)]), -4)

# ════════ FACE — « En d'autres termes, plus de numéros froids, plus de temps perdu. »
c.sfx("whoosh", deb(80), -2)
c.emph(80, 82, layout=[("s", 80, 82)], size=80, small=60, y=CAP)                                 # EN D'AUTRES TERMES,
c.emph(83, 86, layout=[("s", 83, 84), ("b", 85, 86)], size=124, small=54, y=CAP, strike={85: t(86) + 0.25, 86: t(86) + 0.3})   # PLUS DE / NUMÉROS FROIDS (barrés)
c.emph(87, 90, layout=[("s", 87, 88), ("b", 89, 90)], size=130, small=54, y=CAP, strike={89: te(90) - 0.05, 90: te(90)})       # PLUS DE / TEMPS PERDU (barrés)
B.icon(c, c.cam, "clock", 915, 640, 110, t(87) - 0.05, fin(90), draw=True, color=RED, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(89), 1.05)

# ════════ FACE — « Le but est que vous vous concentrez sur ce que vous faites de mieux, c'est-à-dire convaincre et signer avec le
#          propriétaire. »  (contrat qui se signe, à côté du visage)
c.sfx("cutzoom", deb(91))
c.emph(91, 97, layout=[("s", 91, 96), ("b", 97, 97)], size=120, small=46, y=CAP)                # LE BUT EST QUE VOUS VOUS / CONCENTREZ
c.emph(98, 104, layout=[("s", 98, 102), ("b", 103, 104)], size=120, small=48, y=CAP)            # SUR CE QUE VOUS FAITES / DE MIEUX,
c.emph(105, 111, layout=[("s", 105, 105), ("b", 106, 108), ("s", 109, 111)], size=96, small=46, y=CAP)   # C'EST-À-DIRE / CONVAINCRE ET SIGNER / AVEC LE PROPRIÉTAIRE.
B.icon(c, c.cam, "target", 915, 640, 110, t(97) - 0.05, t(105) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.contract_sign(c, c.cam, t(105) - 0.05, t(108), fin(111), cx=900, cy=700, w=220)
c.punch(t(106), 1.05)

# ════════ CARTE C — « Ah oui, et chaque contact est exclusif, il n'est partagé avec aucun de vos concurrents. »
with c.card(BND[_k(112)], BND[_k(126) + 1]) as k:
    k.emph(112, 118, layout=[("s", 112, 116), ("b", 117, 118)], size=116, small=48, y=1150)    # AH OUI, ET CHAQUE CONTACT / EST EXCLUSIF,
    k.emph(119, 126, layout=[("s", 119, 124), ("b", 125, 126)], size=110, small=44, y=1150, text={120: "N'EST"})   # IL N'EST PARTAGÉ AVEC AUCUN DE / VOS CONCURRENTS.
    WB.exclusive(c, k, t(112), t(118) - 0.05, fin(126), cy=600)
c.sfx("riser_short", f2t(BND[_k(112)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(112)])); c.sfx("bass", f2t(BND[_k(112)]), -4)

# ════════ FACE — « Cliquez sur « En savoir plus » si vous voulez rentrer plus de mandats avec des propriétaires qui vous attendent. »
c.sfx("whoosh", deb(127), -2)
c.cam.hide_captions(deb(127), t(132) - 0.04)
c.emph(127, 128, layout=[("s", 127, 128)], size=80, small=60, y=1040, start=deb(127), until=t(132) - 0.04)   # CLIQUEZ SUR
B.cta_button(c, deb(127) + 0.02, t(130) + 0.1, t(132) - 0.04, y=1160, label="EN SAVOIR PLUS")
c.emph(132, 138, layout=[("s", 132, 135), ("b", 136, 138)], size=120, small=52, y=CAP)          # SI VOUS VOULEZ RENTRER / PLUS DE MANDATS
c.emph(139, 144, layout=[("s", 139, 141), ("b", 142, 144)], size=116, small=52, y=CAP)          # AVEC DES PROPRIÉTAIRES / QUI VOUS ATTENDENT.
c.punch(t(138), 1.05)

# ════════ FACE — FIN : « Je vous appellerai personnellement pour voir comment on peut mettre en place ce système dans votre agence. »
c.sfx("cutzoom", deb(145))
c.emph(145, 148, layout=[("s", 145, 147), ("b", 148, 148)], size=116, small=50, y=CAP)          # JE VOUS APPELLERAI / PERSONNELLEMENT
c.emph(149, 161, layout=[("s", 149, 153), ("s", 154, 158), ("b", 159, 161)], size=104, small=44, y=CAP, until=c.dur)   # … / DANS VOTRE AGENCE.
B.icon(c, c.cam, "phoneup", 915, 640, 110, deb(145) + 0.1, c.dur + 0.5, draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(148), 1.05)

# ════════ couche de bruitages discrets
for i in (1, 11, 14, 21, 23, 35, 37, 43, 51, 58, 66, 70, 79, 86, 90, 97, 104, 108, 118, 126, 138, 144, 148, 161):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Chez Signé »)
c.voiles_auto(logo_fin="assets/signe-white.png")                 # v3 (19/11) : flou foncé sur chaque regard hors caméra (plus d'image figée)
c.snap_cuts()                                                     # v2 : snap zoom sur chaque coupe visible
c.cam_moves(intro=1.18)
DROP = t(22)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
