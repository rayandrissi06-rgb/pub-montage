#!/usr/bin/env python3
"""Pub 12 B — variante 6 au plus près du script (demande du 28/10) : même début que la pub 12, puis les preuves DANS L'ORDRE DU
   SCRIPT : New Home avec la NOUVELLE prise du 21/10 (terrasse 0236), Infiniment Bleu (porche 0082), T&T (couloir 0085), le bouton.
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


# ───────────── 0:22.5 NEW HOME (terrasse, prise du 21/10) — le chiffre choc : un million (temps fort de la musique)
c.sfx("cutzoom", f2t(674))
c.emph(88, 91, layout=[("s", 88, 89), ("b", 90, 91)], size=124, small=44, y=1265)          # PLUS D'UN / MILLION D'EUROS
B.big_counter(c, c.cam, t(90) - 0.05, 0.7, 1000000, y=1010, size=118, prefix="+", suffix=" €", t1=f2t(731))
c.sfx("riser", t(90) - 0.9, -2); c.sfx("impact", t(90), -3); c.sfx("money", t(90) + 0.1); c.sfx("money", t(90) + 0.45, -4)
c.punch(t(90), 1.08, sfx=False); B.shake(c, t(90), 14); c.flash(t(90), 0.3, 0.22)
B.money_rain(c, c.cam, t(90) + 0.05, f2t(776), n=14, seed=31)
c.sfx("cutzoom", f2t(731))
c.emph(92, 101, layout=[("s", 92, 95), ("b", 96, 98), ("s", 99, 101)], size=122, small=44, y=1265)   # DE PROJETS DE RÉNOVATION / HAUT DE GAMME / EN QUELQUES SEMAINES
B.icon(c, c.cam, "gem", 540, 1000, 128, t(96) - 0.08, f2t(776), draw=True, sfx=("sparkle", -1), sw=1.9)
c.sfx("cutzoom", f2t(776))
c.emph(102, 109, layout=[("s", 102, 107), ("b", 108, 109)], size=124, small=44, y=1265)       # C'EST CE QU'ON A APPORTÉ À / NEW HOME,
B.icon(c, c.cam, "pin", 540, 1005, 118, t(108) - 0.05, f2t(824), draw=True, sfx=("ping", -2), sw=2.2)
c.sfx("cutzoom", f2t(824))
c.emph(110, 122, layout=[("s", 110, 114), ("b", 115, 118), ("s", 119, 122)], size=104, small=42, y=1300)   # UNE ENTREPRISE DE RÉNOVATION ET / CONSTRUCTION HAUT DE GAMME / SUR LA CÔTE D'AZUR
B.chips(c, c.cam, [(t(113) - 0.05, "wrench", "Rénovation"), (t(115) - 0.05, "house", "Construction"), (t(121) - 0.05, "pin", "Côte d'Azur")],
        f2t(918), y=1010)

# ───────────── 0:30.6 INFINIMENT BLEU (porche) — la grille des 30 devis, puis le contrat signé
c.flash(f2t(918), 0.45, 0.26); c.sfx("whoosh", f2t(918), -2); c.sfx("shutter", f2t(918) + 0.01)
c.norm(123, 126, text="AH OUI, ET AUSSI")
c.emph(127, 131, layout=[("b", 127, 128), ("s", 129, 131)], size=98)                         # INFINIMENT BLEU, / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1010, 120, t(127), f2t(980), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(980, 1052) as k:
    B.devis_grid(c, k, k.t0 + 0.02, 1.2, n=30, per_row=6, y=1000, size=94, gap=16, y_num=400, t_label=t(133) - 0.05)   # 30 / DEMANDES DE DEVIS
    k.norm(136, 141, y=1420, size=46, width=820)              # EN SEULEMENT UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(980) - 0.02); c.sfx("whoosh", f2t(980)); c.sfx("shutter", f2t(980) + 0.01); c.sfx("bass", f2t(980), -4)
c.sfx("whoosh", f2t(1052), -2)
c.emph(142, 147, layout=[("s", 142, 144), ("b", 145, 147)], size=100, y=1265)                # ET A SIGNÉ / SON PREMIER CHANTIER
B.contract_sign(c, c.cam, t(142) - 0.05, t(144), f2t(1129), cy=985, w=250)
c.sfx("cutzoom", f2t(1095))
c.emph(148, 152, layout=[("s", 148, 150), ("b", 151, 152)], size=130, y=1265)                # EN MOINS DE / DEUX SEMAINES
c.punch(t(151), 1.06, sfx=False)

# ───────────── 0:37.6 T&T CONSTRUCTION (couloir) — le tableau des demandes, puis les 400 €
c.flash(f2t(1129), 0.45, 0.26); c.sfx("whoosh", f2t(1129), -2); c.sfx("shutter", f2t(1129) + 0.01)
c.cam.hide_captions(f2t(1129), f2t(1155))
B.logo_pop(c, c.cam, "assets/tt-construction.png", f2t(1129) + 0.02, f2t(1155), y=1150, width=230, ratio=1.182, hard_out=True)
with c.card(1155, 1325) as k:                                 # la carte reste jusqu'à « pour seulement »
    k.norm(156, 158, y=410, size=54, text="ON A APPORTÉ", until=f2t(1325))
    B.kanban(c, k, [("Construction neuve", "house", 5, t(159) - 0.05, 0.14),
                    ("Rénovation complète", "wrench", 8, t(167) - 0.05, 0.12)], top=520, w=470, gap=30, card_h=74,
             footer=(172, 177, 1450, "calendar"))                # EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(1155) - 0.02); c.sfx("whoosh", f2t(1155)); c.sfx("shutter", f2t(1155) + 0.01); c.sfx("bass", f2t(1155), -4)
c.sfx("whoosh", f2t(1325), -2)
c.emph(178, 185, layout=[("s", 178, 179), ("b", 180, 181), ("s", 182, 185)], size=128, small=44, underline=True, y=1265,
       until=f2t(1417), count={180: (0, 400, 0.45)})          # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("money", t(181)); c.punch(t(180), 1.08, sfx=False); B.shake(c, t(180), 8); c.flash(t(180), 0.25, 0.2)
for j in range(8): c.sfx("tick", t(180) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:47.2 APPEL À L'ACTION (terrasse, face caméra)
c.flash(f2t(1417), 0.45, 0.26); c.sfx("whoosh", f2t(1417), -2); c.sfx("shutter", f2t(1417) + 0.01)
c.cam.hide_captions(f2t(1417), t(191))
B.cta_button(c, t(186), t(189) + 0.1, t(191))
c.sfx("cutzoom", f2t(1455))
c.emph(191, 201, layout=[("s", 191, 194), ("b", 195, 198), ("s", 199, 201)], size=104, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / CE QUE CELA DONNERAIT / POUR VOTRE ENTREPRISE
c.punch(t(195), 1.06)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(123)); c.sfx("textpop", t(136)); c.sfx("textpop", t(156))
for i in (2, 11, 24, 28, 33, 44, 53, 64, 75, 82, 90, 96, 108, 115, 127, 145, 151, 195): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot
c.sfx("pop", t(186) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « un million »)
c.cam_moves(intro=1.2)
DROP = t(90)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(201) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
