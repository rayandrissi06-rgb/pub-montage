#!/usr/bin/env python3
"""Pub 20 — WEBINAIRE, script 3 « Le piège à arnaque » (rush 0035, villa de nuit). Même écriture que les 18-19 (FACE / PARTAGÉ / CARTE),
   animations propres à ce script : téléphone qui ne décroche pas, semaine de chantier puis « MARKETING ? » le soir, appel « 20 chantiers
   par mois », contrat signé puis prélèvements mensuels, leads qui arrivent (6 devis / ne répond jamais), « ça demande du temps »,
   date du live + fenêtre en direct, chantier signé / vrai coût puis trois questions, AVEC ou SANS moi, confirmer ou contredire, 10 places,
   bouton « CANDIDATURE » + échéance vendredi."""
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
def couleur(layer, i, col): (layer.add if hasattr(layer, "extra_html") else c.add)("", f'tl.set(\'[id$="w{i}"]\',{{color:"{col}"}},0);')

# ════════ 0:00 FACE — « Toi qui as une entreprise dans le BTP, si on t'a déjà vendu des prospects qui ne décrochent jamais, écoute bien. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 7, layout=[("s", 0, 4), ("b", 5, 7)], size=130, small=54, y=CAP)                       # TOI QUI AS UNE ENTREPRISE / DANS LE BTP,
c.emph(8, 14, layout=[("s", 8, 12), ("b", 13, 14)], size=120, small=50, y=CAP)                  # SI ON T'A DÉJÀ VENDU / DES PROSPECTS
c.emph(15, 18, layout=[("s", 15, 16), ("b", 17, 18)], size=112, small=50, y=CAP)                # QUI NE / DÉCROCHENT JAMAIS,
B.icon(c, c.cam, "phoneup", 885, 640, 140, t(14) - 0.05, t(19) - 0.05, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.red_slash(c, c.cam, t(17) + 0.05, t(19) - 0.05, 885, 640, 190)
c.emph(19, 20, layout=[("b", 19, 20)], size=150, y=CAP)                                          # ÉCOUTE BIEN.
c.punch(t(19), 1.07); c.sfx("bass", t(19), -5)

# ════════ FACE — « Je suis Rayan, je dirige l'agence Signé, et ce que je vais faire ce samedi va énerver beaucoup de monde. »
c.sfx("cutzoom", deb(21))
c.emph(21, 23, layout=[("s", 21, 22), ("b", 23, 23)], size=130, small=52, y=CAP)                # JE SUIS / RAYAN,
c.emph(24, 27, layout=[("s", 24, 26), ("b", 27, 27)], size=130, small=50, y=CAP)                # JE DIRIGE L'AGENCE / SIGNÉ
WB.name_tag(c, c.cam, t(22), t(28) - 0.05, name="Rayan", role="Dirigeant de l'agence Signé", y=330)
c.emph(28, 35, layout=[("s", 28, 34), ("b", 35, 35)], size=120, small=46, y=CAP)                # ET CE QUE JE VAIS FAIRE CE / SAMEDI
c.emph(36, 40, layout=[("s", 36, 37), ("b", 38, 40)], size=116, small=50, y=CAP)                # VA ÉNERVER / BEAUCOUP DE MONDE.
B.live_badge(c, c.cam, t(35) - 0.05, fin(40), text="SAMEDI · EN DIRECT", y=380)
c.punch(t(37), 1.05)

# ════════ FACE — « Dans le bâtiment, tu travailles dur. »
c.sfx("cutzoom", deb(41))
c.emph(41, 46, layout=[("s", 41, 43), ("b", 44, 46)], size=124, small=52, y=CAP)                # DANS LE BÂTIMENT, / TU TRAVAILLES DUR.
B.icon(c, c.cam, "helmet", 885, 630, 140, t(43) - 0.05, fin(46), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# v2 (19/11) : plus d'écran partagé (« le truc noir qui coupe l'image en deux, ça fait bizarre ») -> Rayan en plein écran, éléments
# au-dessus de la tête / à côté du visage, et 3 cartes plein écran espacées pour les schémas.
# ════════ FACE — « Tu es sur les chantiers toute la semaine et le soir, tu n'as pas le temps de comprendre le marketing. »
c.sfx("cutzoom", deb(47))
c.emph(47, 54, layout=[("s", 47, 51), ("b", 52, 54)], size=110, small=48, y=CAP)              # TU ES SUR LES CHANTIERS / TOUTE LA SEMAINE
c.emph(55, 57, layout=[("b", 55, 57)], size=124, y=CAP)                                       # ET LE SOIR,
c.emph(58, 66, layout=[("s", 58, 63), ("b", 64, 66)], size=104, small=46, y=CAP)              # TU N'AS PAS LE TEMPS DE / COMPRENDRE LE MARKETING.
B.icon(c, c.cam, "calendar", 885, 640, 150, deb(47) + 0.05, t(55) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "moon", 885, 640, 150, t(55) - 0.04, t(58) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "clock", 885, 640, 150, t(58) - 0.04, fin(66), draw=True, color=RED, sfx=("write", -3), sw=2.0, hard_out=True)
c.punch(t(64), 1.05)

# ════════ FACE — « Alors, quand quelqu'un t'appelle en te promettant 20 chantiers par mois, tu y crois, parce que tu as besoin d'y croire. »
c.sfx("cutzoom", deb(67))
c.emph(67, 70, layout=[("s", 67, 70)], size=80, small=56, y=CAP)                                 # ALORS, QUAND QUELQU'UN T'APPELLE
c.emph(71, 77, layout=[("s", 71, 73), ("b", 74, 77)], size=112, small=50, y=CAP)                # EN TE PROMETTANT / 20 CHANTIERS PAR MOIS,
c.emph(78, 80, layout=[("b", 78, 80)], size=120, y=CAP)                                          # TU Y CROIS,
c.emph(81, 87, layout=[("s", 81, 85), ("b", 86, 87)], size=120, small=50, y=CAP)                # PARCE QUE TU AS BESOIN / D'Y CROIRE.
WB.notif_stack(c, c.cam, [(t(69) - 0.05, "Appel entrant", "« 20 chantiers par mois »", "phoneup", GREEN)], fin(87), top=330)

# ════════ FACE — « Résultat, tu signes, tu paies chaque mois, parfois des milliers d'euros. »  (contrat à côté du visage, puis les
#          prélèvements un par un au-dessus de la tête)
c.sfx("cutzoom", deb(88))
c.emph(88, 88, layout=[("b", 88, 88)], size=130, y=CAP)                                       # RÉSULTAT,
c.emph(89, 90, layout=[("s", 89, 89), ("b", 90, 90)], size=130, small=52, y=CAP)              # TU / SIGNES,
c.emph(91, 94, layout=[("s", 91, 92), ("b", 93, 94)], size=120, small=50, y=CAP)              # TU PAIES / CHAQUE MOIS
c.emph(95, 98, layout=[("s", 95, 96), ("b", 97, 98)], size=116, small=50, y=CAP)              # PARFOIS DES / MILLIERS D'EUROS.
B.contract_sign(c, c.cam, deb(88) + 0.05, t(90), t(91) - 0.05, cx=880, cy=700, w=220)
WB.notif_stack(c, c.cam, [(t(91), "Prélèvement", "Agence de leads · mensuel", "card", "#636366")], t(96) - 0.08, top=330)
WB.notif_stack(c, c.cam, [(t(96), "Prélèvement", "Agence de leads · mensuel", "card", RED)], fin(98), top=330)
c.punch(t(97), 1.05)

# ════════ CARTE — « Les leads arrivent, mais ce sont soit des personnes qui ont demandé six devis, soit ils ne répondent jamais. »
with c.card(BND[_k(99)], BND[_k(117) + 1]) as k:
    k.emph(99, 101, layout=[("b", 99, 101)], size=110, y=1150)                                 # LES LEADS ARRIVENT,
    k.emph(102, 112, layout=[("s", 102, 107), ("s", 108, 110), ("b", 111, 112)], size=110, small=44, y=1150)   # … / SIX DEVIS,
    k.emph(113, 117, layout=[("s", 113, 115), ("b", 116, 117)], size=110, small=48, y=1150)   # SOIT ILS NE / RÉPONDENT JAMAIS.
    WB.notif_stack(c, k, [(k.t0 + 0.12, "Nouveau lead", "Demande de devis", "lead", "#0A84FF"),
                          (k.t0 + 0.57, "Nouveau lead", "Demande de devis", "lead", "#0A84FF"),
                          (k.t0 + 1.02, "Nouveau lead", "Demande de devis", "lead", "#0A84FF")], k.t1, top=380, step=140)
    WB.pill(c, k, t(111), k.t1, "A demandé 6 devis", y=880, color="#FF9F0A", icon_name="doc")
    WB.pill(c, k, t(116), k.t1, "Ne répond jamais", y=975, color=RED, icon_name="phoneup")
c.sfx("riser_short", f2t(BND[_k(99)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(99)])); c.sfx("bass", f2t(BND[_k(99)]), -4)

# ════════ FACE — « Et quand tu te plains, on te dit que ça demande du temps. »
c.sfx("whoosh", deb(118), -2)
c.emph(118, 122, layout=[("s", 118, 121), ("b", 122, 122)], size=124, small=52, y=CAP)          # ET QUAND TU TE / PLAINS,
c.emph(123, 130, layout=[("s", 123, 127), ("b", 128, 130)], size=118, small=50, y=CAP)          # ON TE DIT QUE ÇA / DEMANDE DU TEMPS.
WB.notif_stack(c, c.cam, [(t(123) - 0.05, "Agence de leads", "« Ça demande du temps. »", "bubble", "#636366")], fin(130), top=330)

# ════════ FACE — « Et beaucoup d'artisans que je connais ont perdu des milliers d'euros comme ça. »
c.sfx("cutzoom", deb(131))
c.emph(131, 133, layout=[("s", 131, 132), ("b", 133, 133)], size=124, small=52, y=CAP)          # ET BEAUCOUP / D'ARTISANS
c.emph(134, 143, layout=[("s", 134, 137), ("b", 138, 138), ("s", 139, 143)], size=124, small=48, y=CAP - 15)   # … / PERDU / DES MILLIERS D'EUROS COMME ÇA.
B.icon(c, c.cam, "euro", 885, 630, 140, t(138) - 0.05, fin(143), draw=True, color=RED, sfx=("write", -3), sw=2.0, hard_out=True)
c.punch(t(138), 1.05)

# ════════ FACE — « Alors samedi à 18h, je fais ce que mon secteur redoute, je montre tout en direct. »  (le temps fort : Rayan)
c.flash(deb(144), 0.35); c.sfx("cutzoom", deb(144))
c.emph(144, 147, layout=[("s", 144, 146), ("b", 147, 147)], size=150, small=56, y=CAP)        # ALORS SAMEDI À / 18H,
c.emph(148, 154, layout=[("s", 148, 152), ("b", 153, 154)], size=116, small=48, y=CAP)        # JE FAIS CE QUE MON / SECTEUR REDOUTE,
c.emph(155, 159, layout=[("s", 155, 157), ("b", 158, 159)], size=124, small=52, y=CAP)        # JE MONTRE TOUT / EN DIRECT.
B.live_badge(c, c.cam, deb(144) + 0.05, t(155) - 0.06, text="SAMEDI · 18H", y=380)
c.punch(t(147), 1.06)
B.icon(c, c.cam, "eye", 885, 640, 150, t(155) - 0.04, fin(159), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ CARTE — « Comment on génère un vrai chantier signé, ce que ça coûte réellement, chiffre à l'appui. Et surtout, les trois
#          questions à poser avant de signer avec n'importe quelle agence, y compris la mienne. »
with c.card(BND[_k(160)], BND[_k(192) + 1]) as k:
    k.emph(160, 166, layout=[("s", 160, 162), ("b", 163, 166)], size=96, small=46, y=1150)    # COMMENT ON GÉNÈRE / UN VRAI CHANTIER SIGNÉ,
    k.emph(167, 174, layout=[("s", 167, 170), ("b", 171, 171), ("s", 172, 174)], size=104, small=46, y=1150)   # … / RÉELLEMENT, / CHIFFRE À L'APPUI.
    k.emph(175, 179, layout=[("s", 175, 177), ("b", 178, 179)], size=110, small=48, y=1150)   # ET SURTOUT, LES / TROIS QUESTIONS
    k.emph(180, 184, layout=[("b", 180, 184)], size=86, y=1150)                                 # À POSER AVANT DE SIGNER
    k.emph(185, 192, layout=[("s", 185, 188), ("b", 189, 192)], size=100, small=46, y=1150)   # AVEC N'IMPORTE QUELLE AGENCE, / Y COMPRIS LA MIENNE.
    WB.steps(c, k, [(t(160) + 0.05, "pen", "Un vrai chantier signé"), (t(167) + 0.05, "euro", "Le vrai coût, chiffres à l'appui")],
             t(175) - 0.05, x=110, y0=500, gap=150, w=860, title="EN DIRECT, SAMEDI", t_title=k.t0 + 0.15)
    WB.three_q(c, k, [t(178) - 0.05, t(181), t(184)], k.t1, cy=640, title="AVANT DE SIGNER", t_title=t(182))
c.sfx("riser_short", f2t(BND[_k(160)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(160)])); c.sfx("bass", f2t(BND[_k(160)]), -4)

# ════════ FACE — « Tu repartiras en sachant exactement ce qui marche, avec ou sans moi, c'est le but. »  (AVEC / OU / SANS MOI = sous-titre)
c.sfx("whoosh", deb(193), -2)
c.emph(193, 200, layout=[("s", 193, 196), ("b", 197, 197), ("s", 198, 200)], size=116, small=50, y=CAP - 10)   # TU REPARTIRAS EN SACHANT / EXACTEMENT / CE QUI MARCHE
c.cam.hide_captions(t(201) + 0.12, t(205) - 0.04)
B.choice_tiles(c, c.cam, t(205) - 0.04, [(t(201) + 0.12, "users", "AVEC", "MOI"), (t(203) - 0.04, "person", "SANS", "MOI")], y=1170, t_mid=t(202))   # v2 : à la place du sous-titre (le menton est vers 1010)
c.emph(205, 207, layout=[("s", 205, 206), ("b", 207, 207)], size=150, small=56, y=CAP)          # C'EST LE / BUT.
c.punch(t(207), 1.05)

# ════════ FACE — « Je me fais des ennemis, je le sais, mais je préfère ça plutôt que de voir des artisans se faire encore avoir. »
c.sfx("cutzoom", deb(208))
c.emph(208, 212, layout=[("s", 208, 211), ("b", 212, 212)], size=130, small=54, y=CAP)          # JE ME FAIS DES / ENNEMIS,
c.emph(213, 215, layout=[("b", 213, 215)], size=110, y=CAP)                                      # JE LE SAIS,
c.emph(216, 225, layout=[("s", 216, 221), ("b", 222, 225)], size=108, small=46, y=CAP)          # MAIS JE PRÉFÈRE ÇA PLUTÔT QUE / DE VOIR DES ARTISANS
c.emph(226, 229, layout=[("s", 226, 227), ("b", 228, 229)], size=124, small=52, y=CAP)          # SE FAIRE / ENCORE AVOIR.
B.icon(c, c.cam, "shield", 885, 630, 140, t(222) - 0.05, fin(229), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ CARTE 3 — « Et pour que tu me croies, mes clients seront là. Ils pourront me confirmer ou me contredire devant toi. »
with c.card(BND[_k(230)], BND[_k(248) + 1]) as k:
    k.emph(230, 235, layout=[("b", 230, 235)], size=90, y=1150)                                  # ET POUR QUE TU ME CROIES,
    k.emph(236, 239, layout=[("s", 236, 237), ("b", 238, 239)], size=116, small=50, y=1150)     # MES CLIENTS / SERONT LÀ.
    k.emph(240, 243, layout=[("s", 240, 242), ("b", 243, 243)], size=116, small=48, y=1150)     # ILS POURRONT ME / CONFIRMER
    k.emph(244, 248, layout=[("s", 244, 245), ("b", 246, 246), ("s", 247, 248)], size=110, small=46, y=1150)   # OU ME / CONTREDIRE / DEVANT TOI.
    WB.live_screen(c, k, deb(230) + 0.05, t(243) - 0.12, top=380, h=380,
                   guests=[(t(236) - 0.1, "Client", "Signé"), (t(236) + 0.12, "Client", "Signé"), (t(237), "Client", "Signé"), (t(237) + 0.2, "Client", "Signé")])
    B.choice_tiles(c, k, fin(248), [(t(243) - 0.05, "thumb", "ME", "CONFIRMER"), (t(246) - 0.05, "x", "ME", "CONTREDIRE")], y=560, h=270, t_mid=t(244))
c.sfx("riser_short", f2t(BND[_k(230)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(230)])); c.sfx("bass", f2t(BND[_k(230)]), -4)

# ════════ FACE — « C'est gratuit parce que c'est la première fois, ça ne se reproduira pas. »
c.sfx("cutzoom", deb(249))
c.emph(249, 250, layout=[("s", 249, 249), ("b", 250, 250)], size=160, small=60, y=CAP)          # C'EST / GRATUIT (vert)
couleur(c.cam, 250, GREEN)
c.punch(t(250), 1.06, sfx=False); c.sfx("money", t(250) + 0.05, -3); B.shake(c, t(250) + 0.08, 8)
B.stamp(c, c.cam, t(250), t(255), "GRATUIT", cy=395, rot=-6)
c.emph(251, 256, layout=[("s", 251, 254), ("b", 255, 256)], size=120, small=50, y=CAP)          # PARCE QUE C'EST LA / PREMIÈRE FOIS,
c.emph(257, 261, layout=[("s", 257, 259), ("b", 260, 261)], size=120, small=52, y=CAP)          # ÇA NE SE / REPRODUIRA PAS.

# ════════ FACE — « 10 places seulement pour les entreprises du BTP déjà bien installées. »  (les 10 places au-dessus de la tête)
c.sfx("cutzoom", deb(262))
c.emph(262, 264, layout=[("b", 262, 264)], size=124, y=CAP, count={262: (0, 10, 0.4)})       # 10 PLACES SEULEMENT
c.emph(265, 272, layout=[("s", 265, 269), ("b", 270, 272)], size=110, small=46, y=CAP)       # POUR LES ENTREPRISES DU BTP / DÉJÀ BIEN INSTALLÉES.
WB.seat_grid(c, c.cam, t(262), fin(272), n=10, cols=10, cy=395, size=74, gap=12)
B.icon(c, c.cam, "building", 885, 640, 150, t(266) - 0.05, fin(272), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
c.punch(t(262), 1.05)

# ════════ FACE — FIN : « Candidature en bas, tu as jusqu'à vendredi. »  (le bouton CANDIDATURE + chevrons = « candidature en bas »)
c.sfx("cutzoom", deb(273))
c.cam.hide_captions(deb(273), t(276) - 0.04)
B.cta_button(c, deb(273) + 0.02, t(274) + 0.1, t(276) - 0.04, y=1160, label="CANDIDATURE")
c.emph(276, 279, layout=[("s", 276, 278), ("b", 279, 279)], size=140, small=56, y=CAP, until=c.dur)   # TU AS JUSQU'À / VENDREDI.
WB.deadline(c, c.cam, t(276) - 0.05, c.dur, text="JUSQU'À VENDREDI", y=390)
c.punch(t(279), 1.05)

# ════════ couche de bruitages discrets
for i in (7, 14, 18, 20, 23, 27, 35, 40, 46, 54, 57, 66, 77, 80, 87, 90, 94, 98, 101, 112, 117, 122, 130, 133, 138, 147, 154, 159,
          166, 171, 179, 192, 197, 207, 212, 225, 229, 239, 243, 246, 250, 256, 261, 264, 272, 279):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Alors samedi à 18h »)
c.voiles_auto(logo_fin="assets/signe-white.png")                 # v3 (19/11) : flou foncé sur chaque regard hors caméra (plus d'image figée)
c.snap_cuts()                                                     # v2 : snap zoom sur chaque coupe visible
c.cam_moves(intro=1.18)
DROP = t(144)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
