#!/usr/bin/env python3
"""T&T Construction — pub 01 « Créa 1 : rénover, c'est un investissement » (script.md, 1re créa). Voix : Edward (Epidemic Voices, fr),
   voix/p01_investissement.Edward.mp3 montée par kit_motion/voix_ia.py (words.json = texte affiché, voix/p01_investissement.affiche.txt).
   usage (racine) : work/.venv/bin/python "client Rayan/T&T/pubs/p01_investissement/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan, A, MK
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import S, MUSIQUES                                                           # plans libres de droits (Mixkit « Free ») et musiques retenus
LP = lambda n: A(f"T&T Assets/PHOTO T&T/PHOTO/IMG_{n}.MOV", key=f"live{n}")          # Live Photos de T&T (1,3 à 2,8 s, vidéo verticale)
PH = lambda f, **k: A(f"T&T Assets/PHOTO T&T/PHOTO/{f}", **k)                          # photos de T&T (3024×4032 ; jamais celles au filigrane Galaxy)

# ---- accroche : propriétaire en Occitanie, rénover = investir ---------------------------------------------------------------
P.b(0, LP(2194), inn=0.0, pages=[(0, 3), (4, 5)], big={3, 5}, c0=(0.5, 0.5, 1.0), pin="occitanie")              # leur équipe au travail sur la dalle (vidéo)
P.b(6, PH("RENOVATION FACADE SUR RUE AVANT.jpg"), pages=[(6, 11), (12, 18)], big={11, 18}, c0=(0.42, 0.45, 1.0), c1=(0.42, 0.44, 1.05),
    seq=[dict(i=12, src=PH("RENOVATION FACADE 2.PNG.jpg"), c0=(0.45, 0.5, 1.0), c1=(0.45, 0.48, 1.08), xf=10)])          # une façade à reprendre -> leur grange rénovée
P.c(19, "duo", title=P.rows((19, 22, 72), (23, 25, 80), box={22}), items=[
    dict(text="investissement", ic="valeur", ok=True, x=90, y=880, t=tw(21), tmark=tw(22) + 0.1),
    dict(text="dépense", ic="euro", ok=False, x=560, y=880, t=tw(23), tmark=tw(25))])
P.b(26, PH("création d_escalier en pierre après réalisation.jpg"), pages=[(26, 32)], big={31},
    c0=(0.5, 0.55, 1.0), c1=(0.5, 0.5, 1.08))                                                                  # le travail bien fait : l'escalier en pierre

# ---- le problème : rénovation mal pensée, finitions, matériaux, valeur ------------------------------------------------------
P.c(33, "finitions", wipe=True, title=P.rows((33, 37, 64), (38, 42, 80), alert={42}), tgrid=tw(34), tbad=tw(41), py=820)
P.c(43, "fissure", title=P.rows((43, 48, 84), alert={47, 48}), twall=tw(43), tcrack=tw(45), py=860)
P.c(49, "courbe", title=P.rows((49, 58, 60), (59, 62, 64), alert={58}), tpan=tw(49), tline=tw(55), tbars=tw(60), py=880,
    lineText="valeur du bien", barText="budget engagé")

# ---- appel intermédiaire : valoriser vraiment votre bien -------------------------------------------------------------------
P.c(63, "courbe", wipe=True, mode="monte", title=P.rows((63, 67, 56), (68, 76, 60), box={73}), tpan=tw(63), tbars=tw(65),
    tline=tw(72), py=880, lineText="valeur du bien", barText="votre projet")
P.c(77, "cta", title=P.rows((77, 78, 84), (82, 86, 60), box={86}), tbtn=tw(79), tclick=tw(81) + 0.05, tdoc=tw(84), tstamp=tw(86), by=760)
P.said(79, 81)

# ---- l'agitation : le chantier traîne, le devis grimpe, les corps de métier, payer deux fois -------------------------------
P.b(87, MK(28902), inn=1.0, wipe=True, pages=[(87, 93)], big={93}, c0=(0.5, 0.5, 1.0))           # le réveil : le temps qui passe
P.c(94, "facture", title=P.rows((94, 97, 84), (98, 101, 64), alert={97}), tdoc=tw(94), tadd=tw(97), py=760)
P.c(102, "metiers", mode="chaos", title=P.rows((102, 107, 64), (108, 111, 72), alert={110}), tin=tw(103), tlink=tw(106), tbreak=tw(110), cy=1160)
P.c(112, "duo", title=P.rows((112, 115, 96), box={114, 115}), items=[
    dict(text="argent", ic="euro", ok=False, x=90, y=880, t=tw(116), tmark=tw(117)),
    dict(text="tranquillité", ic="personne", ok=False, x=560, y=880, t=tw(119), tmark=tw(120))])
P.said(116, 120)
P.sfx("riser", t(121) - 0.05, -5)

# ---- la solution : T&T Construction -----------------------------------------------------------------------------------------
P.c(121, "logo", wipe=True, dark=True, tlogo=tw(122) - 0.1, nosfx=True, ly=560); P.said(121, 123)
P.c(124, "chiffre", title=P.rows((124, 128, 72), box={127, 128}), to=48, unit="h", ring=True, tnum=tw(130) - 0.05, dnum=0.55, cy=1100)
P.said(129, 131)
P.c(132, "sceau", title=P.rows((132, 134, 84), box={134}), tseal=tw(133), cy=1100, ring="GARANTIE DÉCENNALE · T&T CONSTRUCTION ·",
    mid="DÉCENNALE", icon="bouclier", msize=50)
P.b(135, LP(3732), inn=0.0, pages=[(135, 139), (140, 144)], big={137}, c0=(0.5, 0.5, 1.0),                  # le conducteur de travaux sur le chantier
    seq=[dict(i=140, src=LP(2197), c0=(0.5, 0.5, 1.0), xf=5)])
P.c(145, "metiers", mode="hub", title=P.rows((145, 147, 96), box={146}), tin=tw(145), thub=tw(146), cy=1160)

# ---- la transition : une belle rénovation, un chantier maîtrisé -------------------------------------------------------------
P.b(148, PH("0e4c8a10-3453-4608-8fe5-e069398b103e.jpg", key="maison_terrasse"), wipe=True, pages=[(148, 151), (152, 158)], big={157},
    c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07), seq=[dict(i=152, src=PH("CREATION DE MOUCHARABIEH 3.jpg"), c0=(0.5, 0.5, 1.0), c1=(0.5, 0.47, 1.07))])
P.c(159, "frise", title=P.rows((159, 162, 72), (163, 166, 96), box={162}), a="1er jour", b="livraison", ica="calendrier", icb="cle",
    ta=tw(161), tb=tw(166), fy=1080)

# ---- la preuve : le conducteur de travaux -----------------------------------------------------------------------------------
P.c(167, "jalons", wipe=True, title=P.rows((167, 170, 72), box={168}), py=760, step=250, items=[
    dict(ic="personne", big="18 ans", small="a démarré", t=tw(174)),
    dict(ic="grue", big="15 M€", small="chantier de 15 millions d'euros", t=tw(180)),
    dict(ic="hopital", big="7 ans", small="a piloté la rénovation", t=tw(187))])
P.said(171, 188)
P.b(189, S["hopital"], inn=S.get("hopital_in", 0.0), pages=[(189, 194), (195, 198), (199, 201)], big={196, 201}, c0=S["hopital_c0"], c1=S["hopital_c1"])
P.b(202, LP(2746), inn=0.0, pages=[(202, 206)], big={206}, c0=(0.5, 0.5, 1.0))                                 # la camionnette T&T en route : aucun rendez-vous lâché

# ---- appel final ------------------------------------------------------------------------------------------------------------
P.c(207, "calendrier", wipe=True, title=P.rows((207, 213, 64), (214, 215, 84), box={212, 213}), tcal=tw(208), tslots=tw(212),
    slots=[[0, 2], [1, 4], [2, 1]], tfull=tw(215), py=900)
P.c(216, "fin", title=P.rows((216, 217, 64), top=820), title2=P.rows((221, 225, 52), (226, 227, 64), box={225}, top=1150),
    tlogo=tw(216) - 0.1, tbtn=tw(218), tclick=tw(220) + 0.05, by=950, ly=300)
P.said(218, 220)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(121) - 0.12, MUSIQUES["p01"]) if MUSIQUES.get("p01") else None)
