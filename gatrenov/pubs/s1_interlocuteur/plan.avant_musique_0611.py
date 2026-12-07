#!/usr/bin/env python3
"""GhattRenov — script 1 « Un seul interlocuteur » (gatrenov/ghat renov .md), voix enregistrée (voix.json), style de la vidéo de référence.
   Mots : build/mots.txt (indice:mot@temps). usage (racine) : work/.venv/bin/python gatrenov/pubs/s1_interlocuteur/plan.py [--musique]"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "gatrenov", "kit_gat"))
from compose import Plan, G, MK, BLANK, whip, iris, xf, reveal, screen, versions, THEME

PUB = os.path.dirname(os.path.abspath(__file__))
P = Plan(PUB, fin=1.2)
t, tw, cut, e = P.t, P.tw, P.cut, P.e
C = THEME["couleurs"]

# ================= HOOK =================
# 0 « Rénovation complète en Île-de-France ? » : logo, puis sa forme devient une fenêtre sur Paris (timelapse de la tour Eiffel)
P.shot(0, MK(4145), inn=1.5, c0=(0.84, 0.5, 1.0), c1=(0.84, 0.47, 1.08))
P.logo(0.0, 1.3, twipe=0.30, tmask=0.62, tfull=1.30, cy=880)
P.sfx("sparkle", 0.05, -4).sfx("whoosh", 0.66, -6)
# 4 « Un seul interlocuteur » : la fiche du chef de projet ; 7 « du premier rendez-vous à la remise des clés » : l'étape avance,
#   la vraie salle de bain du client passe de démolie à finie derrière le téléphone
steps = [round(tw(8), 2), round(tw(8) + 0.33, 2), round(tw(8) + 0.63, 2), round(tw(12), 2)]
P.shot(4, G("G057"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.03), blur=5, dark=0.08, tr=iris())
P.shot(steps[1], G("G061"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.02), blur=5, dark=0.08, min=0.35)
P.shot(steps[3], G("G065"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.04), blur=5, dark=0.08, min=0.35)
sw = round(tw(8) - 0.05, 2)
P.phone(cut(4) + 0.05, cut(15), [screen("contact", cut(4) + 0.05, sw, tIn=cut(4) + 0.1, tSeul=tw(5) + 0.1),
                                 screen("suivi", sw, cut(15), photos=["G057", "G061", "G063", "G065"], times=steps,
                                        steps=["Premier rendez-vous", "Devis", "Travaux", "Remise des clés"])], enter="zoom", exit="up")
P.sfx("swoosh", cut(4) + 0.05, -6).sfx("pop", tw(5) + 0.15, -6).sfx("swoosh", sw, -8)
for s_ in steps: P.sfx("check", s_ + 0.1, -8)
# 15 « Fini les artisans qui se renvoient la balle »
P.shot(15, MK(1436), c0=(0.42, 0.4, 1.0), c1=(0.44, 0.38, 1.06), tr=whip("u"))
P.chip(cut(15) + 0.15, cut(23), "Électricien", "« Voyez avec le plombier »", y=1210)
P.sfx("whoosh", cut(15) - 0.02, -4).sfx("pop", cut(15) + 0.2, -6)
# 23 « et le chantier qui s'éternise. »
P.shot(23, MK(28901), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), tr=whip("l"))
P.sfx("whoosh", cut(23) - 0.02, -5)

# ================= CTA DÉBUT =================
# 28 « Un projet de rénovation ? » (cuisine finie, nette) ; 32 « Cliquez sur « En savoir plus » pour votre estimation gratuite sous 48 h. »
P.shot(28, G("G074"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.06), tr=whip("u"))
P.sfx("whoosh", cut(28) - 0.02, -4)
P.shot(32, G("G074"), c0=(0.5, 0.5, 1.06), c1=(0.5, 0.5, 1.1), blur=8, dark=0.1, tr=xf(6), again=True)
P.phone(cut(32), cut(44), [screen("cta", cut(32), tw(39), photo="G070", tTap=tw(35)),
                           screen("estim", tw(39), cut(44), tGrat=tw(40), t48=tw(42))], enter="up", exit="up")
P.sfx("swoosh", cut(32), -6).sfx("click", tw(35) + 0.05, 0).sfx("swoosh", tw(39), -8).sfx("check", tw(40) + 0.1, -6)

# ================= CORPS =================
# 44 « Depuis plus de 20 ans, » : l'emblème ; 49 « GhattRenov gère votre chantier de A à Z. » : sa forme s'ouvre sur une salle de bain finie
P.shot(44, BLANK(), tr=whip("u"))
P.shot(round(tw(49) - 0.1, 2), G("G031"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.08))
P.logo(cut(44), round(tw(49) + 0.95, 2), temb=cut(44) + 0.04, twipe=round(tw(49) - 0.1, 2), tmask=round(tw(49) + 0.2, 2), tfull=round(tw(49) + 0.95, 2), cy=860)
P.label(tw(44), round(tw(49) + 0.45, 2), [("DEPUIS PLUS DE 20 ANS", tw(44) + 0.05)], y=1360, size=44, voile=False)
P.sfx("whoosh", cut(44) - 0.02, -3).sfx("sparkle", cut(44) + 0.06, -2).sfx("whoosh", tw(49) + 0.2, -7)
P.label(tw(53), cut(57), [("DE A À Z", tw(53))], y=1250, size=64)
# 57 « Estimation gratuite sous 48 heures. » (le plan 3D d'une cuisine du client)
P.shot(57, G("G124"), c0=(0.5, 0.5, 1.0), c1=(0.48, 0.5, 1.1), tr=whip("u"))
P.label(tw(57), cut(62), [("ESTIMATION GRATUITE", tw(57)), ("SOUS 48 H", tw(59), {"w": 700})], y=1250, size=54)
P.sfx("whoosh", cut(57) - 0.02, -4)
# 62 « Devis clair : vous savez où va chaque euro. »
P.shot(62, G("G029"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1, tr=whip("l"))
P.phone(cut(62), cut(70), [screen("detail", cut(62), cut(70), tPoste=tw(62) + 0.1, dPoste=0.12, tEuro=tw(67))], enter="up", exit="up")
P.sfx("whoosh", cut(62) - 0.02, -6).sfx("swoosh", cut(62) + 0.05, -6)
# 70 « Garantie décennale. »
P.shot(70, G("G033"), c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.08), tr=whip("u"))
P.label(tw(70), cut(72), [("GARANTIE DÉCENNALE", tw(70))], y=1250, size=54)
P.sfx("whoosh", cut(70) - 0.02, -5)
# 72 « Joignables 7 jours sur 7, même après livraison. »
P.shot(72, G("G088"), c0=(0.45, 0.55, 1.0), c1=(0.45, 0.52, 1.08), tr=whip("l"))
P.label(tw(72), cut(80), [("JOIGNABLES 7J/7", tw(72)), ("MÊME APRÈS LIVRAISON", tw(77), {"size": 36, "w": 500})], y=1250, size=54)
P.sfx("whoosh", cut(72) - 0.02, -5)

# ================= POUR QUI =================
P.shot(80, MK(4348), c0=(0.5, 0.5, 1.0), c1=(0.53, 0.5, 1.06), tr=whip("u"))                 # « Propriétaires en Île-de-France avec un projet de rénovation ? »
P.label(tw(80), cut(88), [("PROPRIÉTAIRES", tw(80), {"size": 38, "w": 600}), ("ÎLE-DE-FRANCE", tw(82))], y=1250, size=58)
P.sfx("whoosh", cut(80) - 0.02, -4)

# ================= CTA FIN =================
# 88 « Cliquez sur « En savoir plus » et répondez à quelques questions : »
P.shot(88, G("G047"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), blur=8, dark=0.1, tr=whip("u"))
P.phone(cut(88), cut(98), [screen("cta", cut(88), tw(94), photo="G031", tTap=tw(91)),
                           screen("form", tw(94), cut(98), nb=False, times=[tw(94), tw(96), round(tw(97) + 0.25, 2)])], enter="up", exit="zoom")
P.sfx("whoosh", cut(88) - 0.02, -4).sfx("click", tw(91) + 0.05, 0)
for s_ in (tw(96), tw(97) + 0.25): P.sfx("tick", s_ + 0.1, -2)
# 98 « estimation gratuite sous 48 heures, sans engagement. » : carton final, puis le logo
P.shot(98, BLANK(C["pale"]))
P.end(cut(98), [("ESTIMATION GRATUITE", tw(98)), ("SOUS 48 H", tw(100)), ("SANS ENGAGEMENT", tw(103))], tlogo=round(e(104) + 0.2, 2),
      sig=THEME["signature"])
P.sfx("sparkle", e(104) + 0.35, -3)

PIVOT = cut(44)                                            # l'emblème GhattRenov : temps fort de la musique
VERSIONS = versions(PIVOT, [
    ("CarryOn", "carry_on.wav", 30.85, 12.0, 1.0),         # Just Carry On — Windshield (choisie par l'utilisateur, 2026-11-02 ; respiration d'1 s avant le logo)
])
if __name__ == "__main__":
    P.build(VERSIONS if "--musique" in sys.argv else None)
