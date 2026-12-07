#!/usr/bin/env python3
"""Pub 11 B — variante 5 au plus près du script (demande du 28/10) : même début que la pub 11, puis les preuves DANS L'ORDRE DU SCRIPT :
   Infiniment Bleu (porche 0082, sans « Ah oui, et aussi »), New Home avec la NOUVELLE prise du 21/10 (terrasse 0236, « Plus d'un
   million d'euros de projets de rénovation haut de gamme en quelques semaines… »), T&T (couloir 0085), puis le bouton.
   Fil rouge visuel : la jauge du chiffre d'affaires, l'entonnoir du flux régulier, l'avant / après, puis les preuves comptées.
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

# ───────────── 0:00 ACCROCHE — à qui s'adresse la pub : la jauge du chiffre d'affaires
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 6, layout=[("s", 0, 1), ("b", 2, 3), ("s", 4, 6)], size=134, small=46, y=1250)    # AUX ENTREPRISES / DU BTP / QUI FONT MINIMUM
c.punch(t(2), 1.07)
c.sfx("cutzoom", f2t(51))
c.cam.hide_captions(t(7) - 0.08, f2t(126))                    # la jauge tient lieu de sous-titre pour le chiffre
B.ca_gauge(c, c.cam, t(7) - 0.08, t(7), 0.9, f2t(126), 500000, y=1110, r=172, top="minimum",
           sub="de chiffre d'affaires annuel", sub_t=t(9) - 0.03)   # 500 000 € / DE CHIFFRE D'AFFAIRES ANNUEL
B.shake(c, t(7) + 0.9, 7)

# ───────────── 0:04.2 « Combien de chantiers qualifiés pourriez-vous signer en plus chaque mois… »
c.sfx("cutzoom", f2t(126))
c.emph(13, 22, layout=[("s", 13, 14), ("b", 15, 16), ("s", 17, 22)], size=104, y=1255)     # COMBIEN DE / CHANTIERS QUALIFIÉS / POURRIEZ-VOUS SIGNER EN PLUS CHAQUE MOIS
B.icon(c, c.cam, "question", 540, 995, 132, t(13), f2t(212), draw=True, sfx=("write", -2), sw=2.0)
c.punch(t(19), 1.07)
# carte : « si vous aviez un flux de demandes régulier » — les demandes tombent dans l'entonnoir à intervalles réguliers
with c.card(212, 280) as k:
    k.emph(23, 30, layout=[("s", 23, 26), ("b", 27, 28), ("b", 29, 30)], size=108, small=46, y=410)   # SI VOUS AVIEZ UN / FLUX DE / DEMANDES RÉGULIER ?
    B.funnel(c, k, k.t0, 0.36, 3, k.t1, y=900)
c.sfx("riser_short", f2t(212) - 0.02); c.sfx("whoosh", f2t(212)); c.sfx("shutter", f2t(212) + 0.01); c.sfx("bass", f2t(212), -4)
c.sfx("whoosh", f2t(280), -2)

# ───────────── 0:09.3 « À ce niveau, dépendre du bouche-à-oreille, c'est subir les creux entre deux gros chantiers »
c.norm(31, 33)                                                # À CE NIVEAU,
c.emph(34, 38, layout=[("s", 34, 35), ("b", 36, 38)], size=112, y=1255)                      # DÉPENDRE DU / BOUCHE À OREILLE
B.icon(c, c.cam, "bubble", 540, 1000, 124, t(34) - 0.04, f2t(340), sfx=("pop", -1))
c.sfx("cutzoom", f2t(340))
c.emph(39, 46, layout=[("s", 39, 40), ("b", 41, 42), ("s", 43, 46)], size=124, y=1270)      # C'EST SUBIR / LES CREUX / ENTRE DEUX GROS CHANTIERS
B.gap_bars(c, c.cam, t(39) - 0.05, t(42), f2t(403), y=1110, h=180)
B.shake(c, t(42) + 0.02, 10); c.punch(t(41), 1.05, sfx=False)

# ───────────── 0:13.4 « Chez Signé, on installe directement dans votre entreprise un système… »
c.sfx("cutzoom", f2t(403))
B.logo_pop(c, c.cam, "assets/signe-white.png", t(47) - 0.04, f2t(437), y=990, width=330, ratio=0.707, hard_out=True)
c.emph(47, 54, layout=[("s", 47, 51), ("b", 52, 54)], size=108, y=1255)                     # CHEZ SIGNÉ, ON INSTALLE DIRECTEMENT / DANS VOTRE ENTREPRISE
c.sfx("cutzoom", f2t(437)); c.punch(t(52), 1.06, sfx=False)
B.icon(c, c.cam, "building", 540, 1000, 124, t(52) - 0.06, f2t(477), draw=True, sfx=("write", -3), sw=2.0)
# carte : « …un système pour que cela change complètement » — avant / après
with c.card(477, 540) as k:
    k.emph(55, 61, layout=[("s", 55, 58), ("b", 59, 61)], size=96, small=46, y=370)          # UN SYSTÈME POUR QUE / CELA CHANGE COMPLÈTEMENT
    B.before_after(c, k, k.t0 + 0.08, t(59) - 0.05, k.t1, y=1010)
c.sfx("riser_short", f2t(477) - 0.02); c.sfx("whoosh", f2t(477)); c.sfx("shutter", f2t(477) + 0.01); c.sfx("bass", f2t(477), -4)
c.sfx("whoosh", f2t(540), -2)

# ───────────── 0:18 « Et vous n'avez pas à me croire sur parole, il suffit juste de regarder où est-ce qu'on est »
c.emph(62, 70, layout=[("s", 62, 67), ("b", 68, 70)], size=104, y=1255)                     # ET VOUS N'AVEZ PAS À ME / CROIRE SUR PAROLE
c.punch(t(68), 1.07)
c.flash(f2t(582), 0.35, 0.22); c.sfx("whoosh", f2t(582), -3)                                 # plan d'ensemble : la terrasse du chantier
c.emph(71, 80, layout=[("s", 71, 74), ("b", 75, 75), ("s", 76, 80)], size=124, small=44, y=1330)   # IL SUFFIT JUSTE DE / REGARDER / OÙ EST-CE QU'ON EST ACTUELLEMENT
B.focus_frame(c, c.cam, t(75) - 0.05, f2t(645), x=120, y=260, w=840, h=960, label="Chantier en cours")


# ───────────── 0:21.5 INFINIMENT BLEU (porche) — la boîte de réception qui déborde, puis la signature
c.flash(f2t(645), 0.45, 0.26); c.sfx("whoosh", f2t(645), -2); c.sfx("shutter", f2t(645) + 0.01)
c.emph(81, 85, layout=[("b", 81, 82), ("s", 83, 85)], size=98)                               # INFINIMENT BLEU, / QUI A REÇU
B.icon(c, c.cam, "wave", 540, 1010, 120, t(81), f2t(679), color="#38d6f2", hard_out=True, sfx=("sparkle", 0), sw=2.4)
with c.card(679, 752) as k:
    B.lead_feed(c, k, k.t0 + 0.02, k.t1, n=30, y_num=430, top=730, h=500, t_label=t(87) - 0.05)   # 30 / DEMANDES DE DEVIS + le fil des demandes
    k.norm(90, 95, y=1370, size=46, width=820)                # EN SEULEMENT UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(679) - 0.02); c.sfx("whoosh", f2t(679)); c.sfx("shutter", f2t(679) + 0.01); c.sfx("bass", f2t(679), -4)
c.sfx("whoosh", f2t(752), -2)
c.emph(96, 101, layout=[("s", 96, 97), ("b", 98, 101)], size=100, y=1260)                    # ET A SIGNÉ / SON PREMIER CHANTIER
B.signature(c, c.cam, t(98) - 0.05, f2t(794), cy=1010, w=380)
c.sfx("cutzoom", f2t(794))
c.emph(102, 106, layout=[("s", 102, 104), ("b", 105, 106)], size=132, y=1265)                # EN MOINS DE / DEUX SEMAINES
B.icon(c, c.cam, "clock", 540, 1005, 120, t(102), f2t(828), draw=True, sfx=("write", -3), sw=2.0)
c.punch(t(105), 1.07)

# ───────────── 0:27.6 NEW HOME (terrasse, prise du 21/10) — la courbe qui s'envole, le haut de gamme, la Côte d'Azur
c.flash(f2t(828), 0.45, 0.26); c.sfx("whoosh", f2t(828), -2); c.sfx("shutter", f2t(828) + 0.01)
c.emph(107, 112, layout=[("s", 107, 108), ("b", 109, 110), ("s", 111, 112)], size=120, y=1265)   # PLUS D'UN / MILLION D'EUROS / DE PROJETS
B.rocket_chart(c, c.cam, t(107) - 0.05, 0.8, f2t(885), 1000000, y=1000, w=600, h=220)
c.punch(t(109), 1.08, sfx=False); B.shake(c, t(109) + 0.75, 10); c.sfx("impact", t(109) + 0.75, -4); c.sfx("money", t(110), -4)
c.sfx("cutzoom", f2t(885))
c.emph(113, 120, layout=[("s", 113, 114), ("b", 115, 117), ("s", 118, 120)], size=122, small=44, y=1265)   # DE RÉNOVATION / HAUT DE GAMME / EN QUELQUES SEMAINES
B.icon(c, c.cam, "gem", 540, 1000, 128, t(115) - 0.08, f2t(930), draw=True, sfx=("sparkle", -1), sw=1.9)
c.sfx("cutzoom", f2t(930))
c.emph(121, 128, layout=[("s", 121, 126), ("b", 127, 128)], size=124, small=44, y=1265)       # C'EST CE QU'ON A APPORTÉ À / NEW HOME,
c.punch(t(127), 1.06, sfx=False)
c.sfx("cutzoom", f2t(974))
c.emph(129, 141, layout=[("s", 129, 133), ("b", 134, 137), ("s", 138, 141)], size=104, small=42, y=1300)   # UNE ENTREPRISE DE RÉNOVATION ET / CONSTRUCTION HAUT DE GAMME / SUR LA CÔTE D'AZUR
B.chips(c, c.cam, [(t(132) - 0.05, "wrench", "Rénovation"), (t(134) - 0.05, "house", "Construction"), (t(140) - 0.05, "pin", "Côte d'Azur")],
        f2t(1072), y=1010)

# ───────────── 0:35.8 T&T CONSTRUCTION (couloir) — les demandes comptées une à une, puis les 400 €
c.flash(f2t(1072), 0.45, 0.26); c.sfx("whoosh", f2t(1072), -2); c.sfx("shutter", f2t(1072) + 0.01)
c.cam.hide_captions(f2t(1072), f2t(1099))
B.logo_pop(c, c.cam, "assets/tt-construction.png", f2t(1072) + 0.02, f2t(1099), y=1150, width=230, ratio=1.182, hard_out=True)
with c.card(1099, 1268) as k:                                 # la carte reste jusqu'à « pour seulement »
    B.tally_grid(c, k, logo=("assets/tt-construction-t.png", 400, 150, 1.182), header=(145, 147, 565),     # ON A APPORTÉ
                 rows=[(148, "house", 745, 149, 154), (156, "wrench", 1010, 157, 160)],   # 5 ⌂⌂⌂⌂⌂ DEMANDES DE CONSTRUCTION… / 8 🔧… RÉNOVATION COMPLÈTE
                 total=(161, "= 13 demandes", 1250), footer=(161, 166, 1425, "calendar"), size=84, gap=12, x_num=140, x_ic=245)   # EN MOINS D'UN MOIS DE CAMPAGNE
c.sfx("riser_short", f2t(1099) - 0.02); c.sfx("whoosh", f2t(1099)); c.sfx("shutter", f2t(1099) + 0.01); c.sfx("bass", f2t(1099), -4)
c.sfx("whoosh", f2t(1268), -2)
c.emph(167, 174, layout=[("s", 167, 168), ("b", 169, 170), ("s", 171, 174)], size=128, small=44, underline=True, y=1265,
       until=f2t(1360), count={169: (0, 400, 0.45)})          # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(169) - 0.9, -3); c.sfx("impact", t(169), -3); c.sfx("money", t(170)); c.sfx("money", t(170) + 0.35, -4)
c.punch(t(169), 1.10, sfx=False); B.shake(c, t(169), 14); c.flash(t(169), 0.3, 0.22)
B.money_rain(c, c.cam, t(169) + 0.05, f2t(1360), n=14, seed=29)
for j in range(8): c.sfx("tick", t(169) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:45.3 APPEL À L'ACTION (terrasse, face caméra)
c.flash(f2t(1360), 0.45, 0.26); c.sfx("whoosh", f2t(1360), -2); c.sfx("shutter", f2t(1360) + 0.01)
c.cam.hide_captions(f2t(1360), t(180))
B.cta_button(c, t(175), t(178) + 0.1, t(180))
c.sfx("cutzoom", f2t(1398))
c.emph(180, 190, layout=[("s", 180, 183), ("b", 184, 187), ("s", 188, 190)], size=104, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / CE QUE CELA DONNERAIT / POUR VOTRE ENTREPRISE
c.punch(t(184), 1.06)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(31)); c.sfx("textpop", t(90))
for i in (2, 15, 27, 36, 41, 52, 59, 68, 75, 81, 98, 105, 109, 115, 127, 134, 184): c.sfx("swoosh", t(i) + 0.03, -3)   # chaque gros mot
c.sfx("pop", t(175) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « un million », la pluie de billets sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(109)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(190) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
