#!/usr/bin/env python3
"""Pub 23 — IMMOBILIER, script 3 « Agressif » (rush 0029, bureau de jour). FACE / PARTAGÉ / CARTE. Fil : le même contact payé par
   vous et 4 concurrents, tout le monde court après le même propriétaire, STOP, Signé + interrupteur « tout change », les trois
   garanties (rappel demandé, exclusif, rendez-vous dans l'agenda), « plus rien à partager », source de mandats qui arrive chaque mois,
   bouton EN SAVOIR PLUS, appel de Rayan."""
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

# ════════ 0:00 FACE — « Agent immobilier, »  puis FACE — « vous payez des contacts que vos concurrents reçoivent aussi. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 1, layout=[("b", 0, 1)], size=150, y=CAP)                                              # AGENT IMMOBILIER,
c.punch(t(1), 1.06)
# v2 (19/11) : plus d'écran partagé -> face + icônes à côté du visage ; cartes plein écran espacées pour les schémas.
c.emph(2, 5, layout=[("s", 2, 3), ("b", 4, 5)], size=124, small=52, y=CAP)                     # VOUS PAYEZ / DES CONTACTS
c.emph(6, 10, layout=[("s", 6, 8), ("b", 9, 10)], size=116, small=50, y=CAP)                   # QUE VOS CONCURRENTS / REÇOIVENT AUSSI.
B.icon(c, c.cam, "euro", 915, 640, 110, t(2), t(6) - 0.06, draw=True, color=RED, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "users", 915, 640, 110, t(6) - 0.04, fin(10), draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(9), 1.06)

# ════════ CARTE — « Vous courez après le même propriétaire que 4 autres agences, et vous vous demandez pourquoi vous ne faites pas
#          rentrer de mandat. »
with c.card(BND[_k(11)], BND[_k(32) + 1]) as k:
    k.emph(11, 16, layout=[("s", 11, 13), ("b", 14, 16)], size=104, small=50, y=1150)         # VOUS COUREZ APRÈS / LE MÊME PROPRIÉTAIRE
    k.emph(17, 20, layout=[("s", 17, 17), ("b", 18, 20)], size=130, small=50, y=1150)         # QUE / 4 AUTRES AGENCES
    k.emph(21, 25, layout=[("s", 21, 24), ("b", 25, 25)], size=124, small=50, y=1150)         # ET VOUS VOUS DEMANDEZ / POURQUOI
    k.emph(26, 32, layout=[("s", 26, 30), ("b", 31, 32)], size=124, small=48, y=1150)         # VOUS NE FAITES PAS RENTRER / DE MANDAT.
    WB.chase(c, k, k.t0 + 0.1, k.t1, n=4, cy=640, r=230, center="1 PROPRIÉTAIRE")
c.sfx("riser_short", f2t(BND[_k(11)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(11)])); c.sfx("bass", f2t(BND[_k(11)]), -4)

