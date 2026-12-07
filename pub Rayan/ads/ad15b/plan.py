#!/usr/bin/env python3
"""Pub 15 (et 15 B, même fichier) — script 1 du 06/11 : « 342 000 € de projets apportés… chez Signé, c'est le standard qu'on se fixe »
   -> fondation de Signé -> « Signé rouvre ses portes » -> conditions (100 000 € minimum, équipes, expertise) -> bouton, formulaire, appel.
   Fil rouge : le VRAI devis en ouverture (plan d'origine : la caméra part du devis — recadré sur le total — puis pivote vers Rayan),
   compteur à rouleaux, sceau « standard », pancarte FERMÉ -> OUVERT, liste des conditions cochées, appel entrant de Rayan.
   t(i) = début du mot i ; j(k) = mot k du CORPS (« Quand » = 0 : l'accroche de 15 B a un mot de moins) ; f2t(n) = image n (identité)."""
import os, sys, shutil, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__))) if len(sys.argv) < 2 else sys.argv[1]
c = Comp(AD)
t, te = c.t, c.te
c.sfx_duck_db = 4
shutil.copyfile(f"{ROOT}/kit/img/signe-white.png", f"{AD}/assets/signe-white.png")
E = json.load(open(f"{AD}/edl.json"))
W = [w["w"] for w in c.words]
H = W.index("Quand"); j = lambda k: t(H + k); J = lambda k: H + k
SHOT = [s["f"] for s in E["shots"]]
FW = f2t(SHOT[0][1])                                           # fin du plan d'origine (devis + panoramique)
cut = lambda k: f2t(SHOT[k][0])                                # début du plan k
shot_at = lambda tt: next(k for k, (a, b) in enumerate(SHOT) if a <= round(tt * 30) < b)

# ───────────── 0:00 ACCROCHE — le devis réel, le montant qui défile, puis la caméra pivote vers Rayan
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
SCR = c.uid("scr")                                             # voile sombre derrière le texte tant qu'on est sur le papier blanc
c.add(f'<div id="{SCR}" style="position:absolute;left:0;top:250px;width:1080px;height:760px;z-index:19;opacity:0;'
      f'background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.62) 22%,rgba(0,0,0,.62) 78%,rgba(0,0,0,0))"></div>',
      f'tl.fromTo("#{SCR}",{{opacity:0}},{{opacity:1,duration:0.25}},0.02);tl.to("#{SCR}",{{opacity:0,duration:0.25}},{FW - 0.3:.3f});')
k_app = W.index("apportés"); k_chez = W.index("chez"); k_std = W.index("standard"); k_et = W.index("Et"); k_gar = W.index("garantir")
c.cam.hide_captions(0, t(k_app + 1) - 0.06)                    # le compteur tient lieu de sous-titre : 342 000 € / DE PROJETS APPORTÉS
B.rolling_number(c, c.cam, max(t(0) - 0.06, 0.05), 0.95, max(t(k_app + 1) - 0.06, t(k_app + 3) - 0.04), "342 000 €", y=500, size=150,
                 sub=" ".join(W[2:k_app + 1]), sub_t=t(2) - 0.04)
c.punch(t(0) + 0.95, 1.05, sfx=False); B.shake(c, t(0) + 0.95, 9)
k_s = k_app + 1                                                # EN SEULEMENT UNE SEMAINE (15) / APRÈS SEULEMENT DEUX SEMAINES (15 B)
y2 = 830 if t(k_chez) < FW else 1150                          # sous le compteur, au-dessus du total du devis
c.emph(k_s, k_chez - 1, layout=[("s", k_s, k_s + 1), ("b", k_s + 2, k_chez - 1)], size=120, small=50, y=y2)
ND = 7 if "une" in W[k_s:k_chez] else 14
def fin_jours(t0, base, n):        # fin du calendrier telle qu'aucune case n'ait deux animations qui se touchent à l'arrondi (lint hyperframes)
    for q in range(80):
        tf = base + 0.45 + 0.001 * q; st = (tf - t0 - 0.15) / n
        if all(float(f"{t0 + 0.15 + i * st:.3f}") + 0.08 <= float(f"{t0 + 0.15 + i * st + 0.08:.3f}") for i in range(n)): return tf
    return base + 0.45
B.day_strip(c, c.cam, t(k_s + 2) - 0.05, fin_jours(t(k_s + 2) - 0.05, t(k_chez - 1), ND), FW, n=ND, y=690, size=54 if ND == 7 else 48, per_row=ND)   # une ligne, entre le compteur et la phrase
CHEZ_EN_BAS = t(k_chez) > FW - 0.3                             # « chez Signé » dit après le panoramique : il rejoint la page du bas
if not CHEZ_EN_BAS: c.norm(k_chez, k_chez + 1, y=640)           # CHEZ SIGNÉ,  (15 B : encore sur le devis)
c.sfx("whoosh", FW - 0.45, -2); c.sfx("cutzoom", FW)
# « (chez Signé,) c'est le standard qu'on se fixe » : le sceau tombe sur le mot
if CHEZ_EN_BAS:                                                # pub 15 : face caméra, le sceau à droite du visage
    c.emph(k_chez, k_et - 1, layout=[("s", k_chez, k_std - 1), ("b", k_std, k_std), ("s", k_std + 1, k_et - 1)], size=128, small=48, y=1140)
    B.seal_badge(c, c.cam, t(k_std) + 0.05, cut(shot_at(t(k_et))), text="STANDARD", sub="qu'on se fixe", cx=880, cy=640, size=210, fs=26)
