#!/usr/bin/env python3
"""Pub 12 — variante 6 du script du 27/10 : « Vous dirigez une entreprise du BTP qui fait déjà au minimum 500 000 € par an ?
   Alors vous savez très bien que le bouche-à-oreille a un plafond. »
   Tournée le 21/10 sur la terrasse du chantier (rush 0236, polo noir) ; preuves des anciens rushes dans l'ordre du script :
   New Home (dehors 0093), T&T (couloir 0085), Infiniment Bleu (porche 0082).
   Fil rouge visuel : le plafond (barres qui s'écrasent), les marches du niveau supérieur verrouillé, puis le mois rempli de demandes.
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

# ───────────── 0:00 ACCROCHE — « Vous dirigez une entreprise du BTP qui fait déjà au minimum 500 000 euros… »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 5, layout=[("s", 0, 1), ("b", 2, 5)], size=112, y=1250)                           # VOUS DIRIGEZ / UNE ENTREPRISE DU BTP
B.icon(c, c.cam, "building", 540, 1000, 128, t(2), f2t(45), draw=True, sfx=("write", -2), sw=2.0)
c.punch(t(2), 1.06)
c.sfx("cutzoom", f2t(45))
c.emph(6, 17, layout=[("s", 6, 10), ("b", 11, 12), ("s", 13, 17)], size=138, small=44, underline=True, y=1255)
#                                                               QUI FAIT DÉJÀ AU MINIMUM / 500 000 EUROS / DE CHIFFRE D'AFFAIRES PAR AN ?
c.punch(t(11), 1.08, sfx=False); B.shake(c, t(11), 10); c.flash(t(11), 0.28, 0.2); c.sfx("bass", t(11), -2); c.sfx("hit", t(11), -4)

# ───────────── 0:04.4 carte : « Alors vous savez très bien que le bouche-à-oreille a un plafond »
with c.card(133, 219) as k:
    k.emph(18, 30, layout=[("s", 18, 23), ("b", 24, 27), ("b", 28, 30)], size=108, small=44, y=390)   # ALORS VOUS SAVEZ TRÈS BIEN QUE / LE BOUCHE À OREILLE / A UN PLAFOND
    B.ceiling_bars(c, k, k.t0 + 0.1, t(28) + 0.05, k.t1, y_base=1330, y_ceil=840)
c.sfx("riser_short", f2t(133) - 0.02); c.sfx("whoosh", f2t(133)); c.sfx("shutter", f2t(133) + 0.01); c.sfx("bass", f2t(133), -4)
c.sfx("whoosh", f2t(219), -2)

# ───────────── 0:07.3 « C'est bien, il vous a amené jusqu'ici, mais il ne vous fera pas passer au niveau supérieur »
c.emph(31, 37, layout=[("s", 31, 32), ("b", 33, 37)], size=100, y=1255)                    # C'EST BIEN, / IL VOUS A AMENÉ JUSQU'ICI
B.icon(c, c.cam, "check", 540, 1000, 120, t(31), f2t(275), draw=True, sfx=("check", -2), sw=2.6)
c.sfx("cutzoom", f2t(275))
c.emph(38, 47, layout=[("s", 38, 43), ("b", 44, 47)], size=100, y=1265)                    # MAIS IL NE VOUS FERA PAS / PASSER AU NIVEAU SUPÉRIEUR
B.level_steps(c, c.cam, t(38) - 0.05, t(46), f2t(364), y=1160, w=150, h=62)
c.punch(t(46), 1.05, sfx=False)

# ───────────── 0:12.2 « Chez Signé, on installe directement dans votre entreprise un système… »
c.sfx("cutzoom", f2t(364))
c.emph(48, 55, layout=[("s", 48, 52), ("b", 53, 55)], size=106, y=1260)                    # CHEZ SIGNÉ, ON INSTALLE DIRECTEMENT / DANS VOTRE ENTREPRISE
B.plug_in(c, c.cam, t(48) - 0.04, t(53), t(55), f2t(463), y=1010, piece="Système", base="Votre entreprise")
c.sfx("cutzoom", f2t(419)); c.punch(t(55), 1.05, sfx=False)
# carte : « …pour que vous receviez chaque mois des demandes pour des projets qualifiés » — le mois se remplit
with c.card(463, 571) as k:
    k.emph(58, 69, layout=[("s", 58, 63), ("b", 64, 65), ("s", 66, 69)], size=100, small=42, y=330)   # POUR QUE VOUS RECEVIEZ CHAQUE MOIS / DES DEMANDES / POUR DES PROJETS QUALIFIÉS
    T0 = k.t0 + 0.4
    B.month_grid(c, k, k.t0 + 0.05, [(T0 + 0.27 * j, d) for j, d in enumerate((2, 5, 9, 12, 16, 19, 23, 26, 29))], k.t1, month="CHAQUE MOIS", y=1010)
c.sfx("riser_short", f2t(463) - 0.02); c.sfx("whoosh", f2t(463)); c.sfx("shutter", f2t(463) + 0.01); c.sfx("bass", f2t(463), -4)
c.sfx("whoosh", f2t(571), -2)

# ───────────── 0:19 « Et puis pas besoin de croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement »
c.emph(70, 77, layout=[("s", 70, 74), ("b", 75, 77)], size=104, y=1255)                    # ET PUIS PAS BESOIN DE / CROIRE SUR PAROLE
c.punch(t(75), 1.07)
c.flash(f2t(614), 0.35, 0.22); c.sfx("whoosh", f2t(614), -3)                                 # plan d'ensemble : la terrasse et ses étais
c.emph(78, 87, layout=[("s", 78, 81), ("b", 82, 82), ("s", 83, 87)], size=124, small=44, y=1330)   # IL SUFFIT JUSTE DE / REGARDER / OÙ EST-CE QU'ON EST ACTUELLEMENT
TIP, LAB = (122, 900), (600, 330)                             # l'étai de gauche, l'étiquette au-dessus de la tête (réglés sur l'image à 21 s)
B.pointer_label(c, c.cam, t(82) - 0.05, f2t(674), TIP, LAB, "Chantier en cours")

# ───────────── 0:22.5 NEW HOME (dehors) — le chiffre choc : un million
c.flash(f2t(674), 0.45, 0.26); c.sfx("whoosh", f2t(674), -2); c.sfx("shutter", f2t(674) + 0.01)
c.emph(88, 94, layout=[("s", 88, 88), ("b", 89, 90), ("s", 91, 94)], size=118, y=1265)     # CHEZ / NEW HOME, / SUR LA CÔTE D'AZUR,
B.icon(c, c.cam, "pin", 540, 1010, 118, t(91) - 0.05, f2t(734), draw=True, sfx=("ping", -2), sw=2.2)
c.sfx("cutzoom", f2t(734))
c.emph(95, 104, layout=[("s", 95, 99), ("b", 100, 102), ("s", 103, 104)], size=112, small=44, y=1265, until=f2t(777))   # ON A PU GÉNÉRER PLUS / D'UN MILLION D'EUROS / DE PROJETS
B.big_counter(c, c.cam, t(100) - 0.05, 0.7, 1000000, y=1010, size=118, prefix="+", suffix=" €", t1=f2t(777))
c.sfx("riser", t(101) - 0.9, -2); c.sfx("impact", t(101), -3); c.sfx("money", t(101) + 0.1); c.sfx("money", t(101) + 0.45, -4)
c.punch(t(101), 1.08, sfx=False); B.shake(c, t(101), 14); c.flash(t(101), 0.3, 0.22)
B.money_rain(c, c.cam, t(101) + 0.05, f2t(777), n=14, seed=31)

# ───────────── 0:25.9 T&T CONSTRUCTION (couloir) — le tableau des demandes, puis les 400 €
c.flash(f2t(777), 0.45, 0.26); c.sfx("whoosh", f2t(777), -2); c.sfx("shutter", f2t(777) + 0.01)
c.cam.hide_captions(f2t(777), f2t(803))
B.logo_pop(c, c.cam, "assets/tt-construction.png", f2t(777) + 0.02, f2t(803), y=1150, width=230, ratio=1.182, hard_out=True)
with c.card(803, 973) as k:                                   # la carte reste jusqu'à « pour seulement »
    k.norm(108, 110, y=410, size=54, text="ON A APPORTÉ", until=f2t(973))
    B.kanban(c, k, [("Construction neuve", "house", 5, t(111) - 0.05, 0.14),
                    ("Rénovation complète", "wrench", 8, t(119) - 0.05, 0.12)], top=520, w=470, gap=30, card_h=74,
             footer=(124, 129, 1450, "calendar"))                # EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(803) - 0.02); c.sfx("whoosh", f2t(803)); c.sfx("shutter", f2t(803) + 0.01); c.sfx("bass", f2t(803), -4)
c.sfx("whoosh", f2t(973), -2)
c.emph(130, 137, layout=[("s", 130, 131), ("b", 132, 133), ("s", 134, 137)], size=128, small=44, underline=True, y=1265,
       until=f2t(1065), count={132: (0, 400, 0.45)})          # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("money", t(133)); c.punch(t(132), 1.08, sfx=False); B.shake(c, t(132), 8); c.flash(t(132), 0.25, 0.2)
for j in range(8): c.sfx("tick", t(132) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:35.5 INFINIMENT BLEU (porche) — la grille des 30 devis, puis le contrat signé
c.flash(f2t(1065), 0.45, 0.26); c.sfx("whoosh", f2t(1065), -2); c.sfx("shutter", f2t(1065) + 0.01)
c.norm(138, 141, text="AH OUI, ET AUSSI")
c.emph(142, 146, layout=[("b", 142, 143), ("s", 144, 146)], size=98)                         # INFINIMENT BLEU, / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1010, 120, t(142), f2t(1127), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(1127, 1199) as k:
    B.devis_grid(c, k, k.t0 + 0.02, 1.2, n=30, per_row=6, y=1000, size=94, gap=16, y_num=400, t_label=t(148) - 0.05)   # 30 / DEMANDES DE DEVIS
    k.norm(151, 156, y=1420, size=46, width=820)              # EN SEULEMENT UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(1127) - 0.02); c.sfx("whoosh", f2t(1127)); c.sfx("shutter", f2t(1127) + 0.01); c.sfx("bass", f2t(1127), -4)
c.sfx("whoosh", f2t(1199), -2)
c.emph(157, 162, layout=[("s", 157, 159), ("b", 160, 162)], size=100, y=1265)                # ET A SIGNÉ / SON PREMIER CHANTIER
B.contract_sign(c, c.cam, t(157) - 0.05, t(159), f2t(1276), cy=985, w=250)
c.sfx("cutzoom", f2t(1242))
c.emph(163, 167, layout=[("s", 163, 165), ("b", 166, 167)], size=130, y=1265)                # EN MOINS DE / DEUX SEMAINES
c.punch(t(166), 1.06, sfx=False)

# ───────────── 0:42.5 APPEL À L'ACTION (terrasse, face caméra)
c.flash(f2t(1276), 0.45, 0.26); c.sfx("whoosh", f2t(1276), -2); c.sfx("shutter", f2t(1276) + 0.01)
c.cam.hide_captions(f2t(1276), t(173))
B.cta_button(c, t(168), t(171) + 0.1, t(173))
c.sfx("cutzoom", f2t(1314))
c.emph(173, 183, layout=[("s", 173, 176), ("b", 177, 180), ("s", 181, 183)], size=104, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / CE QUE CELA DONNERAIT / POUR VOTRE ENTREPRISE
c.punch(t(177), 1.06)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(108)); c.sfx("textpop", t(138)); c.sfx("textpop", t(151))
for i in (2, 11, 24, 28, 33, 44, 53, 64, 75, 82, 89, 100, 142, 160, 166, 177): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot
c.sfx("pop", t(168) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « un million »)
c.cam_moves(intro=1.2)
DROP = t(101)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(183) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
