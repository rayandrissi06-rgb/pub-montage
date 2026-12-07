#!/usr/bin/env python3
"""GhattRenov — script 3 « Acheteurs récents » (gatrenov/ghat renov .md), voix enregistrée (voix.json), style de la vidéo de référence.
   Mots : build/mots.txt (indice:mot@temps). usage (racine) : work/.venv/bin/python gatrenov/pubs/s3_acheteurs/plan.py [--musique]"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "gatrenov", "kit_gat"))
from compose import Plan, G, MK, BLANK, whip, iris, xf, reveal, screen, versions, THEME

PUB = os.path.dirname(os.path.abspath(__file__))
P = Plan(PUB, fin=1.2)
t, tw, cut, e = P.t, P.tw, P.cut, P.e
C = THEME["couleurs"]

# ================= HOOK =================
# 0 « Vous venez d'acheter en Île-de-France ? » : logo, puis sa forme devient une fenêtre sur la signature
P.shot(0, MK(241), inn=1.0, c0=(0.24, 0.45, 1.05), c1=(0.24, 0.42, 1.15))
P.logo(0.0, 1.3, twipe=0.30, tmask=0.62, tfull=1.30, cy=880)
P.sfx("sparkle", 0.05, -4).sfx("whoosh", 0.66, -6)
# 5 « Chaque mois de travaux en trop, c'est un loyer et votre crédit en même temps. »
P.shot(5, MK(4737), c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.05), blur=8, dark=0.12, tr=iris())
P.phone(cut(5), cut(20), [screen("banque", cut(5), cut(20), simple=True, tMois=tw(6), tLoyer=tw(13), tCredit=tw(16), tEnsemble=tw(17))],
        enter="zoom", exit="up")
for j in range(5): P.sfx("tick", tw(6) + j * 0.16, -6)
P.sfx("notif", tw(13), -6).sfx("notif", tw(16), -6).sfx("stamp", tw(17) + 0.3, -6)

# ================= CTA DÉBUT =================
# 20 « Un bien à rénover ? » (la vraie salle de bain du client avant travaux)
P.shot(20, G("G057"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06), tr=whip("u"))
P.sfx("whoosh", cut(20) - 0.02, -4)
# 24 « Cliquez sur « En savoir plus » : estimation gratuite sous 48 heures. »
P.shot(24, G("G057"), c0=(0.5, 0.48, 1.06), c1=(0.5, 0.48, 1.1), blur=8, dark=0.1, tr=xf(6), again=True)
P.phone(cut(24), cut(34), [screen("cta", cut(24), tw(29), photo="G065", tTap=tw(27)),
                           screen("estim", tw(29), cut(34), tGrat=tw(30), t48=tw(32))], enter="up", exit="up")
P.sfx("swoosh", cut(24), -6).sfx("click", tw(27) + 0.05, 0).sfx("swoosh", tw(29), -8).sfx("check", tw(30) + 0.1, -6)

# ================= CORPS =================
# 34 « GhattRenov gère votre rénovation de A à Z depuis plus de 20 ans : » : l'emblème, puis sa forme s'ouvre sur la même salle de bain finie
tfull = round(tw(37) + 0.95, 2)
P.shot(34, BLANK(), tr=whip("u"))
P.shot(round(tw(37) - 0.1, 2), G("G065"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08))
P.logo(cut(34), tfull, temb=cut(34) + 0.04, twipe=round(tw(37) - 0.1, 2), tmask=round(tw(37) + 0.2, 2), tfull=tfull, cy=860)
P.sfx("whoosh", cut(34) - 0.02, -3).sfx("sparkle", cut(34) + 0.06, -2).sfx("whoosh", tw(37) + 0.2, -7)
P.label(tfull - 0.1, cut(47), [("DE A À Z", tfull - 0.1), ("DEPUIS PLUS DE 20 ANS", tw(42), {"size": 36, "w": 500})], y=1250, size=64)
# 47 « un interlocuteur, un devis clair, la garantie décennale et une équipe joignable 7 jours sur 7 après livraison. »
#   l'app coche chaque engagement ; derrière le téléphone, une autre réalisation du client à chaque coche
ts = [round(tw(47) + 0.1, 2), round(tw(49), 2), round(tw(53), 2), round(tw(58), 2)]
P.shot(47, G("G070"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.03), blur=5, dark=0.08, tr=whip("u"))
P.shot(ts[1], G("G072"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.03), blur=5, dark=0.08, min=0.35)
P.shot(ts[2], G("G029"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.03), blur=5, dark=0.08, min=0.35)
P.shot(ts[3], G("G088"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=5, dark=0.08, min=0.35)
P.phone(cut(47), cut(65), [screen("app", cut(47), cut(65), photo="G065", ph=280,
                                  items=[["user", "Un interlocuteur", ts[0]], ["doc", "Un devis clair", ts[1]],
                                         ["bouclier", "Garantie décennale", ts[2]], ["tel", "Joignables 7j/7", ts[3]]])], enter="up", exit="up")
P.sfx("whoosh", cut(47) - 0.02, -5).sfx("swoosh", cut(47) + 0.05, -6)
for s_ in ts: P.sfx("check", s_ + 0.25, -6)

# ================= POUR QUI =================
P.shot(65, MK(25595), tr=whip("u"))                                                           # « Acheteurs récents ou sous compromis »
P.label(tw(65), cut(70) + 0.1, [("ACHETEURS RÉCENTS", tw(65)), ("OU SOUS COMPROMIS", tw(66), {"size": 36, "w": 500})], y=1250, size=52)
P.sfx("whoosh", cut(65) - 0.02, -4)
P.shot(70, MK(4348), c0=(0.5, 0.5, 1.0), c1=(0.53, 0.5, 1.06), tr=whip("l"))                 # « en Île-de-France avec un bien à rénover ? »
P.label(tw(70), cut(77), [("ÎLE-DE-FRANCE", tw(71)), ("UN BIEN À RÉNOVER", round(tw(72) + 0.1, 2), {"size": 36, "w": 500})], y=1250, size=58)
P.sfx("whoosh", cut(70) - 0.02, -5)

# ================= CTA FIN =================
# 77 « Cliquez sur « En savoir plus », décrivez votre bien : »
P.shot(77, G("G047"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1, tr=whip("u"))
P.phone(cut(77), cut(85), [screen("cta", cut(77), tw(82), photo="G108", tTap=tw(80)),
                           screen("form", tw(82), cut(85), nb=False, times=[tw(82), round(tw(83) + 0.1, 2), round(tw(84) + 0.15, 2)])],
        enter="up", exit="zoom")
P.sfx("whoosh", cut(77) - 0.02, -4).sfx("click", tw(80) + 0.05, 0)
for s_ in (tw(83) + 0.1, tw(84) + 0.15): P.sfx("tick", s_ + 0.1, -2)
# 85 « estimation gratuite sous 48 heures, avant même d'avoir les clés. » : carton final, puis le logo
P.shot(85, BLANK(C["pale"]))
P.end(cut(85), [("ESTIMATION GRATUITE", tw(85)), ("SOUS 48 H", tw(87)), ("AVANT MÊME LES CLÉS", tw(90))], tlogo=round(e(94) + 0.2, 2),
      sig=THEME["signature"], size=50)
P.sfx("sparkle", e(94) + 0.35, -3)

PIVOT = cut(34)                                            # l'emblème GhattRenov : temps fort de la musique
VERSIONS = versions(PIVOT, [
    ("CarryOn", "carry_on.wav", 30.85, 12.0, 1.0),         # Just Carry On — Windshield (choisie par l'utilisateur, 2026-11-02 ; respiration d'1 s avant le logo)
])
if __name__ == "__main__":
    P.build(VERSIONS if "--musique" in sys.argv else None)