else:                                                          # 15 B (0014) : il lit son téléphone, regard baissé -> carte plein écran
    F0, F1 = SHOT[1]
    with c.card(F0, F1) as k:
        k.emph(k_std - 2, k_et - 1, layout=[("s", k_std - 2, k_std - 1), ("b", k_std, k_std), ("s", k_std + 1, k_et - 1)], size=130, small=50, y=430)
        B.seal_badge(c, k, t(k_std) + 0.05, k.t1, text="STANDARD", sub="qu'on se fixe", cx=540, cy=930, size=300, fs=38)
    c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("bass", f2t(F0), -4); c.sfx("whoosh", f2t(F1), -2)
# « Et voici exactement comment est-ce qu'on peut garantir ce genre de résultat »
c.sfx("cutzoom", t(k_et) - 0.03)
c.emph(k_et, k_gar + 4, layout=[("s", k_et, k_gar - 2), ("b", k_gar - 1, k_gar), ("s", k_gar + 1, k_gar + 4)], size=118, small=46, y=1135)
B.icon(c, c.cam, "shield", 885, 640, 150, t(k_gar) - 0.08, f2t(SHOT[shot_at(t(k_gar))][1]), draw=True, sfx=("write", -2), sw=1.9)
c.punch(t(k_gar), 1.06)

# ───────────── « Quand j'ai fondé Signé, mon objectif c'était de ramener des prospects à mes clients »
c.flash(j(0) - 0.04, 0.45, 0.26); c.sfx("whoosh", j(0) - 0.04, -2); c.sfx("shutter", j(0) - 0.03)
c.emph(J(0), J(3), layout=[("s", J(0), J(2)), ("b", J(3), J(3))], size=104, y=1170)          # QUAND J'AI FONDÉ / SIGNÉ,
B.logo_pop(c, c.cam, "assets/signe-white.png", j(3) - 0.06, j(6) - 0.03, y=640, width=220, ratio=0.707, hard_out=True, cx=880)
c.sfx("cutzoom", j(6) - 0.03)
c.emph(J(4), J(13), layout=[("s", J(4), J(8)), ("b", J(9), J(10)), ("s", J(11), J(13))], size=116, small=46, y=1135)   # MON OBJECTIF… / DES PROSPECTS / À MES CLIENTS
for q in range(3): B.icon(c, c.cam, "person", 885, 500 + 150 * q, 120, j(10) - 0.05 + 0.12 * q, j(14) - 0.03, hard_out=True, sfx=("pop", -2 - q))

# ───────────── « Mais au bout de quelques mois, je me suis rendu compte que c'était pas suffisant »
c.sfx("cutzoom", j(14) - 0.03)
c.emph(J(14), J(19), layout=[("s", J(14), J(17)), ("b", J(18), J(19))], size=118, y=1160)      # MAIS AU BOUT DE / QUELQUES MOIS,
B.icon(c, c.cam, "calendar", 885, 640, 150, j(17) - 0.05, j(20) - 0.03, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
c.emph(J(20), J(28), layout=[("s", J(20), J(25)), ("b", J(26), J(28))], size=118, y=1170)      # JE ME SUIS RENDU COMPTE QUE / C'ÉTAIT PAS SUFFISANT
B.cross_badge(c, c.cam, j(20) + 0.05, j(27), j(29) - 0.03, "Des prospects", cy=985, icon_name="users")
B.shake(c, j(27) + 0.05, 10); c.punch(j(26), 1.06, sfx=False)

# ───────────── « Il fallait ramener de vraies consultations et surtout de gros projets… »
F0, F1 = SHOT[shot_at(j(29))]                                  # la carte couvre toute la phrase (pas de plan de 0,5 s juste avant elle)
with c.card(F0, F1) as k:
    k.emph(J(29), J(39), layout=[("s", J(29), J(32)), ("b", J(33), J(34)), ("s", J(35), J(37)), ("b", J(38), J(39))], size=100, small=46, y=430)
    B.chips(c, k, [(j(33) - 0.05, "calendar", "Vraies consultations"), (j(38) - 0.05, "building", "Gros projets")], k.t1, y=980)
    B.icon(c, k, "check", 540, 1150, 90, j(38) + 0.2, k.t1, color="#34C759", sfx=("check", -3), sw=3)
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)
# « …comme on l'a fait pour tous nos partenaires » : la vraie liste des demandes
c.emph(J(40), J(47), layout=[("s", J(40), J(44)), ("b", J(45), J(47))], size=110, y=1150)      # COMME ON L'A FAIT POUR / TOUS NOS PARTENAIRES
B.focus_frame(c, c.cam, f2t(F1) + 0.05, j(48) - 0.03, x=110, y=300, w=860, h=700, label="Demandes reçues")

