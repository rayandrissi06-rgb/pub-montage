#!/usr/bin/env python3
"""Pub 19 — WEBINAIRE, script 2 « La seule fois » (rush 0034, villa de nuit). Même écriture que la 18 (FACE / PARTAGÉ / CARTE), animations
   variées : date du live puis agences fâchées, prix qui monte au-dessus de la tête, prix -> GRATUIT, lecteur qui s'arrête au moment
   intéressant, le système en 5 étapes, recherche « 0 résultat », vendre du rêve barré, balance pour / contre, clients en citation,
   10 places (11 et 50 barrés) remplies une par une, une seule session, carte de candidature, « c'est fermé » en rouge."""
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
RED, GREEN = WB.RED, WB.GREEN
def couleur(layer, i, col): (layer.add if hasattr(layer, "extra_html") else c.add)("", f'tl.set(\'[id$="w{i}"]\',{{color:"{col}"}},0);')   # un mot coloré

# ════════ 0:00 FACE — « Artisans, patrons du BTP, écoutez-moi. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 3, layout=[("s", 0, 1), ("b", 2, 3)], size=150, small=60, y=CAP)                       # ARTISANS, PATRONS / DU BTP,
c.emph(4, 4, layout=[("b", 4, 4)], size=150, y=CAP)                                              # ÉCOUTEZ-MOI.
c.punch(t(4), 1.08); B.shake(c, t(4) + 0.08, 9); c.sfx("bass", t(4), -5)
# ════════ FACE — « Moi, c'est Rayan, dirigeant de l'agence Signé. »
c.sfx("cutzoom", deb(5))
c.emph(5, 7, layout=[("s", 5, 6), ("b", 7, 7)], size=130, small=52, y=CAP)                       # MOI, C'EST / RAYAN,
c.emph(8, 11, layout=[("s", 8, 10), ("b", 11, 11)], size=130, small=50, y=CAP)                  # DIRIGEANT DE L'AGENCE / SIGNÉ.
WB.name_tag(c, c.cam, t(6), fin(11) - 0.05, name="Rayan", role="Dirigeant de l'agence Signé", y=330)

# ════════ PARTAGÉ — « Ce que je fais samedi, je ne le ferai qu'une seule fois. Et ça va m'attirer des ennemis. »
with c.split(deb(12), fin(29)) as k:
    k.emph(12, 16, layout=[("s", 12, 15), ("b", 16, 16)], size=110, small=48, y=SY)             # CE QUE JE FAIS / SAMEDI,
    k.emph(17, 23, layout=[("s", 17, 20), ("b", 21, 23)], size=100, small=48, y=SY)             # JE NE LE FERAI / QU'UNE SEULE FOIS.
    k.emph(24, 29, layout=[("s", 24, 27), ("b", 28, 29)], size=104, small=48, y=SY)             # ET ÇA VA M'ATTIRER / DES ENNEMIS.
    WB.date_card(c, k, deb(12) + 0.05, t(24) - 0.06, cy=505, day="SAMEDI", hour="18H", t_hour=t(16) + 0.1)
    WB.angry_row(c, k, t(24), fin(29), n=3, cy=500, label="")

# ════════ FACE — « Mon système de génération de chantier pour le BTP, je le vends à partir de 3 000 euros. »
c.sfx("cutzoom", deb(30))
c.emph(30, 35, layout=[("s", 30, 33), ("b", 34, 35)], size=110, small=46, y=CAP)                 # MON SYSTÈME DE GÉNÉRATION / DE CHANTIER
c.emph(36, 46, layout=[("s", 36, 41), ("s", 42, 44), ("b", 45, 46)], size=120, small=46, y=CAP - 15)   # POUR LE BTP, JE LE VENDS / À PARTIR DE / 3 000 EUROS.
B.rolling_number(c, c.cam, t(43), 0.6, fin(46), text="3 000 €", y=385, size=118)

