#!/usr/bin/env python3
"""Les Maisons de Demain — pub 01 « Script #6 : rénovation rapide, date de démarrage ferme » (script.md). Voix : Edward (Epidemic
   Voices, fr), voix/p01_date_ferme.Edward.mp3 montée par kit_motion/voix_ia.py (words.json = voix/p01_date_ferme.affiche.txt).
   usage (racine) : work/.venv/bin/python "client Rayan/Maison de demain /pubs/p01_date_ferme/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, A, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, MUSIQUES                                                           # plans libres de droits (Mixkit « Free ») et musiques retenus
AS = lambda f, **k: A(f"Les Maisons De Demain Assets/{f}", **k)
ATELIER = AS("video - realisation en cours ,_.mov", key="atelier")                     # l'équipe fabrique les maisons (texte incrusté en bas : cadré au-dessus)
DALLE = AS("chantier marignane , coulage de la dalle_.mov", key="dalle")              # coulage de la dalle à Marignane

# ---- accroche : un projet de rénovation… qui tient une date de démarrage ------------------------------------------------------
P.b(0, S["reno"], inn=S.get("reno_in", 0.0), pages=[(0, 3)], big={3}, c0=S.get("reno_c0", (0.5, 0.5, 1.0)))   # vidéo : on ouvre en mouvement
P.said(4, 9)
for k, (w, ic, x, y) in enumerate([(4, "cuisine", 80, 1340), (5, "bain", 520, 1340), (8, "toit", 80, 1460), (9, "facade", 520, 1460)]):
    txt = {4: "cuisine", 5: "salle de bain", 8: "toiture", 9: "façade"}[w]
    P.chip(txt, tw(w), P.cut(10) - 0.02, x, y, ic=ic, cls=("or" if k % 2 else "nuit") + " grand")
P.b(10, S["artisan"], inn=S.get("artisan_in", 0.0), pages=[(10, 12), (13, 18)], big={18}, c0=S.get("artisan_c0", (0.5, 0.5, 1.0)))
P.c(19, "agenda", title=P.rows((19, 25, 60), (26, 29, 84), box={27, 29}), tcal=tw(20), py=930, month="VOTRE CHANTIER",
    marks=[dict(r=2, k=3, kind="ok", t=tw(27), text="démarrage")])

# ---- le problème : un prix, jamais une date ; le projet attend ; les devis s'accumulent ; repoussé -----------------------------
P.b(30, MK(4517), inn=1.0, wipe=True, pages=[(30, 33), (34, 35)], big={33}, c0=(0.42, 0.5, 1.0))           # les devis étalés sur la table
P.c(36, "devis", title=P.rows((36, 38, 84), (39, 44, 60), alert={39}), tdoc=tw(36), tprix=tw(38), tdate=tw(41), py=760)
P.b(45, MK(28901), inn=1.5, pages=[(45, 47), (48, 52)], big={50}, c0=(0.5, 0.5, 1.0))                          # le sablier : en attente
P.c(53, "devis", mode="pile", title=P.rows((53, 55, 84), (56, 57, 96), alert={56, 57}), drops=[tw(54) - 0.1, tw(55), tw(55) + 0.3],
    tq=tw(56), py=760)
P.c(58, "agenda", title=P.rows((58, 64, 50), (65, 71, 60), alert={68}), tcal=tw(58), py=960, month="VOTRE CHANTIER",
    move=dict(cells=[[1, 1, tw(63)], [1, 5, tw(68)], [2, 3, tw(69)], [3, 1, tw(71)]], text="démarrage", late="repoussé", tlate=tw(68) + 0.4))

# ---- appel intermédiaire --------------------------------------------------------------------------------------------------------
P.c(72, "cta", wipe=True, title=P.rows((72, 73, 84), (77, 81, 60), box={81}), tbtn=tw(74), tclick=tw(76) + 0.05, tdoc=tw(79),
    tstamp=tw(81), by=740, chips=[dict(text="date de démarrage ferme", x=230, y=1420, t=tw(84), check=True, cls="nuit")])
P.said(74, 76); P.said(82, 87)

# ---- l'agitation : chaque semaine d'attente --------------------------------------------------------------------------------------
P.b(88, MK(28902), inn=1.0, wipe=True, pages=[(88, 90)], big={90}, c0=(0.5, 0.5, 1.0))                     # le réveil : chaque semaine d'attente
P.c(91, "duo", title=P.rows((91, 95, 64), (96, 100, 72), alert={99, 100}), items=[
    dict(text="cuisine", ic="cuisine", ok=False, x=90, y=900, t=tw(93), tmark=tw(99)),
    dict(text="salle de bain", ic="bain", ok=False, x=560, y=900, t=tw(97), tmark=tw(100))])
P.c(101, "budget", mode="bloque", title=P.rows((101, 105, 80), (106, 109, 56), alert={105}), tpan=tw(101) + 0.05, tlock=tw(105), by=760)
P.b(110, MK(4701), inn=2.0, pages=[(110, 112), (113, 116), (117, 120)], big={112, 116, 120}, c0=(0.68, 0.45, 1.0))                     # l'homme découragé
P.sfx("riser", t(121) - 0.05, -5)

# ---- la solution : Les Maisons de Demain ----------------------------------------------------------------------------------------
P.c(121, "logo", wipe=True, dark=True, tlogo=tw(122) - 0.1, nosfx=True, ly=760); P.said(121, 125)
P.b(126, ATELIER, inn=11.0, pages=[(126, 129), (130, 133)], big={133}, c0=(0.5, 0.36, 1.62), c1=(0.5, 0.36, 1.7))   # leur équipe à l'atelier
P.c(134, "frise", title=P.rows((134, 139, 72), box={136, 139}), a="1er jour", b="réception", ica="calendrier", icb="cle",
    ta=tw(135), tb=tw(139), fy=1150)
P.c(140, "chiffre", title=P.rows((140, 141, 96), box={141}), to=3, unit="jours", ring=True, tnum=tw(141) + 0.05, dnum=0.3, cy=1100)
P.said(142, 143)
P.c(144, "agenda", title=P.rows((144, 146, 72), (147, 150, 72), box={147, 148}), tcal=tw(144), py=930, month="VOTRE CHANTIER",
    marks=[dict(r=1, k=1, kind="sign", t=tw(145), text="signature"), dict(r=3, k=1, kind="ok", t=tw(148) + 0.3, text="démarrage")],
    arc=dict(**{"from": [1, 1], "to": [3, 1]}, t=tw(147), text="2 semaines"))
P.c(151, "sceau", title=P.rows((151, 152, 84), (153, 154, 64), box={152}), tseal=tw(151) + 0.05, cy=1120,
    ring="GARANTIE DÉCENNALE · RGE · DOMMAGE-OUVRAGE ·", mid="ASSURÉ", icon="bouclier", msize=64)
P.c(155, "metiers", mode="hub", title=P.rows((155, 157, 84), (158, 162, 56), box={157}), tin=tw(155), thub=tw(157), cy=1180)
P.b(163, AS("construction villa + piscine sanary sur mer.jpg"), pages=[(163, 169)], big={167}, pin="sanary-sur-mer",
    c0=(0.5, 0.55, 1.0), c1=(0.5, 0.52, 1.08))                                         # une seule image (1,3 s) : deux images y restaient < 0,6 s

# ---- la transition --------------------------------------------------------------------------------------------------------------
P.c(170, "question", title=P.rows((170, 174, 60), (175, 179, 72), (180, 185, 56), box={179}), tq=tw(175), qy=1120)

# ---- la preuve : 40 ans dans les Bouches-du-Rhône, Éguilles ---------------------------------------------------------------------
PINS = ["eguilles", "marignane", "istres", "fos", "sausset", "boucbelair", "marseille", "venelles"]
P.c(186, "carte", wipe=True, title=P.rows((186, 190, 72), (191, 193, 60), box={188, 189}), tmap=tw(186) + 0.05, tzone=tw(191),
    zoneFill=P.theme("or"), mx=90, **P.zone(vb=(620, 660, 1300, 920), mw=900, my=860,
    pins=[dict(where=w, t=tw(189) + k * 0.11, text="éguilles" if w == "eguilles" else None) for k, w in enumerate(PINS)]))
P.b(194, AS("terrasse et espaces verts sur eguilles (1).jpg"), pages=[(194, 198), (199, 202)], big={198, 202}, pin="éguilles",
    c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.07),
    seq=[dict(i=199, src=AS("terrasse (2).jpg"), pin="éguilles · 2025", c0=(0.45, 0.5, 1.0), c1=(0.48, 0.5, 1.07))])
P.c(203, "coches", title=P.rows((203, 205, 84), top=520), items=[
    dict(text="budget", ic="euro", y=780, h=170, t=tw(207)), dict(text="délai", ic="horloge", y=990, h=170, t=tw(210))])
P.said(206, 210)

# ---- appel final ----------------------------------------------------------------------------------------------------------------
P.c(211, "cta", wipe=True, title=P.rows((211, 212, 84), (216, 220, 60), box={220}), tbtn=tw(213), tclick=tw(215) + 0.05, tdoc=tw(218),
    tstamp=tw(220), by=740, chips=[dict(text="sous 3 jours", x=360, y=1420, t=tw(221), check=True, cls="nuit")])
P.said(213, 215); P.said(221, 223)
P.c(224, "calendrier", title=P.rows((224, 229, 64), (230, 231, 72), box={228, 229}), tcal=tw(225), tslots=tw(228),
    slots=[[0, 2], [1, 4], [2, 1], [3, 5]], month="CHANTIERS EN COURS", py=900)
P.b(232, DALLE, inn=6.4, pages=[(232, 237), (238, 240)], big={237, 240}, c0=(0.5, 0.5, 1.0))                     # le coulage de la dalle, leur chantier
P.c(241, "fin", title=P.rows((241, 245, 56), (246, 251, 64), box={249}, top=700), tlogo=tw(241) - 0.1, tbtn=tw(247), tclick=tw(251) - 0.1,
    by=1020, ly=330, tdevis=tw(251) + 0.15)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(121) - 0.12, MUSIQUES["p01"]) if MUSIQUES.get("p01") else None)
