#!/usr/bin/env python3
"""Les Maisons de Demain — pub 02 « Script #7 : rénovation, un seul pilote » (script.md). Voix : Edward (Epidemic Voices, fr),
   voix/p02_un_seul_pilote.Edward.mp3 montée par kit_motion/voix_ia.py (words.json = voix/p02_un_seul_pilote.affiche.txt).
   usage (racine) : work/.venv/bin/python "client Rayan/Maison de demain /pubs/p02_un_seul_pilote/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, A, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, MUSIQUES
AS = lambda f, **k: A(f"Les Maisons De Demain Assets/{f}", **k)
ATELIER = AS("video - realisation en cours ,_.mov", key="atelier")
DALLE = AS("chantier marignane , coulage de la dalle_.mov", key="dalle")

# ---- accroche : les mêmes garanties, peu les tiennent, dix artisans -------------------------------------------------------------
P.b(0, S["chantier"], inn=S.get("chantier_in", 0.0), pages=[(0, 1), (2, 5), (6, 9)], big={1, 5, 9}, c0=S.get("chantier_c0", (0.5, 0.5, 1.0)))
P.b(10, S["timelapse"], inn=S.get("timelapse_in", 0.0), pages=[(10, 12), (13, 18), (19, 25)], big={12, 18, 25},
    c0=S.get("timelapse_c0", (0.5, 0.5, 1.0)))                                                                  # un chantier mené jusqu'au bout
P.c(26, "metiers", mode="file", title=P.rows((26, 28, 72), (29, 31, 96), alert={29}), tin=tw(28) - 0.1, tq=tw(31), cy=1180)

# ---- le problème : multiplier les artisans = multiplier les retards -----------------------------------------------------------
P.c(32, "planning", wipe=True, title=P.rows((32, 34, 72), (35, 38, 84), alert={38}), tpan=tw(33), tslip=tw(36), py=830)
P.b(39, MK(39803), inn=3.0, pages=[(39, 42), (43, 45), (46, 48)], big={45, 48}, c0=(0.5, 0.45, 1.0))           # personne n'est responsable
P.b(49, MK(10452), inn=3.5, pages=[(49, 53), (54, 57), (58, 59)], big={53, 57, 59}, c0=(0.4, 0.5, 1.0))                # c'est vous qui appelez tout le monde

# ---- appel intermédiaire --------------------------------------------------------------------------------------------------------
P.c(60, "cta", wipe=True, title=P.rows((60, 61, 84), (65, 69, 60), box={69}), tbtn=tw(62), tclick=tw(64) + 0.05, tdoc=tw(67),
    tstamp=tw(69), by=740, chips=[dict(text="un seul interlocuteur", x=250, y=1420, t=tw(72), check=True, cls="nuit")])
P.said(62, 64); P.said(70, 77)

# ---- l'agitation : chantier éclaté, semaines perdues, finitions, budget -------------------------------------------------------
P.c(78, "metiers", mode="chaos", wipe=True, title=P.rows((78, 80, 84), (81, 85, 60), alert={80}), tin=tw(79), tlink=tw(81), tbreak=tw(83), cy=1180)
P.c(86, "agenda", title=P.rows((86, 89, 72), (90, 92, 60), alert={89}), tcal=tw(86), py=930, month="VOTRE CHANTIER",
    weeks=dict(rows=[1, 2], t=tw(88), step=0.25, text="semaine"))
P.c(93, "finitions", title=P.rows((93, 94, 96), (95, 100, 60), alert={97}), tgrid=tw(93), tbad=tw(97), py=820)
P.c(101, "budget", title=P.rows((101, 105, 80), (106, 112, 52), alert={105}), tpan=tw(101) + 0.05, tover=tw(104), by=760)
P.sfx("riser", t(113) - 0.05, -5)

# ---- la solution : Les Maisons de Demain ----------------------------------------------------------------------------------------
P.c(113, "logo", wipe=True, dark=True, tlogo=tw(114) - 0.1, nosfx=True, ly=760); P.said(113, 117)
P.b(118, ATELIER, inn=11.0, pages=[(118, 121), (122, 125)], big={120, 125}, c0=(0.5, 0.36, 1.62), c1=(0.5, 0.36, 1.7))
P.c(126, "frise", title=P.rows((126, 131, 72), box={128, 131}), a="1er jour", b="réception", ica="calendrier", icb="cle",
    ta=tw(127), tb=tw(131), fy=1150)
P.c(132, "chiffre", title=P.rows((132, 133, 96), box={133}), to=3, unit="jours", ring=True, tnum=tw(133) + 0.05, dnum=0.3, cy=1100)
P.said(134, 135)
P.c(136, "agenda", title=P.rows((136, 138, 72), (139, 142, 72), box={139, 140}), tcal=tw(136), py=930, month="VOTRE CHANTIER",
    marks=[dict(r=1, k=1, kind="sign", t=tw(137), text="signature"), dict(r=3, k=1, kind="ok", t=tw(140) + 0.3, text="démarrage")],
    arc=dict(**{"from": [1, 1], "to": [3, 1]}, t=tw(139), text="2 semaines"))
P.c(143, "sceau", title=P.rows((143, 144, 72), (145, 146, 56), (147, 149, 56), box={144}), tseal=tw(143) + 0.05, cy=1160,
    ring="GARANTIES · DÉCENNALE · RGE · DOMMAGE-OUVRAGE ·", mid="ASSURÉ", icon="bouclier", msize=64)
P.c(150, "metiers", mode="hub", title=P.rows((150, 152, 84), (153, 158, 56), box={152}), tin=tw(150), thub=tw(152), cy=1180)

# ---- la transition --------------------------------------------------------------------------------------------------------------
P.c(159, "question", title=P.rows((159, 163, 60), (164, 168, 64), (169, 173, 64), box={173}), tq=tw(164), qy=1120)

# ---- la preuve : 40 ans, Éguilles, la pétanque, la voiturette -----------------------------------------------------------------
PINS = ["eguilles", "marignane", "istres", "fos", "sausset", "boucbelair", "marseille", "venelles"]
P.c(174, "carte", wipe=True, title=P.rows((174, 178, 72), (179, 181, 60), box={176, 177}), tmap=tw(174) + 0.05, tzone=tw(179),
    zoneFill=P.theme("or"), mx=90, **P.zone(vb=(620, 660, 1300, 920), mw=900, my=860,
    pins=[dict(where=w, t=tw(177) + k * 0.11, text="éguilles" if w == "eguilles" else None) for k, w in enumerate(PINS)]))
P.b(182, AS("terrasse et espaces verts sur eguilles (1).jpg"), pages=[(182, 187), (188, 191), (192, 196)], big={187, 191, 196}, pin="éguilles",
    c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.07),
    seq=[dict(i=188, src=AS("terrasse (2).jpg"), pin="éguilles · 2025", c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.07))])
P.c(197, "propriete", title=P.rows((197, 202, 52), (203, 209, 52), (210, 220, 44), box={207, 209, 214}), tplan=tw(197), tparcelle=tw(201),
    tpetanque=tw(208), photo=P.photo(AS("terrain de boules.jpg"), w=1200), tcart=tw(213), tcart_fin=tw(220), py=900)      # le vrai terrain du client

# ---- appel final ----------------------------------------------------------------------------------------------------------------
P.c(221, "cta", wipe=True, title=P.rows((221, 222, 84), (226, 230, 60), box={230}), tbtn=tw(223), tclick=tw(225) + 0.05, tdoc=tw(228),
    tstamp=tw(230), by=740, chips=[dict(text="sous 3 jours", x=360, y=1420, t=tw(231), check=True, cls="nuit")])
P.said(223, 225); P.said(231, 233)
P.c(234, "calendrier", title=P.rows((234, 239, 64), (240, 241, 72), box={238, 239}), tcal=tw(235), tslots=tw(238),
    slots=[[0, 2], [1, 4], [2, 1], [3, 5]], month="CHANTIERS EN COURS", py=900)
P.b(242, DALLE, inn=6.4, pages=[(242, 247), (248, 250)], big={247, 250}, c0=(0.5, 0.5, 1.0))
P.c(251, "fin", title=P.rows((251, 255, 56), (256, 263, 52), alert={261}, top=700), tlogo=tw(251) - 0.1, tbtn=tw(257), tclick=tw(263) - 0.1,
    by=1020, ly=330, tdevis=tw(263) + 0.15)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(113) - 0.12, MUSIQUES["p02"]) if MUSIQUES.get("p02") else None)
