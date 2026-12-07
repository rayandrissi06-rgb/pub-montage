#!/usr/bin/env python3
"""Pub 17 — script 3 du 06/11 : « Bonjour, je m'appelle Rayan et j'ai fondé Signé BTP » -> la vraie liste des demandes (construction,
   Rayan la lit) -> « c'est uniquement pour la construction de maison ? » « Eh bien non ! » -> le vrai devis de rénovation -> le nom
   Signé = la philosophie (jusqu'à la signature des devis) -> pas 50 contacts, un système prédictible -> formulaire, appel.
   Fil rouge : logo, viseur sur la liste + compteur « +30 », objection en bulle, tampon NON, devis recadré sur le total, parcours
   prospects -> consultations -> devis signé, « 50 contacts » barré, flux régulier, trois questions, formulaire puis appel de Rayan.
   t(i) = début du mot i de words.json ; f2t(n) = image n (identité, plans posés après le resserrage)."""
import os, sys, shutil, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t, te = c.t, c.te
c.sfx_duck_db = 4
shutil.copyfile(f"{ROOT}/kit/img/signe-white.png", f"{AD}/assets/signe-white.png")
E = json.load(open(f"{AD}/edl.json"))
SHOT = [s["f"] for s in E["shots"]]
sys.path.insert(0, os.path.join(ROOT, "pub Rayan", "outils")); import groupes as G
SB = G.bornes(E)                                               # morceaux d'ORIGINE (07/11 : blancs resserrés -> S7, S7'…)
seg = lambda k: f2t(SB[k])                                     # début du morceau k
shot_at = lambda tt: next(k for k, (a, b) in enumerate(SHOT) if a <= round(tt * 30) < b)
end_of = lambda tt: f2t(SHOT[shot_at(tt)][1])

# ───────────── 0:00 « Bonjour, je m'appelle Rayan et j'ai fondé Signé BTP. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 3, layout=[("s", 0, 2), ("b", 3, 3)], size=130, small=50, y=1160)                  # BONJOUR, JE M'APPELLE / RAYAN
c.punch(t(3), 1.06)
c.emph(4, 8, layout=[("s", 4, 6), ("b", 7, 8)], size=124, y=1160)                            # ET J'AI FONDÉ / SIGNÉ BTP.
B.logo_pop(c, c.cam, "assets/signe-white.png", t(7) - 0.06, seg(1), y=640, width=220, ratio=0.707, hard_out=True, cx=880)

