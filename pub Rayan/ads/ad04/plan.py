#!/usr/bin/env python3
"""Pub 04 — « Entreprise du BTP : combien de chantiers pourriez-vous signer chaque mois si vous ne dépendiez pas du bouche-à-oreille ? »
   Tournée dehors (rush 0096), preuves T&T et New Home (rush 0093), plan de coupe du chantier (0091).
   Fil rouge visuel : le bouche-à-oreille barré, le téléphone qui ne sonne pas, puis le chantier généré et les chiffres.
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
for f in ("tt-construction.png", "tt-construction-t.png"): shutil.copyfile(f"{ROOT}/kit/img/{f}", f"{AD}/assets/{f}")

# ───────────── 0:00 ACCROCHE — la question
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 2, big=0, size=110, y=1240)                         # ENTREPRISE DU BTP
B.icon(c, c.cam, "building", 540, 960, 160, t(0) + 0.12, t(3) - 0.1, draw=True, sfx=("write", -3))
c.sfx("cutzoom", f2t(53))
c.emph(3, 9, layout=[("s", 3, 5), ("b", 6, 7), ("s", 8, 9)], size=96, y=1262, underline=True)   # COMBIEN DE CHANTIERS / POURRIEZ-VOUS SIGNER / CHAQUE MOIS
for k, x in enumerate((345, 475, 605)):                       # les chantiers s'additionnent… combien ?
    B.icon(c, c.cam, "house", x, 960, 104, t(5) + 0.13 * k, f2t(113), hard_out=True, sfx=("pop", -1 - k))
B.icon(c, c.cam, "question", 742, 955, 130, t(7) - 0.02, f2t(113), hard_out=True, sfx=("hit", -4), sw=2.6)
c.punch(t(6), 1.07, sfx=False)
c.sfx("cutzoom", f2t(113))
c.emph(10, 18, layout=[("s", 10, 14), ("b", 15, 18)], size=100, y=1260, text={18: "OREILLE ?"})    # SI VOUS NE DÉPENDIEZ PAS / DU BOUCHE À OREILLE ?
B.word_of_mouth(c, c.cam, t(13) - 0.05, f2t(166), y=975)
B.red_slash(c, c.cam, t(16) + 0.08, f2t(166), cy=950, w=520)   # … barré : ne plus en dépendre
c.punch(t(16), 1.07, sfx=False)

# ───────────── 0:05.5 LE PROBLÈME — on dépend du bouche-à-oreille et on subit les creux : le téléphone ne sonne pas
# (prise refaite : la précédente, « …du bâtiment subissent le bouche-à-oreille », est suivie d'un « Non » de l'équipe)
c.flash(f2t(166), 0.5, 0.28); c.sfx("whoosh", f2t(166), -2); c.sfx("shutter", f2t(166) + 0.01)
c.emph(19, 24, layout=[("s", 19, 19), ("b", 20, 23), ("s", 24, 24)], size=84, y=1245, until=f2t(222))   # AUJOURD'HUI / LA PLUPART DES ENTREPRISES / DÉPENDENT
with c.card(222, 290) as k:   # déborde de 8 images sur la phrase suivante : « LES CREUX » reste lisible
    k.emph(25, 32, layout=[("s", 25, 25), ("b", 26, 28), ("s", 29, 30), ("b", 31, 32)], size=118, y=360, until=k.t1)
    #                                                           DU / BOUCHE À OREILLE / ET SUBISSENT / LES CREUX
    B.phone_notifs(c, k, k.t0 + 0.06, [(t(26) - 0.05, "Aucune nouvelle demande", "En attente du bouche-à-oreille…")], top=700, h=860)
c.sfx("riser_short", f2t(222) - 0.02); c.sfx("whoosh", f2t(222)); c.sfx("shutter", f2t(222) + 0.01); c.sfx("bass", f2t(222), -4)
c.sfx("whoosh", f2t(290))

# ───────────── 0:09.4 LE SYSTÈME — puis plan de coupe : le chantier qu'il a généré
c.emph(33, 42, layout=[("s", 33, 34), ("b", 35, 37), ("s", 38, 42)], size=100, underline=True, y=1250)
#                                                               ON INSTALLE / LE MÊME SYSTÈME / QUI A PERMIS DE GÉNÉRER
B.icon(c, c.cam, "wrench", 540, 965, 150, t(34) - 0.05, f2t(313), draw=True, hard_out=True, sfx=("write", -2))
c.punch(t(37), 1.08, sfx=False); c.sfx("bass", t(37), -1)
c.flash(f2t(313), 0.5, 0.28); c.sfx("whoosh", f2t(313), -3); c.sfx("shutter", f2t(313) + 0.01)   # plan de coupe du chantier
c.emph(43, 47, layout=[("b", 43, 44), ("s", 45, 47)], size=118, small=52, y=1250)       # CE CHANTIER / DANS VOTRE ENTREPRISE
B.stamp(c, c.cam, t(44) + 0.12, f2t(388), "Chantier généré", cy=700)

# ───────────── 0:12.9 LE RÉSULTAT — T&T Construction : logo, liste, puis les 400 €
c.flash(f2t(388), 0.5, 0.28); c.sfx("whoosh", f2t(388), -2); c.sfx("shutter", f2t(388) + 0.01)
c.emph(48, 49, big=48, size=120, underline=True, y=1235)      # LE RÉSULTAT
c.sfx("bass", t(48), -2)
c.cam.hide_captions(t(50), f2t(440))
B.logo_pop(c, c.cam, "assets/tt-construction.png", t(50) - 0.1, f2t(440), y=1150, width=250, ratio=1.182, hard_out=True)
c.sfx("cutzoom", f2t(414)); c.punch(t(51), 1.06, sfx=False)
with c.card(440, 622) as k:                                   # la carte reste jusqu'à juste avant « 400 »
    B.logo_pop(c, k, "assets/tt-construction-t.png", k.t0 + 0.05, k.t1, y=335, width=190, ratio=1.182, hard_out=True, sfx=None)
    B.bullet_list(c, k, header=(53, 56, 560),                                        # ON A PU GÉNÉRER
                  items=[(57, 61, 715, [59]),                                        # 8 DEMANDES DE / RÉNOVATION COMPLÈTE
                         (63, 69, 910, [65, 67]),                                    # 5 DEMANDES DE / CONSTRUCTION DE / MAISON NEUVE
                         (70, 75, 1115, [73])])                                      # EN MOINS D'UN MOIS / DE CAMPAGNE
c.sfx("riser_short", f2t(440) - 0.02); c.sfx("whoosh", f2t(440)); c.sfx("shutter", f2t(440) + 0.01); c.sfx("bass", f2t(440), -4)
c.sfx("notif", t(57), -3); c.sfx("notif", t(63), -3)
c.sfx("whoosh", f2t(622), -2)
c.emph(76, 83, layout=[("s", 76, 77), ("b", 78, 79), ("s", 80, 83)], size=118, small=44, underline=True, y=1265,
       until=f2t(692), count={78: (0, 400, 0.45)})            # POUR SEULEMENT / 400 EUROS / DE BUDGET PUBLICITAIRE INVESTI
c.sfx("riser", t(78)); c.sfx("impact", t(78), -3); c.sfx("money", t(79)); c.sfx("money", t(79) + 0.35, -4)
c.punch(t(78), 1.10, sfx=False); B.shake(c, t(78), 14); c.flash(t(78), 0.3, 0.22)
B.money_rain(c, c.cam, t(78) + 0.05, f2t(692), n=14, seed=13)
for j in range(8): c.sfx("tick", t(78) + 0.45 * (j / 8) ** 1.6, -j * 0.6)

# ───────────── 0:23 NEW HOME — plus d'un million d'euros de projets générés
c.sfx("cutzoom", f2t(692))
c.emph(84, 94, layout=[("s", 84, 87), ("b", 88, 90), ("b", 91, 91), ("s", 92, 94)], size=110, y=1275)   # ET CHEZ NEW HOME / PLUS D'UN MILLION / D'EUROS / DE PROJETS GÉNÉRÉS
B.icon(c, c.cam, "trend", 540, 945, 180, t(90) - 0.05, f2t(773), draw=True, hard_out=True, sfx=("swoosh", -1))
c.punch(t(90), 1.09, sfx=False); c.sfx("impact", t(90), -4); c.sfx("money", t(91), -1); B.shake(c, t(90), 10)

# ───────────── 0:25.7 APPEL À L'ACTION
c.sfx("cutzoom", f2t(773))
c.cam.hide_captions(f2t(773), f2t(815))
B.cta_button(c, t(95), t(98) + 0.1, f2t(815))
c.sfx("cutzoom", f2t(815))
c.emph(100, 105, layout=[("s", 100, 103), ("b", 104, 105)], size=124, underline=True, y=1255, until=c.dur)   # ET ON REGARDE ENSEMBLE / VOTRE CAS
B.icon(c, c.cam, "search", 540, 965, 150, t(102), c.dur, sfx=("pop", -1))
c.punch(t(104), 1.07)

# ───────────── couche de bruitages discrets
for i in (0, 6, 15, 20, 26, 33, 41, 46, 86, 102): c.sfx("swoosh", t(i) + 0.03, -3)     # chaque gros mot en italique
c.sfx("pop", t(95) - 0.05, -2); c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « 400 euros »)
c.cam_moves(intro=1.2)
DROP = t(78)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(t(105) + 0.3, c.dur, 3)]
# Musiques discrètes (≥ 16,5 dB sous la voix en puissance moyenne, pics ≥ 12,5 dB dessous), piano / cordes ; la rythmique entre pile sur « 400 euros »
VERSIONS = {
    "A_factcheckers": dict(track=M("ES_Fact Checkers (Instrumental Version) - Xavy Rusan.mp3"), start=116.40 - DROP, under_voice_db=13.0, boost=END),
    "B_depthcharge": dict(track=M("ES_Depth Charge (Instrumental Version) - Egaoya.mp3"), start=32.40 - DROP, under_voice_db=12.0, boost=END),
    "C_milestones": dict(track=M("ES_Milestones - Timothy Infinite.mp3"), start=120.00 - DROP, under_voice_db=12.0, boost=END),
}
c.music = VERSIONS["A_factcheckers"]
c.build()
c.mix_versions(VERSIONS)