# ════════ PARTAGÉ — « Et samedi à 18h, je le donne gratuitement, en entier. » « Pas un extrait, pas un direct qui s'arrête au moment
#          où ça devient intéressant. »
with c.split(deb(47), fin(70)) as k:
    k.emph(47, 50, layout=[("s", 47, 49), ("b", 50, 50)], size=110, small=48, y=SY)             # ET SAMEDI À / 18H,
    k.emph(51, 54, layout=[("s", 51, 53), ("b", 54, 54)], size=110, small=48, y=SY)             # JE LE DONNE / GRATUITEMENT,
    couleur(k, 54, GREEN)
    k.emph(55, 56, layout=[("b", 55, 56)], size=120, y=SY)                                      # EN ENTIER.
    k.emph(57, 62, layout=[("s", 57, 61), ("b", 62, 62)], size=110, small=48, y=SY)             # PAS UN EXTRAIT, PAS UN / DIRECT
    k.emph(63, 70, layout=[("s", 63, 66), ("s", 67, 69), ("b", 70, 70)], size=100, small=44, y=SY - 10)   # … / INTÉRESSANT.
    WB.date_card(c, k, deb(47) + 0.05, t(51) - 0.05, cy=505, day="SAMEDI", hour="18H", t_hour=t(50) - 0.05)
    WB.price_free(c, k, t(51), t(53) + 0.05, t(54) - 0.02, t(57) - 0.06, cy=470)
    WB.video_cut(c, k, t(57), t(66) - 0.05, t(69) - 0.02, fin(70), cy=480, w=780)

# ════════ CARTE — « Le système complet : la pub, le tunnel, le tri des demandes, le suivi et le devis. »
with c.card(BND[_k(71)], BND[_k(86) + 1]) as k:
    k.emph(71, 73, layout=[("s", 71, 72), ("b", 73, 73)], size=96, small=46, y=1140)            # LE SYSTÈME / COMPLET,
    k.emph(74, 77, layout=[("b", 74, 77)], size=90, y=1140)                                     # LA PUB, LE TUNNEL,
    k.emph(78, 81, layout=[("b", 78, 81)], size=90, y=1140)                                     # LE TRI DES DEMANDES,
    k.emph(82, 86, layout=[("b", 82, 86)], size=90, y=1140)                                     # LE SUIVI ET LE DEVIS.
    WB.steps(c, k, [(t(74) + 0.05, "megaphone", "La pub"), (t(76) + 0.05, "filter", "Le tunnel"), (t(79) + 0.05, "clipboard", "Le tri des demandes"),
                    (t(83) + 0.05, "phone", "Le suivi"), (t(86) + 0.02, "pen", "Le devis")],
             k.t1, x=150, y0=440, gap=118, w=800, title="LE SYSTÈME COMPLET", t_title=k.t0 + 0.12)
c.sfx("riser_short", f2t(BND[_k(71)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(71)])); c.sfx("bass", f2t(BND[_k(71)]), -4)

# ════════ FACE — « Tout ce qui fait qu'une entreprise peut signer trois chantiers par mois. »
c.sfx("whoosh", deb(87), -2)
c.emph(87, 92, layout=[("s", 87, 92)], size=80, small=54, y=CAP)                                 # TOUT CE QUI FAIT QU'UNE ENTREPRISE
c.emph(93, 98, layout=[("s", 93, 94), ("b", 95, 96), ("s", 97, 98)], size=130, small=50, y=CAP)  # PEUT SIGNER / TROIS CHANTIERS / PAR MOIS.
B.big_counter(c, c.cam, t(95) - 0.05, 0.35, 3, y=380, size=160, prefix="", suffix="", t1=fin(98))
c.punch(t(95), 1.05)

# ════════ PARTAGÉ — « Et je n'ai jamais vu quelqu'un faire ça dans le monde francophone. »
with c.split(deb(99), fin(110)) as k:
    k.emph(99, 103, layout=[("s", 99, 101), ("b", 102, 103)], size=110, small=48, y=SY)        # ET JE N'AI / JAMAIS VU
    k.emph(104, 110, layout=[("s", 104, 107), ("b", 108, 110)], size=100, small=48, y=SY)      # QUELQU'UN FAIRE ÇA DANS / LE MONDE FRANCOPHONE.
    B.search_bar(c, k, deb(99) + 0.05, deb(99) + 0.3, 1.3, fin(110), "système complet gratuit BTP", y=440, w=860)
    WB.pill(c, k, t(103), fin(110), "0 résultat", y=590, icon_name="x")

