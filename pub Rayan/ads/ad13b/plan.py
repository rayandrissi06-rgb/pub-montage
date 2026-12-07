#!/usr/bin/env python3
"""Pub 13 B — variante 7 au plus près du script (demande du 28/10) : même début que la pub 13, puis les preuves DANS L'ORDRE DU
   SCRIPT : Infiniment Bleu (porche 0082, sans « Ah oui, et aussi »), T&T (couloir 0085), la méthode, le bouton.
   (Pub 13 : « Plus d'un million d'euros de projets de rénovation haut de gamme en quelques semaines. C'est ce qu'on a apporté à New Home… »)
   Tournée le 21/10 sur la terrasse du chantier (rush 0236, polo noir) ; preuves des anciens rushes : T&T (dehors 0093), Infiniment
   Bleu (porche 0082). Fil rouge visuel : le haut de gamme (diamant, carte de la Côte d'Azur), le seuil des 500 000 €, la courbe
   qui se retourne, puis les preuves en jauges, la boîte de réception et le sceau « signé ».
   t(i) = début du mot i de words.json (s), f2t(n) = image n du montage (timemap à l'identité : écrit après le resserrage)."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t = c.t
c.sfx_duck_db = 4                                             # la voix d'abord : bruitages atténués sous la parole
for f in ("tt-construction.png", "tt-construction-t.png"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — le résultat d'abord : un million d'euros de projets haut de gamme
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 5, layout=[("s", 0, 1), ("b", 2, 3), ("s", 4, 5)], size=128, small=46, y=1255)    # PLUS D'UN / MILLION D'EUROS / DE PROJETS
B.big_counter(c, c.cam, t(2) - 0.08, 0.55, 1000000, y=1010, size=112, prefix="+", suffix=" €", t1=f2t(41))
c.punch(t(2), 1.07, sfx=False); B.shake(c, t(2) + 0.55, 9); c.sfx("money", t(2) + 0.5, -5); c.sfx("hit", t(2) + 0.55, -3)
c.sfx("cutzoom", f2t(41))
c.emph(6, 13, layout=[("s", 6, 7), ("b", 8, 10), ("s", 11, 13)], size=124, small=46, y=1255)  # DE RÉNOVATION / HAUT DE GAMME / EN QUELQUES SEMAINES
B.icon(c, c.cam, "gem", 540, 1000, 132, t(8) - 0.08, f2t(102), draw=True, sfx=("sparkle", -1), sw=1.9)
c.punch(t(8), 1.05, sfx=False)

# ───────────── 0:03.4 « C'est ce qu'on a apporté à New Home, une entreprise de rénovation et construction haut de gamme… »
c.sfx("cutzoom", f2t(102))
c.norm(14, 18, text="C'EST CE QU'ON A APPORTÉ")
with c.card(128, 244) as k:
    k.emph(19, 21, layout=[("s", 19, 19), ("b", 20, 21)], size=150, small=46, y=380, until=f2t(244))        # À / NEW HOME
    B.france_map(c, k, k.t0 + 0.1, k.t1, cx=540, top=560, size=400, label="Côte d'Azur", t_pin=t(29) - 0.1)
    B.chips(c, k, [(t(25) - 0.05, "wrench", "Rénovation"), (t(27) - 0.05, "house", "Construction"), (t(28) - 0.05, "gem", "Haut de gamme")],
            k.t1, y=1300)                                     # RÉNOVATION · CONSTRUCTION · HAUT DE GAMME
c.sfx("riser_short", f2t(128) - 0.02); c.sfx("whoosh", f2t(128)); c.sfx("shutter", f2t(128) + 0.01); c.sfx("bass", f2t(128), -4)
c.sfx("whoosh", f2t(244), -2)

# ───────────── 0:08.1 « Si vous dirigez une entreprise du BTP à minimum 500 000 euros de chiffre d'affaires par an, »
c.emph(35, 43, layout=[("s", 35, 37), ("b", 38, 41), ("s", 42, 43)], size=108, y=1260)       # SI VOUS DIRIGEZ / UNE ENTREPRISE DU BTP / À MINIMUM
B.threshold_meter(c, c.cam, t(38) - 0.05, t(44) - 0.1, f2t(363), y=1040, w=720)
c.sfx("cutzoom", f2t(302))
c.emph(44, 50, layout=[("b", 44, 45), ("s", 46, 50)], size=128, small=44, underline=True, y=1260)   # 500 000 EUROS / DE CHIFFRE D'AFFAIRES PAR AN
c.punch(t(44), 1.06, sfx=False); c.sfx("bass", t(44), -3)

# ───────────── 0:12.1 « et que vos chantiers dépendent encore du bouche-à-oreille, on installe un système… pour que cela change radicalement »
c.sfx("cutzoom", f2t(363))
c.emph(51, 60, layout=[("s", 51, 55), ("b", 56, 60)], size=108, y=1260)                      # ET QUE VOS CHANTIERS DÉPENDENT / ENCORE DU BOUCHE À OREILLE
B.trend_flip(c, c.cam, t(55) - 0.05, t(72) - 0.05, f2t(546), y=1000, w=580, h=200)
c.sfx("cutzoom", f2t(436))
c.emph(61, 68, layout=[("s", 61, 63), ("b", 64, 65), ("s", 66, 68)], size=104, y=1265)      # ON INSTALLE UN / SYSTÈME DIRECTEMENT / DANS VOTRE ENTREPRISE
c.sfx("cutzoom", f2t(497))
c.emph(69, 73, layout=[("s", 69, 71), ("b", 72, 73)], size=118, y=1265)                      # POUR QUE CELA / CHANGE RADICALEMENT
c.punch(t(72), 1.07, sfx=False); B.shake(c, t(72) + 0.4, 8)


# ───────────── 0:18.2 INFINIMENT BLEU (porche) — la boîte de réception qui compte jusqu'à 30, puis le sceau
c.flash(f2t(546), 0.45, 0.26); c.sfx("whoosh", f2t(546), -2); c.sfx("shutter", f2t(546) + 0.01)
c.emph(74, 78, layout=[("b", 74, 75), ("s", 76, 78)], size=98)                               # INFINIMENT BLEU, / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1010, 120, t(74), f2t(580), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(580, 652) as k:
    k.emph(79, 82, layout=[("b", 79, 79), ("s", 80, 82)], size=190, small=46, y=420, until=f2t(652))   # 30 / DEMANDES DE DEVIS
    B.inbox_badge(c, k, k.t0 + 0.05, k.t0 + 0.25, k.t0 + 1.3, n=30, y=930, size=300)
    B.chips(c, k, [(t(83) - 0.05, "calendar", "En seulement un mois de campagne")], k.t1, y=1330)
c.sfx("riser_short", f2t(580) - 0.02); c.sfx("whoosh", f2t(580)); c.sfx("shutter", f2t(580) + 0.01); c.sfx("bass", f2t(580), -4)
c.sfx("whoosh", f2t(652), -2)
c.emph(89, 94, layout=[("s", 89, 91), ("b", 92, 94)], size=100, y=1265)                      # ET A SIGNÉ / SON PREMIER CHANTIER
B.seal_badge(c, c.cam, t(91) + 0.05, f2t(729), cy=985, size=250, sub="")
c.sfx("cutzoom", f2t(695))
c.emph(95, 99, layout=[("s", 95, 97), ("b", 98, 99)], size=130, y=1270)                      # EN MOINS DE / DEUX SEMAINES
c.punch(t(98), 1.06, sfx=False)

# ───────────── 0:24.3 T&T CONSTRUCTION (couloir) — les deux jauges, puis les 400 € (temps fort de la musique)
c.flash(f2t(729), 0.45, 0.26); c.sfx("whoosh", f2t(729), -2); c.sfx("shutter", f2t(729) + 0.01)
c.cam.hide_captions(f2t(729), f2t(755))
B.logo_pop(c, c.cam, "assets/tt-construction.png", f2t(729) + 0.02, f2t(755), y=1150, width=230, ratio=1.182, hard_out=True)
with c.card(755, 925) as k:
    k.norm(103, 105, y=420, size=56, text="ON A APPORTÉ", until=f2t(925))
    B.ca_gauge(c, k, t(106) - 0.1, t(106) - 0.05, 0.4, k.t1, 5, y=880, r=150, top="demandes", suffix="", cx=300,
               sub="Construction<br/>neuve", sub_t=t(108))
    B.ca_gauge(c, k, t(114) - 0.1, t(114) - 0.05, 0.45, k.t1, 8, y=880, r=150, top="demandes", suffix="", cx=780,
               sub="Rénovation<br/>complète", sub_t=t(116))
    B.chips(c, k, [(t(119) - 0.05, "calendar", "En moins d'un mois de campagne")], k.t1, y=1330)
c.sfx("riser_short", f2t(755) - 0.02); c.sfx("whoosh", f2t(755)); c.sfx("shutter", f2t(755) + 0.01); c.sfx("bass", f2t(755), -4)
c.sfx("whoosh", f2t(925), -2)
c.emph(125, 132, layout=[("s", 125, 126), ("b", 127, 128), ("s", 129, 132)], size=128, small=44, underline=True, y=1265,
       until=f2t(1017), count={127: (0, 400, 0.45)})          # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(127) - 0.9, -2); c.sfx("impact", t(127), -3); c.sfx("money", t(128)); c.sfx("money", t(128) + 0.35, -4)
c.punch(t(127), 1.10, sfx=False); B.shake(c, t(127), 14); c.flash(t(127), 0.3, 0.22)
B.money_rain(c, c.cam, t(127) + 0.05, f2t(1017), n=14, seed=43)
for j in range(8): c.sfx("tick", t(127) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:33.9 « Ce n'est pas de la chance ni du hasard » (barrés) → carte « c'est une méthode… »
c.flash(f2t(1017), 0.45, 0.26); c.sfx("whoosh", f2t(1017), -2); c.sfx("shutter", f2t(1017) + 0.01)
c.emph(133, 141, layout=[("s", 133, 137), ("b", 138, 138), ("s", 139, 140), ("b", 141, 141)], size=110, y=1265,
       strike={138: t(138) + 0.12, 141: t(141) + 0.12}, until=f2t(1063))   # CE N'EST PAS DE LA / CHANCE / NI DU / HASARD (barrés)
B.icon(c, c.cam, "dice", 540, 1005, 120, t(137) - 0.05, f2t(1063), sfx=("pop", -1), sw=2.0)
B.red_slash(c, c.cam, t(141) + 0.14, f2t(1063), cx=540, cy=1005, w=190)
c.sfx("slash", t(138) + 0.16); c.sfx("slash", t(141) + 0.16, -2); c.punch(t(138), 1.05, sfx=False)
with c.card(1063, 1170) as k:
    k.emph(142, 153, layout=[("s", 142, 143), ("b", 144, 144), ("s", 145, 148), ("b", 149, 151), ("s", 152, 153)], size=118, small=44,
           underline=True, y=500)                             # C'EST UNE / MÉTHODE / QU'ON APPLIQUE À CHAQUE / ENTREPRISE DU BÂTIMENT / QU'ON ACCOMPAGNE
    B.repeat_row(c, k, t(147) - 0.05, 0.22, k.t1, n=4, y=1130, size=150, gap=40)
c.sfx("riser_short", f2t(1063) - 0.02); c.sfx("whoosh", f2t(1063)); c.sfx("shutter", f2t(1063) + 0.01); c.sfx("bass", f2t(1063), -4)
c.sfx("bass", t(144) + 0.02); B.shake(c, t(144) + 0.02, 10)
c.sfx("whoosh", f2t(1170), -2)

# ───────────── 0:39 APPEL À L'ACTION (terrasse, face caméra)
c.cam.hide_captions(f2t(1170), t(159))
B.cta_button(c, t(154), t(157) + 0.1, t(159))
c.sfx("cutzoom", f2t(1208))
c.emph(159, 169, layout=[("s", 159, 162), ("b", 163, 166), ("s", 167, 169)], size=104, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / CE QUE CELA DONNERAIT / POUR VOTRE ENTREPRISE
c.punch(t(163), 1.06)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(14)); c.sfx("textpop", t(103))
for i in (2, 8, 20, 38, 44, 56, 64, 72, 74, 92, 98, 144, 149, 163): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot
c.sfx("pop", t(154) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(127)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(169) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
