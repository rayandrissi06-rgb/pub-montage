#!/usr/bin/env python3
"""GhattRenov — script 2 « Le devis qui n'explose pas » (gatrenov/ghat renov .md), voix enregistrée (voix.json), SANS MUSIQUE
   (demande de l'utilisateur, 2026-11-02). Mots : build/mots.txt (indice:mot@temps).
   usage (racine) : work/.venv/bin/python gatrenov/pubs/s2_devis/plan.py [--musique]"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "gatrenov", "kit_gat"))
from compose import Plan, G, MK, BLANK, whip, iris, xf, reveal, screen, versions, THEME

PUB = os.path.dirname(os.path.abspath(__file__))
P = Plan(PUB, fin=1.2)
t, tw, cut, e = P.t, P.tw, P.cut, P.e
C = THEME["couleurs"]

# ================= HOOK =================
# 0 « Rénovation en Île-de-France : » : logo, puis sa forme devient une fenêtre sur la calculatrice
P.shot(0, MK(4533), c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.08))
P.logo(0.0, 1.3, twipe=0.30, tmask=0.62, tfull=1.30, cy=880)
P.sfx("sparkle", 0.05, -4).sfx("whoosh", 0.66, -6)
# 5 « comment éviter un budget qui explose en cours de chantier ? » : le budget réel dépasse le prévu
P.shot(5, MK(4526), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), blur=8, dark=0.12, tr=xf(8))
P.phone(cut(5), cut(13), [screen("budget", cut(5), cut(13), tPrevu=tw(6), tExplose=tw(8))], enter="zoom", exit="up")
P.sfx("swoosh", cut(5), -6).sfx("swoosh", tw(8) + 0.1, -6).sfx("stamp", tw(8) + 0.55, -6)
# 13 « Le problème vient rarement des travaux. »
P.shot(13, MK(39692), c0=(0.5, 0.45, 1.0), c1=(0.5, 0.45, 1.06), tr=whip("l"))
P.sfx("whoosh", cut(13) - 0.02, -4)
# 19 « Il vient d'un devis incomplet »
P.shot(19, MK(4517), c0=(0.36, 0.5, 1.0), c1=(0.36, 0.48, 1.05), blur=8, dark=0.12, tr=whip("u"))
P.phone(cut(19), cut(24), [screen("devis", cut(19), cut(24), tin=tw(19) + 0.05, tOubli=tw(23))], enter="up", exit="up")
P.sfx("whoosh", cut(19) - 0.02, -5).sfx("pop", tw(23) + 0.2, -4)
# 24 « et d'artisans mal coordonnés. »
P.shot(24, MK(1436), c0=(0.42, 0.4, 1.0), c1=(0.44, 0.38, 1.06), tr=whip("l"))
P.chip(cut(24) + 0.15, cut(28), "Plombier", "En attente de l'électricien", y=1210)
P.sfx("whoosh", cut(24) - 0.02, -4).sfx("pop", cut(24) + 0.2, -6)

# ================= CTA DÉBUT =================
# 28 « Vous voulez un devis qui tient ? »
P.shot(28, G("G070"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.06), tr=whip("u"))
P.label(tw(28), cut(34), [("UN DEVIS QUI TIENT ?", tw(28) + 0.05)], y=1250, size=52)
P.sfx("whoosh", cut(28) - 0.02, -4)
# 34 « Cliquez sur « En savoir plus » : estimation gratuite sous 48 heures. »
P.shot(34, G("G070"), c0=(0.5, 0.48, 1.06), c1=(0.5, 0.48, 1.1), blur=8, dark=0.1, tr=xf(6), again=True)
P.phone(cut(34), cut(44), [screen("cta", cut(34), tw(39), photo="G108", tTap=tw(37)),
                           screen("estim", tw(39), cut(44), tGrat=tw(40), t48=tw(42))], enter="up", exit="up")
P.sfx("swoosh", cut(34), -6).sfx("click", tw(37) + 0.05, 0).sfx("swoosh", tw(39), -8).sfx("check", tw(40) + 0.1, -6)

# ================= CORPS =================
# 44 « Depuis plus de 20 ans, » : l'emblème ; 49 « GhattRenov chiffre… » : sa forme s'ouvre sur une douche finie
P.shot(44, BLANK(), tr=whip("u"))
P.shot(round(tw(49) - 0.1, 2), G("G108"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))
P.logo(cut(44), round(tw(49) + 0.95, 2), temb=cut(44) + 0.04, twipe=round(tw(49) - 0.1, 2), tmask=round(tw(49) + 0.2, 2), tfull=round(tw(49) + 0.95, 2), cy=860)
P.label(tw(44), round(tw(49) + 0.45, 2), [("DEPUIS PLUS DE 20 ANS", tw(44) + 0.05)], y=1360, size=44, voile=False)
P.sfx("whoosh", cut(44) - 0.02, -3).sfx("sparkle", cut(44) + 0.06, -2).sfx("whoosh", tw(49) + 0.2, -7)
# 51 « tout dès le départ, y compris ce que les autres oublient. »
P.shot(51, G("G108"), c0=(0.5, 0.5, 1.06), c1=(0.5, 0.5, 1.1), blur=8, dark=0.1, tr=xf(6), again=True)
P.phone(cut(51), cut(62), [screen("chiffrage", cut(51), cut(62), sub="Dès le départ", tOk=tw(52), tOubli=tw(57))], enter="up", exit="up")
P.sfx("swoosh", cut(51), -6)
for j in range(3): P.sfx("check", tw(52) + j * 0.14 + 0.1, -7)
P.sfx("pop", tw(57) + 0.1, -5).sfx("check", tw(57) + 0.65, -4)
# 62 « Devis détaillé poste par poste. » puis 67 « Un interlocuteur du début à la fin. » : même téléphone, le décor change derrière
P.shot(62, G("G029"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=8, dark=0.1, tr=whip("l"))
P.shot(67, G("G065"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=8, dark=0.1, tr=xf(6))
P.phone(cut(62), cut(74), [screen("detail", cut(62), cut(67), tPoste=tw(63), dPoste=0.12, tEuro=tw(64) + 0.2),
                           screen("contact", cut(67), cut(74), tIn=cut(67) + 0.05, tSeul=tw(70))], enter="up", exit="up")
P.sfx("whoosh", cut(62) - 0.02, -6).sfx("swoosh", cut(62) + 0.05, -6).sfx("swoosh", cut(67), -8).sfx("pop", tw(70) + 0.1, -6)
# 74 « Garantie décennale. »
P.shot(74, G("G073"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), tr=whip("u"))
P.label(tw(74), cut(76), [("GARANTIE DÉCENNALE", tw(74))], y=1250, size=54)
P.sfx("whoosh", cut(74) - 0.02, -5)
# 76 « Joignables 7 jours sur 7 après livraison. »
P.shot(76, G("G088"), c0=(0.45, 0.55, 1.0), c1=(0.45, 0.52, 1.08), tr=whip("l"))
P.label(tw(76), cut(83), [("JOIGNABLES 7J/7", tw(76)), ("APRÈS LIVRAISON", tw(81), {"size": 36, "w": 500})], y=1250, size=54)
P.sfx("whoosh", cut(76) - 0.02, -5)

# ================= POUR QUI =================
P.shot(83, MK(4348), c0=(0.5, 0.5, 1.0), c1=(0.53, 0.5, 1.06), tr=whip("u"))                 # « Propriétaires en Île-de-France »
P.label(tw(83), cut(89), [("PROPRIÉTAIRES", tw(83), {"size": 38, "w": 600}), ("ÎLE-DE-FRANCE", tw(85))], y=1250, size=58)
P.sfx("whoosh", cut(83) - 0.02, -4)
P.shot(89, G("G115"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.48, 1.08), tr=whip("l"))                 # « qui veulent rénover sans mauvaise surprise. »
P.label(tw(89), cut(92), [("SANS MAUVAISE SURPRISE", tw(89))], y=1250, size=46)
P.sfx("whoosh", cut(89) - 0.02, -5)

# ================= CTA FIN =================
# 92 « Cliquez sur « En savoir plus » : estimation gratuite sous 48 heures. »
P.shot(92, G("G047"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1, tr=whip("u"))
P.phone(cut(92), cut(102), [screen("cta", cut(92), tw(97), photo="G070", tTap=tw(95)),
                            screen("estim", tw(97), cut(102), tGrat=tw(98), t48=tw(100))], enter="up", exit="zoom")
P.sfx("whoosh", cut(92) - 0.02, -4).sfx("click", tw(95) + 0.05, 0).sfx("swoosh", tw(97), -8).sfx("check", tw(98) + 0.1, -6)
# 102 « Un devis chiffré aujourd'hui vous donne une base claire, même si vous démarrez dans quelques mois. » : carton final, puis le logo
P.shot(102, BLANK(C["pale"]))
P.end(cut(102), [("UN DEVIS CHIFFRÉ", tw(103)), ("UNE BASE CLAIRE", tw(109))], tlogo=round(e(117) + 0.2, 2), sig=THEME["signature"])
P.sfx("sparkle", e(117) + 0.35, -3)

VERSIONS = {"SansMusique": {}}                              # demande de l'utilisateur : pas de musique sur la vidéo du script 2
if __name__ == "__main__":
    P.build(VERSIONS if "--musique" in sys.argv else None)
