#!/usr/bin/env python3
"""SCH Avocat (Maître Sihem Chaib Hidouci) — pub 03 « Le couple et le dossier » : voix enregistrée « Siham 3.m4a », montée par
   kit_diag/voix.py (voix.json), mots : kit_diag/mots.py.
   Récit : un couple marié, des projets, un dossier qui bloque, la vie en pause -> l'avocate, 30 minutes, les étapes, l'appel.
   usage (racine) : work/.venv/bin/python "avocat /pubs/p03_couple/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "client Rayan", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw, e = P.t, P.tw, P.e
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import MK, MUSIQUES

# ---- accroche : une vie de famille (vidéo en mouvement) -------------------------------------------------------------------------
P.b(0, MK(4661), inn=1.0, pages=[(0, 3), (4, 8)], big={3, 8}, c0=(0.5, 0.5, 1.0), c1=(0.52, 0.5, 1.06))      # main dans la main, en ville
P.b(9, MK(939), inn=3.0, pages=[(9, 11)], big={11}, c0=(0.5, 0.55, 1.0), c1=(0.5, 0.55, 1.07))                 # silhouettes au coucher du soleil
P.b(12, MK(4624), inn=2.0, pages=[(12, 14), (15, 24)], big={14, 23}, c0=(0.5, 0.5, 1.0), c1=(0.52, 0.5, 1.08))   # les mains qui se prennent
P.b(25, MK(5204), inn=2.5, pages=[(25, 28)], big={28}, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.06))             # le mariage, l'alliance
P.b(29, MK(42127), inn=0.6, pages=[(29, 36), (37, 38)], big={33, 38}, c0=(0.4, 0.5, 1.0), c1=(0.45, 0.5, 1.06))  # les cartons : un appartement
P.b(39, MK(4858), inn=4.0, pages=[(39, 40), (41, 43)], big={40, 43}, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.06))   # une vie tranquille

# ---- le dossier qui bloque -------------------------------------------------------------------------------------------------------
P.c(44, "coches", wipe=True, title=P.rows((44, 49, 96), box={49}, top=420), items=[
    dict(text="justificatifs à fournir", ic="document", y=700, h=170, t=tw(51), mark="attente", size=42),
    dict(text="rendez-vous à obtenir", ic="calendrier", y=900, h=170, t=tw(55), mark="non", size=42),
    dict(text="courriers en attente", ic="enveloppe", y=1100, h=170, t=tw(59), mark="attente", size=42)])
P.said(50, 62)
P.c(63, "recherche", nobar=True, title=P.rows((63, 67, 76), box={67}, top=440), sy=760, items=[
    dict(t=tw(63) + 0.05, src="une réponse", ic="enveloppe", dit="Votre dossier est complet.", verdict="ok"),
    dict(t=tw(65), src="une autre", ic="enveloppe", dit="Il manque une pièce.", verdict="non")], tclash=tw(67))
P.c(68, "agenda", title=P.rows((68, 72, 64), (73, 82, 56), box={82}, top=400), tcal=t(68), py=880, month="SANS RÉPONSE",
    weeks=dict(rows=[0, 1, 2, 3], t=tw(70), step=0.3, text="semaine"))

# ---- ce qu'ils ressentent -----------------------------------------------------------------------------------------------------
P.b(83, MK(42979, look="nuit"), inn=2.0, pages=[(83, 87), (88, 93)], big={87, 93}, c0=(0.55, 0.45, 1.0), c1=(0.55, 0.45, 1.07))   # le couple éprouvé
P.b(94, MK(42973, look="nuit"), inn=1.0, pages=[(94, 96), (97, 101), (102, 106)], big={96, 99, 106}, c0=(0.6, 0.45, 1.0), c1=(0.6, 0.45, 1.07))
P.sfx("riser", t(107) - 0.05, -6)

# ---- l'avocate -----------------------------------------------------------------------------------------------------------------
P.c(107, "logo", wipe=True, dark=True, tlogo=tw(107) - 0.1, nosfx=True, ly=470, title=P.rows((107, 110, 84, "citation"), top=1150))
IDF = P.zone(vb=(590, 700, 1730, 1390), mw=980, my=820, pins=[dict(where="paris", t=tw(117), text="barreau de paris")])
P.c(111, "carte", title=P.rows((111, 113, 64), (114, 118, 64), box={118}, top=420), tmap=t(111) - 0.05, tzone=tw(116), zoneFill=P.theme("or"), mx=50, **IDF)
P.c(119, "chiffre", title=P.rows((122, 125, 72), box={125}, top=440), to=30, unit="min", ring=True, tnum=tw(119), dnum=0.45, cy=1120)
P.said(119, 121)
P.c(126, "jalons", title=P.rows((126, 127, 80), top=440), py=820, step=330, items=[
    dict(ic="personne", big="Votre situation", small="expliquée", t=tw(128), size=80),
    dict(ic="fleche", big="Les prochaines", small="étapes", t=tw(133), size=80)])
P.said(128, 135)
P.c(136, "coches", items=[
    dict(text="au cabinet", ic="cabinet", y=700, h=170, t=tw(136)), dict(text="en visio", ic="visio", y=900, h=170, t=tw(138)),
    dict(text="par téléphone", ic="tel", y=1100, h=170, t=tw(140))])
P.said(136, 142)

# ---- l'appel ---------------------------------------------------------------------------------------------------------------------
P.c(143, "chiffre", title=P.rows((143, 145, 76), top=440), to=120, unit="€", tnum=tw(145), dnum=0.45, cy=1080)
P.said(146, 148)
P.c(149, "cta", wipe=True, title=P.rows((149, 150, 96), (151, 154, 72), top=480), tbtn=tw(149) + 0.05, tclick=tw(152), by=900)
P.c(155, "fin", title=P.rows((155, 161, 64, "citation"), top=980), tlogo=tw(155) - 0.1, tbtn=tw(158), tclick=tw(161) + 0.3, by=1240, ly=300)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(107) - 0.12, MUSIQUES["p03"]) if MUSIQUES.get("p03") else None)