# ───────────── « Alors mes amis du BTP, je vous annonce que Signé rouvre ses portes pour accompagner de nouveaux membres »
c.flash(j(48) - 0.04, 0.4, 0.24); c.sfx("whoosh", j(48) - 0.04, -2)
c.emph(J(48), J(52), layout=[("s", J(48), J(50)), ("b", J(51), J(52))], size=124, y=1150)      # ALORS MES AMIS / DU BTP,
B.icon(c, c.cam, "helmet", 885, 640, 150, j(49) - 0.05, j(53) - 0.03, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
F0, F1 = SHOT[shot_at(j(53))]
with c.card(F0, F1) as k:
    k.emph(J(53), J(65), layout=[("s", J(53), J(56)), ("b", J(57), J(58)), ("b", J(59), J(60)), ("s", J(61), J(65))], size=100, small=42, y=440)  # … / SIGNÉ ROUVRE / SES PORTES / POUR ACCOMPAGNER DE NOUVEAUX MEMBRES
    B.open_sign(c, k, k.t0 + 0.1, j(58) + 0.05, k.t1, cy=930, w=520)
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)

# ───────────── « Mais attention, c'est uniquement si vous cherchez à réaliser des projets de minimum 100 000 euros »
c.emph(J(66), J(67), layout=[("s", J(66), J(66)), ("b", J(67), J(67))], size=128, y=1150)      # MAIS / ATTENTION,
B.icon(c, c.cam, "warning", 885, 640, 150, j(66), j(71), color="#FFC83D", sfx=("hit", -2), sw=2.2, hard_out=True)
B.shake(c, j(67), 9); c.punch(j(67), 1.06, sfx=False)
c.emph(J(68), J(80), layout=[("s", J(68), J(71)), ("s", J(72), J(77)), ("b", J(78), J(80))], size=112, small=44, y=1120, underline=True, start=j(68) + 0.15)  # … / MINIMUM 100 000 EUROS

# ───────────── « que vous avez les équipes nécessaires… et un minimum d'expertise commerciale » : la liste des conditions
F0, F1 = SHOT[shot_at(j(81))]
with c.card(F0, F1) as k:
    B.criteria(c, k, [(k.t0 + 0.08, k.t0 + 0.32, "Projets de 100 000 € minimum", "building"),
                      (j(84) - 0.12, j(92) + 0.05, "Des équipes pour les réaliser", "users"),
                      (j(101) - 0.12, j(104) + 0.1, "Un minimum d'expertise commerciale", "chart")], k.t1, title="Uniquement si", y=430)
    k.norm(J(81), J(86), y=1185, size=44, width=920)            # QUE VOUS AVEZ LES ÉQUIPES NÉCESSAIRES
    k.norm(J(87), J(97), y=1185, size=44, width=920)            # POUR RÉALISER ET POUR MENER À BIEN CE GENRE DE PROJET
    k.norm(J(98), J(105), y=1185, size=44, width=920)           # ET QUE VOUS AVEZ UN MINIMUM D'EXPERTISE COMMERCIALE
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)

# ───────────── APPEL À L'ACTION (face caméra) : bouton, formulaire, puis Rayan qui appelle
c.emph(J(106), J(112), layout=[("s", J(106), J(109)), ("b", J(110), J(112))], size=120, y=1150)   # DONC SI VOUS ÊTES / DANS CE CAS,
c.sfx("cutzoom", j(113) - 0.03)
c.cam.hide_captions(j(113) - 0.06, j(125) + 0.35)              # le bouton puis le formulaire tiennent lieu de sous-titre
B.cta_button(c, j(113) - 0.04, j(118) + 0.1, j(121) - 0.05, y=1150)
B.lead_form(c, j(121) - 0.05, j(121) + 0.15, j(124), c.dur, y=1090, w=560, fields=(("Nom", "Votre nom"), ("Téléphone", "06 •• •• •• ••")), out=j(125) + 0.35)
B.incoming_call(c, j(125) - 0.04, c.dur, y=300)
c.sfx("cutzoom", j(125) - 0.03)
c.emph(J(125), J(128), layout=[("s", J(125), J(127)), ("b", J(128), J(128))], size=104, y=1150)   # JE VOUS APPELLERAI / PERSONNELLEMENT
c.emph(J(129), J(142), layout=[("s", J(129), J(134)), ("s", J(135), J(139)), ("b", J(140), J(142))], size=108, small=44, y=1135, until=c.dur)  # … / TRÈS BEAUX PROJETS
c.punch(j(140), 1.05)

# ───────────── couche de bruitages discrets
for i in (J(29), J(66) - 0, J(106)): c.sfx("textpop", t(i))
for i in (k_s + 2, k_std, J(3), J(9), J(18), J(26), J(51), J(67), J(78), J(110), J(128), J(140)): c.sfx("swoosh", t(i) + 0.03, -3)
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « Signé ROUVRE ses portes »)
c.cam_moves(intro=1.2)
DROP = j(58)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(W) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())   # VERSIONS, réglées avec kit/music_fit.py
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