# ════════ FACE — « Et je sais pourquoi : parce que ça met toute la profession face à ses pratiques. »
c.sfx("cutzoom", deb(111))
c.emph(111, 114, layout=[("s", 111, 114)], size=80, small=58, y=CAP)                             # ET JE SAIS POURQUOI :
c.emph(115, 121, layout=[("s", 115, 118), ("b", 119, 121)], size=110, small=50, y=CAP)          # PARCE QUE ÇA MET / TOUTE LA PROFESSION
c.emph(122, 125, layout=[("s", 122, 123), ("b", 124, 125)], size=120, small=52, y=CAP)          # FACE À / SES PRATIQUES.
c.punch(t(121), 1.05)
B.icon(c, c.cam, "eye", 885, 630, 140, t(121) - 0.05, fin(125), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ FACE — « Quand tu montres comment ça marche vraiment, tu ne peux plus vendre du rêve. »
c.sfx("cutzoom", deb(126))
c.emph(126, 132, layout=[("s", 126, 129), ("b", 130, 132)], size=110, small=50, y=CAP)          # QUAND TU MONTRES COMMENT / ÇA MARCHE VRAIMENT,
c.emph(133, 139, layout=[("s", 133, 136), ("b", 137, 139)], size=120, small=50, y=CAP)          # TU NE PEUX PLUS / VENDRE DU RÊVE.
B.cross_badge(c, c.cam, t(137) - 0.05, t(139) + 0.1, fin(139), "Du rêve", cy=960, icon_name="moon")

# ════════ PARTAGÉ — « Donc oui, je m'attire des ennemis. J'ai pesé le pour et le contre. Mais je vais le faire quand même. »
with c.split(deb(140), fin(159)) as k:
    k.emph(140, 145, layout=[("s", 140, 142), ("b", 143, 145)], size=100, small=48, y=SY)     # DONC OUI, JE / M'ATTIRE DES ENNEMIS,
    k.emph(146, 152, layout=[("s", 146, 148), ("b", 149, 152)], size=100, small=48, y=SY)     # J'AI PESÉ / LE POUR ET LE CONTRE,
    k.emph(153, 159, layout=[("s", 153, 156), ("b", 157, 159)], size=110, small=48, y=SY)     # MAIS JE VAIS LE / FAIRE QUAND MÊME.
    WB.balance(c, k, deb(140) + 0.1, t(153) + 0.05, fin(159), cy=480)

# ════════ FACE — « Mes clients seront présents, les entreprises de rénovation et de construction neuve. Ils diront ce que le système
#          leur a vraiment apporté. »
c.sfx("cutzoom", deb(160))
c.emph(160, 163, layout=[("s", 160, 161), ("b", 162, 163)], size=110, small=52, y=CAP)          # MES CLIENTS / SERONT PRÉSENTS,
c.emph(164, 171, layout=[("s", 164, 166), ("b", 167, 167), ("s", 168, 171)], size=110, small=46, y=CAP - 15)   # … / RÉNOVATION / ET DE CONSTRUCTION NEUVE.
WB.tags(c, c.cam, [(t(161), "users", "Mes clients"), (t(167), "wrench", "Rénovation"), (t(170), "house", "Construction neuve")], fin(171) - 0.02, y=385)
c.sfx("cutzoom", deb(172))
c.emph(172, 181, layout=[("s", 172, 176), ("s", 177, 179), ("b", 180, 181)], size=110, small=48, y=CAP - 15)   # … / VRAIMENT APPORTÉ.
B.quote_tag(c, c.cam, t(172), fin(181), "MES CLIENTS", sub="EN DIRECT", y=390)

# ════════ PARTAGÉ — « Et je limite à 10 entreprises. Pas 11, pas 50 : 10. Pourquoi ? Parce que je veux répondre à chacun en direct et
#          regarder leur situation une par une. »  (les 10 places se cochent une par une)
with c.split(deb(182), fin(209)) as k:
    k.emph(182, 187, layout=[("s", 182, 185), ("b", 186, 187)], size=110, small=48, y=SY, count={186: (0, 10, 0.4)})   # ET JE LIMITE À / 10 ENTREPRISES,
    k.emph(188, 192, layout=[("s", 188, 191), ("b", 192, 192)], size=150, small=56, y=SY - 10,
           strike={189: t(189) + 0.12, 191: t(191) + 0.12})                                     # PAS 11, PAS 50, (barrés) / 10.
    k.emph(193, 193, layout=[("b", 193, 193)], size=120, y=SY)                                   # POURQUOI ?
    k.emph(194, 202, layout=[("s", 194, 198), ("b", 199, 202)], size=100, small=46, y=SY)      # PARCE QUE JE VEUX RÉPONDRE / À CHACUN EN DIRECT
    k.emph(203, 209, layout=[("s", 203, 206), ("b", 207, 209)], size=110, small=46, y=SY)      # ET REGARDER LEUR SITUATION / UNE PAR UNE.
    WB.seat_grid(c, k, t(186) - 0.05, fin(209), n=10, cols=5, cy=490, size=110, gap=18, extra=(t(189), "11"),
                 taken_t=t(204), taken_step=max(0.06, (t(209) + 0.2 - t(204)) / 10), taken_n=10)

# ════════ FACE — « C'est gratuit aujourd'hui, c'est la première fois, et c'est la dernière. »
c.sfx("cutzoom", deb(210))
c.emph(210, 212, layout=[("s", 210, 210), ("b", 211, 212)], size=130, small=56, y=CAP)          # C'EST / GRATUIT AUJOURD'HUI,
couleur(c.cam, 211, GREEN)
c.punch(t(211), 1.06, sfx=False); c.sfx("money", t(211) + 0.05, -3); B.shake(c, t(211) + 0.08, 8)
c.emph(213, 220, layout=[("s", 213, 216), ("s", 217, 219), ("b", 220, 220)], size=140, small=50, y=CAP - 10)   # … / DERNIÈRE.
c.sfx("hit", t(220), -4)

# ════════ PARTAGÉ — « Pas de deuxième session, pas de rediffusion. Donc si tu as une entreprise dans le BTP bien établie, avec de bons
#          avis, candidate dès maintenant. »
with c.split(deb(221), fin(245)) as k:
    k.emph(221, 224, layout=[("s", 221, 222), ("b", 223, 224)], size=104, small=48, y=SY)     # PAS DE / DEUXIÈME SESSION,
    k.emph(225, 227, layout=[("s", 225, 226), ("b", 227, 227)], size=110, small=48, y=SY)     # PAS DE / REDIFFUSION.
    k.emph(228, 236, layout=[("s", 228, 233), ("b", 234, 236)], size=104, small=46, y=SY)     # DONC SI TU AS UNE ENTREPRISE / DANS LE BTP
    k.emph(237, 242, layout=[("s", 237, 240), ("b", 241, 242)], size=104, small=46, y=SY)     # BIEN ÉTABLIE, AVEC DE / BONS AVIS,
    k.emph(243, 245, layout=[("b", 243, 245)], size=90, y=SY)                                   # CANDIDATE DÈS MAINTENANT.
    WB.one_session(c, k, deb(221) + 0.05, t(228) - 0.06, rows=[(t(221) + 0.1, "2E SESSION", t(224)), (t(225), "REDIFFUSION", t(227) + 0.15)], cy=500)
    WB.apply_card(c, k, t(228), t(243) + 0.05, None, fin(245), cy=505)

# ════════ FACE — FIN : « Dès que j'ai mes 10 profils, c'est fermé. »
c.sfx("cutzoom", deb(246))
c.emph(246, 251, layout=[("s", 246, 249), ("b", 250, 251)], size=124, small=52, y=CAP)          # DÈS QUE J'AI MES / 10 PROFILS,
c.emph(252, 253, layout=[("b", 252, 253)], size=150, y=CAP, until=c.dur)                         # C'EST FERMÉ. (rouge)
couleur(c.cam, 252, RED); couleur(c.cam, 253, RED)
WB.seat_grid(c, c.cam, t(248), c.dur, n=10, cols=10, cy=395, size=74, gap=12, taken_t=t(250) - 0.1, taken_step=0.06, taken_n=10, hard_out=False)
c.punch(t(253), 1.06, sfx=False); B.shake(c, t(253) + 0.05, 10); c.sfx("stamp", t(253), -2); c.sfx("bass", t(253), -5)

# ════════ couche de bruitages discrets
for i in (3, 4, 7, 11, 16, 23, 29, 35, 46, 50, 54, 56, 62, 70, 96, 103, 110, 121, 125, 132, 139, 145, 152, 159, 163, 167, 181, 187,
          192, 202, 209, 212, 220, 224, 227, 236, 242, 245, 251):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Et samedi à 18h, je le donne gratuitement »)
c.cam_moves(intro=1.18)
DROP = t(47)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