# ───────────── « Laissez-moi vous montrer concrètement ce qu'on fait, et vous allez voir, c'est plutôt intéressant. »
c.sfx("cutzoom", seg(1))
c.emph(9, 19, layout=[("s", 9, 11), ("b", 12, 12), ("s", 13, 19)], size=118, small=44, y=1150)   # LAISSEZ-MOI VOUS MONTRER / CONCRÈTEMENT / CE QU'ON FAIT, ET VOUS ALLEZ VOIR,
B.icon(c, c.cam, "search", 885, 640, 150, t(12) - 0.05, t(20) - 0.04, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
c.sfx("cutzoom", t(20) - 0.03)
c.emph(20, 22, layout=[("s", 20, 20), ("b", 21, 22)], size=118, y=1160)                     # C'EST / PLUTÔT INTÉRESSANT
c.punch(t(21), 1.05)

# ───────────── la vraie liste des demandes de construction, lue par Rayan (sous-titres de ce qu'il lit) + viseur + compteur
c.flash(seg(2), 0.45, 0.26); c.sfx("whoosh", seg(2), -2); c.sfx("shutter", seg(2) + 0.01)
B.focus_frame(c, c.cam, seg(2) + 0.08, t(60) - 0.05, x=90, y=300, w=900, h=760, label="Demandes de construction", icon_name="house")
for a_, _b in SHOT:
    if SB[2] < a_ < SB[3]: c.sfx("cutzoom", f2t(a_), -4)       # raccords internes de la liste (07/11 : blancs resserrés, bout zoomé un sur deux)
for a, b_ in ((23, 30), (31, 33), (34, 34), (35, 37), (38, 40), (41, 44), (45, 50), (51, 54), (55, 55), (56, 59)):
    c.norm(a, b_, y=1170, size=52, width=900); c.sfx("textpop", t(a))
c.emph(60, 69, layout=[("s", 60, 66), ("b", 67, 69)], size=116, small=48, y=1150)          # ET COMME ÇA, IL Y EN A / PLUS D'UNE TRENTAINE
B.big_counter(c, c.cam, t(67) - 0.05, 0.6, 30, y=520, size=230, prefix="+", suffix="", sub="demandes", sub_t=t(68), t1=seg(3))
c.punch(t(67), 1.06, sfx=False); B.shake(c, t(67) + 0.6, 8)

# ───────────── « Et là, vous allez peut-être me dire : « C'est bien Rayan, mais Signé, c'est uniquement pour la construction de maison ? » »
c.flash(seg(3), 0.4, 0.24); c.sfx("whoosh", seg(3), -2)
c.emph(70, 76, layout=[("s", 70, 72), ("b", 73, 76)], size=110, y=1160)                     # ET LÀ, VOUS ALLEZ / PEUT-ÊTRE ME DIRE :
c.sfx("cutzoom", seg(4))
c.cam.hide_captions(seg(4), seg(5))                            # la bulle d'objection tient lieu de sous-titre (texte exact)
B.comment_bubble(c, c.cam, seg(4) + 0.03, seg(5), "C'est bien Rayan, mais Signé, c'est uniquement pour la construction de maison ?",
                 y=1060, who="Vous, peut-être", hard_out=True, wrap=True)
B.icon(c, c.cam, "house", 885, 640, 150, t(85) - 0.05, seg(5), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ───────────── « Eh bien non ! » (plan serré, tampon)
c.flash(seg(5), 0.35, 0.2); c.sfx("cutzoom", seg(5))
c.emph(89, 91, layout=[("s", 89, 90), ("b", 91, 91)], size=170, y=1160)                     # EH BIEN / NON !
B.shake(c, t(91) + 0.02, 16); c.sfx("impact", t(91), -3); c.sfx("hit", t(91) + 0.02, -2)   # (le tampon du kit porte une coche : pas pour un « NON »)
c.punch(t(91), 1.08, sfx=False)

# ───────────── le vrai devis de rénovation (recadré sur le total) : « Et donc ici, voici un autre devis généré grâce à un autre système… »
c.flash(seg(6), 0.45, 0.26); c.sfx("whoosh", seg(6), -2); c.sfx("shutter", seg(6) + 0.01)
SCR = c.uid("scr")                                             # voile sombre derrière le texte (papier blanc)
c.add(f'<div id="{SCR}" style="position:absolute;left:0;top:300px;width:1080px;height:640px;z-index:19;opacity:0;'
      f'background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.6) 20%,rgba(0,0,0,.6) 80%,rgba(0,0,0,0))"></div>',
      f'tl.fromTo("#{SCR}",{{opacity:0}},{{opacity:1,duration:0.25}},{seg(6) + 0.05:.3f});tl.to("#{SCR}",{{opacity:0,duration:0.2}},{seg(7) - 0.2:.3f});')
c.emph(92, 99, layout=[("s", 92, 97), ("b", 98, 99)], size=112, small=46, y=600)            # ET DONC ICI, VOICI UN AUTRE / DEVIS GÉNÉRÉ
c.emph(100, 114, layout=[("s", 100, 104), ("s", 105, 113), ("b", 114, 114)], size=120, small=42, y=600)   # GRÂCE À UN AUTRE SYSTÈME, / … / RÉNOVATION.
B.chips(c, c.cam, [(t(114) - 0.05, "wrench", "Rénovation")], seg(7), y=830)
B.focus_frame(c, c.cam, t(98) - 0.05, seg(7), x=40, y=940, w=1000, h=230, label=None)

# ───────────── « Et ce n'est pas un hasard. » / « Le mot Signé vient justement de notre philosophie : »
c.flash(seg(7), 0.4, 0.24); c.sfx("whoosh", seg(7), -2)
c.emph(115, 120, layout=[("s", 115, 118), ("b", 119, 120)], size=128, y=1160, strike={120: t(120) + 0.3})   # ET CE N'EST PAS / UN HASARD.
B.icon(c, c.cam, "dice", 885, 640, 140, t(119) - 0.05, seg(8), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
c.sfx("cutzoom", seg(8))
c.emph(121, 128, layout=[("s", 121, 122), ("b", 123, 123), ("s", 124, 128)], size=124, small=46, y=1150)   # LE MOT / SIGNÉ / VIENT JUSTEMENT DE NOTRE PHILOSOPHIE :
B.signature(c, c.cam, t(123) - 0.02, seg(9), cx=895, cy=640, w=220)

# ───────────── carte : « accompagner nos partenaires bien au-delà de la simple génération de prospects, jusqu'à l'obtention de véritables
#               consultations et à la signature de leur devis » — le parcours en trois étapes
with c.card(SB[9], SB[11]) as k:
    k.emph(129, 139, layout=[("s", 129, 131), ("s", 132, 136), ("b", 137, 139)], size=74, small=40, y=400)   # … / GÉNÉRATION DE PROSPECTS,
    k.emph(140, 151, layout=[("s", 140, 141), ("b", 142, 144), ("s", 145, 147), ("b", 148, 151)], size=66, small=40, y=400)   # … / SIGNATURE DE LEUR DEVIS.
    B.journey(c, k, [(t(137) - 0.05, "lead", "Prospects", None), (t(143) - 0.05, "calendar", "Consultations", "véritables"),
                     (t(148) - 0.05, "pen", "Devis signé", None)], k.t1, x=170, y0=660, gap=220)
c.sfx("riser_short", seg(9) - 0.02); c.sfx("whoosh", seg(9)); c.sfx("shutter", seg(9) + 0.01); c.sfx("bass", seg(9), -4)
c.sfx("whoosh", seg(11), -2)

# ───────────── « Parce qu'au fond, notre objectif n'est pas de vous ramener 50 contacts qui ne vous rapporteront rien. »
c.emph(152, 158, layout=[("s", 152, 154), ("b", 155, 158)], size=110, y=1160)               # PARCE QU'AU FOND, / NOTRE OBJECTIF N'EST PAS
B.icon(c, c.cam, "users", 885, 640, 150, t(161) - 0.05, seg(12), sfx=("pop", -2), sw=2.0, hard_out=True)
B.red_slash(c, c.cam, t(167), seg(12), 885, 640, 190)
c.emph(159, 168, layout=[("s", 159, 161), ("b", 162, 163), ("s", 164, 168)], size=120, y=1160, strike={168: t(168) + 0.3})   # DE VOUS RAMENER / 50 CONTACTS / QUI NE VOUS RAPPORTERONT RIEN.

# ───────────── carte : « Notre objectif, c'est de vous aider à développer un système d'acquisition prédictible, capable de vous apporter
#               de vrais projets et de nouvelles opportunités commerciales » — le flux régulier
with c.card(SB[12], SB[15]) as k:
    k.emph(169, 180, layout=[("s", 169, 175), ("b", 176, 178), ("s", 179, 180)], size=84, small=40, y=410)   # … / DÉVELOPPER UN SYSTÈME / D'ACQUISITION PRÉDICTIBLE,
    B.pipeline(c, k, t(178) - 0.05, 0.42, k.t1, n=5, y=860, icon_name="doc")
    k.emph(181, 192, layout=[("s", 181, 184), ("b", 185, 187), ("s", 188, 192)], size=96, small=42, y=1160)   # CAPABLE DE VOUS APPORTER / DE VRAIS PROJETS / ET DE NOUVELLES OPPORTUNITÉS COMMERCIALES
c.sfx("riser_short", seg(12) - 0.02); c.sfx("whoosh", seg(12)); c.sfx("shutter", seg(12) + 0.01); c.sfx("bass", seg(12), -4)
c.sfx("whoosh", seg(15), -2)

# ───────────── « Alors, si vous souhaitez comprendre quel type de système… comment nous accompagnons… quels résultats… »
c.emph(193, 205, layout=[("s", 193, 197), ("b", 198, 201), ("s", 202, 205)], size=104, small=46, y=1150)   # … / QUEL TYPE DE SYSTÈME / NOUS METTONS EN PLACE,
c.sfx("cutzoom", seg(16))
c.emph(206, 219, layout=[("s", 206, 210), ("b", 211, 213), ("s", 214, 219)], size=104, small=44, y=1150)   # COMMENT NOUS ACCOMPAGNONS NOS PARTENAIRES / ET QUELS RÉSULTATS / …
for q, (i, ic) in enumerate(((198, "gear"), (206, "users"), (212, "chart"))):
    B.icon(c, c.cam, ic, 885, 480 + 165 * q, 130, t(i) - 0.05, seg(17), draw=True, sfx=("write", -3 - q), sw=2.0, hard_out=True)

# ───────────── APPEL À L'ACTION (face caméra) : le formulaire, puis Rayan qui appelle
c.sfx("cutzoom", seg(17))
c.cam.hide_captions(seg(17), t(226) + 0.35)                          # le formulaire tient lieu de sous-titre : REMPLISSEZ LE FORMULAIRE JUSTE EN DESSOUS
B.lead_form(c, seg(17) + 0.02, t(221), t(225) + 0.1, c.dur, y=1090, w=560, fields=(("Nom", "Votre nom"), ("Téléphone", "06 •• •• •• ••")), out=t(226) + 0.35)
B.incoming_call(c, seg(18) + 0.02, c.dur, y=300)
c.sfx("cutzoom", seg(18))
c.emph(226, 229, layout=[("s", 226, 228), ("b", 229, 229)], size=104, y=1160)               # JE VOUS APPELLERAI / PERSONNELLEMENT
c.emph(230, 234, layout=[("s", 230, 232), ("b", 233, 234)], size=120, y=1160, until=c.dur)  # POUR VOUS EXPLIQUER / TOUT CELA.

# ───────────── couche de bruitages discrets
for i in (3, 7, 12, 20, 67, 73, 91, 98, 114, 119, 123, 155, 162, 198, 211, 229, 233): c.sfx("swoosh", t(i) + 0.03, -3)
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « Eh bien NON ! »)
c.cam_moves(intro=1.2)
DROP = t(91)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