# ════════ FACE — « Il faut arrêter ça. Chez Signé, avec notre système, tout change. »
c.sfx("whoosh", deb(33), -2)
c.emph(33, 36, layout=[("b", 33, 36)], size=124, y=CAP)                                        # IL FAUT ARRÊTER ÇA.
B.icon(c, c.cam, "ban", 915, 640, 110, t(33), t(37) - 0.08, draw=True, color=RED, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.emph(37, 41, layout=[("s", 37, 38), ("b", 39, 41)], size=110, small=54, y=CAP, text={37: "CHEZ", 38: "SIGNÉ,"})   # CHEZ SIGNÉ, / AVEC NOTRE SYSTÈME,
c.emph(42, 43, layout=[("b", 42, 43)], size=140, y=CAP)                                        # TOUT CHANGE.
B.icon(c, c.cam, "refresh", 915, 640, 110, t(37) - 0.04, fin(43), draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(42), 1.06)

# ════════ CARTE — « C'est le propriétaire qui vous demande à être rappelé, le contact est exclusif et le rendez-vous est posé directement
#          dans votre agenda. »
with c.card(BND[_k(44)], BND[_k(65) + 1]) as k:
    k.emph(44, 52, layout=[("s", 44, 49), ("b", 50, 52)], size=116, small=44, y=1150)         # C'EST LE PROPRIÉTAIRE QUI VOUS DEMANDE / À ÊTRE RAPPELÉ,
    k.emph(53, 56, layout=[("s", 53, 55), ("b", 56, 56)], size=130, small=50, y=1150)         # LE CONTACT EST / EXCLUSIF
    k.emph(57, 65, layout=[("s", 57, 62), ("b", 63, 65)], size=110, small=42, y=1150)         # ET LE RENDEZ-VOUS EST POSÉ DIRECTEMENT / DANS VOTRE AGENDA.
    B.criteria(c, k, [(t(47), t(52), "Il demande à être rappelé", "phoneup"), (t(54), t(56) + 0.05, "Contact exclusif", "lock"),
                      (t(59), t(65), "RDV dans votre agenda", "calendar")], k.t1, title="AVEC SIGNÉ", t_title=k.t0 + 0.15, y=430, row_h=150)
c.sfx("riser_short", f2t(BND[_k(44)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(44)])); c.sfx("bass", f2t(BND[_k(44)]), -4)

# ════════ FACE — « Vous ne partagez plus rien avec personne. »
c.sfx("whoosh", deb(66), -2)
c.emph(66, 72, layout=[("s", 66, 68), ("b", 69, 72)], size=120, small=54, y=CAP)                # VOUS NE PARTAGEZ / PLUS RIEN AVEC PERSONNE.
c.punch(t(69), 1.06)
# ════════ FACE — « Vous construisez votre propre source de mandat qui vous appartient et qui travaille pour votre agence tous les mois. »
c.emph(73, 79, layout=[("s", 73, 75), ("b", 76, 79)], size=110, small=50, y=CAP)              # VOUS CONSTRUISEZ VOTRE / PROPRE SOURCE DE MANDAT
c.emph(80, 82, layout=[("s", 80, 81), ("b", 82, 82)], size=124, small=50, y=CAP)              # QUI VOUS / APPARTIENT
c.emph(83, 91, layout=[("s", 83, 88), ("b", 89, 91)], size=120, small=44, y=CAP)              # ET QUI TRAVAILLE POUR VOTRE AGENCE / TOUS LES MOIS.
B.icon(c, c.cam, "key", 915, 640, 110, t(73) - 0.04, t(83) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
B.icon(c, c.cam, "trend", 915, 640, 110, t(83) - 0.04, fin(91), draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(82), 1.05)

# ════════ FACE — « Cliquez sur « En savoir plus » si vous voulez rentrer des mandats sans courir après les mêmes contacts que tout le monde. »
c.sfx("cutzoom", deb(92))
c.cam.hide_captions(deb(92), t(97) - 0.04)
c.emph(92, 93, layout=[("s", 92, 93)], size=80, small=60, y=1040, start=deb(92), until=t(97) - 0.04)   # CLIQUEZ SUR
B.cta_button(c, deb(92) + 0.02, t(95) + 0.1, t(97) - 0.04, y=1160, label="EN SAVOIR PLUS")
c.emph(97, 102, layout=[("s", 97, 100), ("b", 101, 102)], size=124, small=52, y=CAP)            # SI VOUS VOULEZ RENTRER / DES MANDATS
c.emph(103, 112, layout=[("s", 103, 108), ("b", 109, 112)], size=120, small=44, y=CAP)          # SANS COURIR APRÈS LES MÊMES CONTACTS / QUE TOUT LE MONDE.
c.punch(t(102), 1.05)

# ════════ FACE — FIN : « Je vous appelle personnellement pour voir comment implémenter ce système directement dans votre agence immobilière. »
c.sfx("cutzoom", deb(113))
c.emph(113, 116, layout=[("s", 113, 115), ("b", 116, 116)], size=116, small=50, y=CAP)        # JE VOUS APPELLE / PERSONNELLEMENT
c.emph(117, 127, layout=[("s", 117, 120), ("s", 121, 123), ("b", 124, 127)], size=104, small=44, y=CAP, until=c.dur)   # … / DANS VOTRE AGENCE IMMOBILIÈRE.
B.icon(c, c.cam, "phoneup", 915, 640, 110, deb(113) + 0.1, c.dur + 0.5, draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True, chip=True)
c.punch(t(116), 1.05)

# ════════ couche de bruitages discrets
for i in (1, 5, 10, 16, 20, 25, 32, 36, 41, 43, 52, 56, 65, 72, 79, 82, 91, 102, 112, 116, 127):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Il faut arrêter ça »)
c.voiles_auto(logo_fin="assets/signe-white.png")                 # v3 (19/11) : flou foncé sur chaque regard hors caméra (plus d'image figée)
c.snap_cuts()                                                     # v2 : snap zoom sur chaque coupe visible
c.cam_moves(intro=1.18)
DROP = t(33)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
