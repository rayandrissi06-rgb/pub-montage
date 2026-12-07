#!/usr/bin/env python3
"""GhattRenov — pub 01 « Le calcul que personne ne vous montre » (script VERSION 1), style de la vidéo de référence.
   Mots : build/mots.txt (indice:mot@temps). usage (racine) : work/.venv/bin/python gatrenov/pubs/p01_calcul/plan.py"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "gatrenov", "kit_gat"))
from compose import Plan, G, MK, BLANK, whip, iris, xf, reveal, screen, versions, THEME

PUB = os.path.dirname(os.path.abspath(__file__))
P = Plan(PUB, fin=1.2)
t, tw, cut, e = P.t, P.tw, P.cut, P.e
C = THEME["couleurs"]
ELEC, PLAQ, CLES = 1436, 39692, 25595                      # Mixkit « Free » : deux ouvriers casqués à l'arrêt, vissage d'une plaque, signature au crayon (électricien, plombier, remise de clés : tous « Restricted »)

# ================= HOOK =================
# 0 « Vous signez chez le notaire en Île-de-France ? » : logo, puis sa forme devient une fenêtre sur la signature
P.shot(0, MK(241), inn=1.0, c0=(0.24, 0.45, 1.05), c1=(0.24, 0.42, 1.15))     # la main qui signe (stylo déjà sur la feuille)
P.logo(0.0, 1.3, twipe=0.30, tmask=0.62, tfull=1.30, cy=880)
P.sfx("sparkle", 0.05, -4).sfx("whoosh", 0.66, -6)
# 7 « Chaque mois de travaux en retard… »
P.shot(7, MK(4517), c0=(0.36, 0.5, 1.0), c1=(0.36, 0.44, 1.08), tr=whip("l"))
P.sfx("whoosh", cut(7) - 0.02, -4)
# 13 « vous coûte un loyer et votre crédit. Sur quatre mois… 6 000 à 10 000 € qui n'étaient dans aucun devis. » : le téléphone
P.shot(13, MK(4533), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06), tr=iris(), blur=7, dark=0.12)
P.shot(25, MK(4526), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), blur=8, dark=0.12, tr=xf(10))
P.phone(cut(13) + 0.05, cut(39), [screen("banque", cut(13) + 0.05, cut(39), tLoyer=tw(16), tCredit=tw(18), tRetard=tw(20), tMois=tw(21),
                                          t6=tw(28), t10=tw(31), tDevis=tw(37))], enter="zoom", exit="up")
P.sfx("notif", tw(16), -6).sfx("notif", tw(18), -8).sfx("swoosh", tw(20), -8)
for j in range(4): P.sfx("tick", tw(21) + j * 0.11, -4)
P.sfx("money", tw(28) + 0.1, -8).sfx("money", tw(31) + 0.1, -6).sfx("stamp", tw(37) + 0.2, -6)

# ================= PROBLÈME =================
P.shot(39, MK(4714), c0=(0.70, 0.5, 1.0), c1=(0.69, 0.47, 1.08), tr=whip("u"))           # « Le piège n'est pas le prix des travaux. »
P.sfx("whoosh", cut(39) - 0.02, -4)
P.shot(47, MK(4904), c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), blur=8, dark=0.15)            # « C'est ce qui n'est pas écrit dans le devis : le poste oublié, »
P.phone(cut(47), cut(59), [screen("devis", cut(47), cut(59), tin=tw(47) + 0.25, tOubli=tw(57))], enter="up", exit="up")
P.sfx("swoosh", cut(47), -6).sfx("pop", tw(57) + 0.2, -4)
P.shot(59, MK(ELEC), c0=(0.42, 0.4, 1.0), c1=(0.44, 0.38, 1.06), tr=whip("l"))                                                        # « l'électricien qui attend le plaquiste, »
P.chip(cut(59) + 0.15, cut(64), "Électricien", "En attente du plaquiste", y=1210)
P.sfx("whoosh", cut(59) - 0.02, -4).sfx("pop", cut(59) + 0.2, -6)
P.shot(64, MK(PLAQ), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.06), tr=whip("l"))                                                        # « le plaquiste qui attend le plombier. »
P.chip(cut(64) + 0.15, cut(70), "Plaquiste", "En attente du plombier", y=1210)
P.sfx("whoosh", cut(64) - 0.02, -5).sfx("pop", cut(64) + 0.2, -6)
P.shot(70, MK(1442), c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.06))                         # « Chacun a sa version, »
P.shot(74, MK(4701), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.06))                           # « personne n'est responsable, »
P.shot(77, MK(4737), c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.07))                         # « et vous, vous payez deux logements. »
P.label(tw(80), cut(83), [("LOYER + CRÉDIT", tw(81))], y=1260, size=56)

# ================= SOLUTION =================
# 83 « GhattRenov prend en charge toute votre rénovation depuis 2001. » : le logo, sa forme s'ouvre sur une salle de bain finie
P.shot(83, BLANK(), tr=whip("u"))
P.shot(round(tw(88) - 0.1, 2), G("G070"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.08))
P.logo(cut(83), round(tw(88) + 0.95, 2), temb=cut(83) + 0.04, twipe=round(tw(88) - 0.1, 2), tmask=round(tw(88) + 0.2, 2), tfull=round(tw(88) + 0.95, 2), cy=900)
P.sfx("whoosh", cut(83) - 0.02, -3).sfx("sparkle", cut(83) + 0.06, -2).sfx("whoosh", tw(88) + 0.2, -7)
P.label(tw(91), cut(95) + 0.12, [("DEPUIS 2001", tw(91))], y=1250, size=60)
# 95 « Un seul interlocuteur, un seul devis, un seul planning, »
P.shot(95, G("G074"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1)
P.phone(cut(95), cut(104), [screen("app", cut(95), cut(104), photo="G029", tA=tw(95), tB=tw(98), tC=tw(101))], enter="up", exit="cut")
P.sfx("swoosh", cut(95), -6).sfx("check", tw(95) + 0.25, -6).sfx("check", tw(98) + 0.25, -6).sfx("check", tw(101) + 0.25, -6)
# 104 « de la première visite à la remise des clés. » : l'étape avance, la pièce se transforme derrière le téléphone
steps = [cut(104), round(tw(107) + 0.15, 2), round(tw(110), 2), round(tw(112) - 0.05, 2)]
P.shot(104, G("G057"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.02), blur=5, dark=0.08, min=0.35)
P.shot(steps[1], G("G061"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.02), blur=5, dark=0.08, min=0.35)
P.shot(steps[2], G("G063"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.02), blur=5, dark=0.08, min=0.35)
P.shot(steps[3], G("G065"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=5, dark=0.08)
P.phone(cut(104), cut(113), [screen("suivi", cut(104), cut(113), photos=["G057", "G061", "G063", "G065"], times=[tw(106)] + steps[1:])],
        enter="none", exit="up")
for s_ in [tw(106)] + steps[1:]: P.sfx("check", s_ + 0.1, -8)
# 113 « Estimation gratuite sous 48 h. »
P.shot(113, G("G124"), c0=(0.5, 0.5, 1.0), c1=(0.48, 0.5, 1.1), tr=whip("u"))
P.label(tw(113), cut(118), [("ESTIMATION GRATUITE", tw(113)), ("SOUS 48 H", tw(115), {"w": 700})], y=1250, size=54)
P.sfx("whoosh", cut(113) - 0.02, -4)
# 118 « Devis détaillé poste par poste : vous savez où va chaque euro. »
P.shot(118, G("G029"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1)
P.phone(cut(118), cut(129), [screen("detail", cut(118), cut(129), tPoste=tw(120), dPoste=0.14, tEuro=tw(127))], enter="up", exit="up")
P.sfx("swoosh", cut(118), -6)
# 129 « Garantie décennale. »
P.shot(129, G("G031"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.08), tr=whip("u"))
P.label(tw(129), cut(131), [("GARANTIE DÉCENNALE", tw(129))], y=1250, size=54)
P.sfx("whoosh", cut(129) - 0.02, -5)
# 131 « Joignables 7j/7 après la livraison. »
P.shot(131, G("G088"), c0=(0.45, 0.55, 1.0), c1=(0.45, 0.52, 1.08), tr=whip("l"))
P.label(tw(131), cut(139), [("JOIGNABLES 7J/7", tw(131)), ("APRÈS LA LIVRAISON", tw(136), {"size": 36, "w": 500})], y=1250, size=54)
P.sfx("whoosh", cut(131) - 0.02, -5)

# ================= PREUVE =================
# 139 « Angel a plus de vingt ans de chantiers derrière lui. » : avant / après de la même douche
P.shot(139, G("G107"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.03), tr=whip("u"), min=0.6)
P.shot(round(tw(143), 2), G("G108"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), tr=reveal(24))
P.tags(cut(139), cut(149), trev=round(tw(143), 2), drev=0.8)
P.label(tw(141), cut(149), [("ANGEL", tw(139) + 0.05, {"size": 36, "w": 600}), ("20 ANS DE CHANTIERS", tw(143))], y=1300, size=54)
P.sfx("whoosh", cut(139) - 0.02, -5).sfx("swoosh", tw(143), -6)
# 149 « Il repère à la première visite les postes qui font déraper un budget : »
P.shot(149, G("G007"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.1), tr=whip("l"))
P.label(tw(153), cut(162), [("PREMIÈRE VISITE", tw(153))], y=1250, size=54)
P.sfx("whoosh", cut(149) - 0.02, -5)
# 162 « humidité cachée, » 164 « électricité aux normes, » 167 « murs porteurs, »
P.shot(162, G("G009"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.08), tr=whip("l", 3))
P.label(tw(162) - 0.08, cut(164), [("HUMIDITÉ CACHÉE", tw(162) - 0.08)], y=1250, size=54)
P.shot(164, G("G085"), c0=(0.45, 0.6, 1.0), c1=(0.45, 0.6, 1.08), tr=whip("l", 3))
P.label(tw(164), cut(167), [("ÉLECTRICITÉ", tw(164)), ("AUX NORMES", tw(164) + 0.2)], y=1250, size=54)
P.shot(167, G("G058"), c0=(0.5, 0.5, 1.0), c1=(0.55, 0.52, 1.1), tr=whip("l", 3))
P.label(tw(167), cut(169) + 0.08, [("MURS PORTEURS", tw(167))], y=1250, size=54)
for i_ in (162, 164, 167): P.sfx("whoosh", cut(i_) - 0.02, -7)
# 169 « et les chiffre dès le départ. »
P.shot(169, G("G024"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=8, dark=0.1)
P.phone(cut(169), cut(175), [screen("chiffrage", cut(169), cut(175), tOk=tw(171), tDep=tw(172))], enter="up", exit="up")
P.sfx("swoosh", cut(169), -6).sfx("check", tw(172) + 0.1, -5)

# ================= POUR QUI =================
P.shot(175, MK(4348), c0=(0.5, 0.5, 1.0), c1=(0.53, 0.5, 1.06), tr=whip("u"))             # « Pour les acheteurs en Île-de-France, »
P.label(tw(175), cut(180), [("ACHETEURS", tw(176), {"size": 38, "w": 600}), ("ÎLE-DE-FRANCE", tw(176) + 0.25)], y=1250, size=58)
P.sfx("whoosh", cut(175) - 0.02, -4)
P.shot(180, MK(CLES), tr=whip("l"))                                                       # « signature en cours ou récente, »
P.label(tw(180), cut(185), [("SIGNATURE", tw(180)), ("EN COURS OU RÉCENTE", tw(182), {"size": 36, "w": 500})], y=1250, size=54)
P.sfx("whoosh", cut(180) - 0.02, -5)
P.shot(185, G("G074"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.1), tr=whip("l"), again=True)  # « avec un projet d'au moins 5 000 €. » (G074 net ici, flou au plan 95)
P.label(tw(185), cut(193), [("PROJET À PARTIR DE", tw(187), {"size": 36, "w": 500}), ("5 000 €", tw(190), {"size": 96, "w": 300})], y=1240, size=54)
P.sfx("whoosh", cut(185) - 0.02, -5)
P.shot(193, G("G001"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), tr=xf(8))                 # « Pas adapté si votre projet n'est pas encore défini. »
P.label(tw(193), cut(202), [("PAS ADAPTÉ", tw(193), {"size": 36, "w": 600}), ("PROJET PAS ENCORE DÉFINI", tw(200))], y=1250, size=46)

# ================= APPEL À L'ACTION =================
P.shot(202, G("G047"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1, tr=whip("u"))
P.phone(cut(202), cut(214), [screen("cta", cut(202), cut(207), photo="G070", tTap=tw(205)),
                             screen("form", cut(207), cut(214), times=[tw(207), tw(209), tw(210), tw(212), tw(213)])], enter="up", exit="zoom")
P.sfx("whoosh", cut(202) - 0.02, -4).sfx("click", tw(205) + 0.05, 0)
for s_ in (tw(209), tw(210), tw(212), tw(213)): P.sfx("tick", s_ + 0.1, -2)
P.shot(214, BLANK(C["pale"]))
P.end(cut(214), [("ESTIMATION GRATUITE", tw(214)), ("SOUS 48 H", tw(216)), ("SANS ENGAGEMENT", tw(219))], tlogo=round(e(220) + 0.2, 2),
      sig=THEME["signature"])
P.sfx("sparkle", e(220) + 0.35, -3)

PIVOT = cut(83)                                            # le logo GhattRenov : temps fort de la musique
VERSIONS = versions(PIVOT, [
    ("A_NewStart", "new_start.wav", 127.65, 11.5),         # Looking For A New Start — Loving Caliber (rythmique qui entre sur le logo)
    ("B_CarryOn", "carry_on.wav", 30.85, 12.0, 1.0),       # Just Carry On — Windshield (pas d'entrée nette : respiration d'1 s avant le logo)
    ("C_UnderCover", "under_cover.wav", 94.8, 12.0),       # Under Cover — Torii Wolf
    ("D_Painting", "painting.wav", 58.45, 11.5),           # Painting — Velee
])
if __name__ == "__main__":
    P.build(VERSIONS if "--musique" in sys.argv else None)
