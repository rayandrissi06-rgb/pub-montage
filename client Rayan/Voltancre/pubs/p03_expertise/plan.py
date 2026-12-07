#!/usr/bin/env python3
"""Voltancre — pub 03 « L'expertise qui rassure » (script 3 : direct et sélectif). Voix ENREGISTRÉE par l'utilisateur
   (voix off/voltancre_voix.m4a ; 1 phrase à réenregistrer : « et contrat de maintenance »). AUCUN asset du client : plans PEXELS
   (licence Pexels) et Mixkit « Free » ; cartes animées : logo et carton de fin ; la liste de la solution en puces ✔.
   usage (racine) : work/.venv/bin/python "client Rayan/Voltancre/pubs/p03_expertise/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import PX, MK, MUSIQUES, ancre, pages_optimales, PUCE_Y
ix = ancre(P)
Z = lambda x=0.5, y=0.5, a=1.0, b=1.06: dict(c0=(x, y, a), c1=(x, y, b))
SQ = lambda i, src, inn=1.0, x=0.5, y=0.5, a=1.0, b=1.05: dict(i=i, src=src, inn=inn, c0=(x, y, a), c1=(x, y, b), xf=4)

# ---- accroche : installation électrique, borne, tableau en Haute-Savoie ? -------------------------------------------------------------
P.b(0, PX(34572318), inn=0.3, **Z(0.55), pin="haute-savoie · genevois", big={ix("electrique"), ix("hautesavoie")},   # VIDÉO : il tire le câble au mur
    seq=[SQ(ix("borne"), PX(4817953), inn=2.5, x=0.68), SQ(ix("mise"), PX(28886877), x=0.45)])                         # la borne : elle branche ; le tableau : le technicien
P.b(ix("voici"), PX(18780266), inn=1.0, **Z(0.45), big={ix("electricien"), ix("surprise")})                   # choisir un électricien : le technicien, multimètre en main

# ---- la peur -----------------------------------------------------------------------------------------------------------------------
un = ix("un", apres=ix("surprise"))
P.b(un, MK(241), inn=2.0, wipe=True, **Z(0.38, 0.5, 1.0, 1.05), big={ix("flou")},                             # un devis flou : la feuille signée
    seq=[SQ(ix("du"), PX(4304754), inn=3.0), SQ(ix("personne"), MK(10452), inn=2.8, x=0.36, b=1.03)])        # du matériel douteux : il fume ; personne à appeler : elle appelle
P.b(ix("voila"), MK(4714), inn=1.0, **Z(0.66, 0.45, 1.0, 1.05), big={ix("peur"), ix("raison")})              # ce qui fait peur : elle s'inquiète

# ---- qui : Voltancre --------------------------------------------------------------------------------------------------------------
lg = ix("voltancre"); dx = ix("deux", apres=lg); qo = ix("qui", apres=dx); hb = ix("des", apres=qo)
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg) - 0.1, nosfx=True, ly=330,
    title=P.rows((dx, dx + 1, 64), (qo, hb - 1, 72), box={ix("30"), ix("ans")}, top=1000)); P.said(lg, dx - 1)   # « [VOLTANCRE] deux électrotechniciens / qui ont 30 ans de métier, »
P.b(hb, PX(5391403), inn=1.0, **Z(0.5), big={ix("reconnues")},                                               # des habilitations reconnues : il pose le luminaire
    seq=[SQ(ix("du", apres=hb), PX(6312477), a=1.0, b=1.08), SQ(ix("la", apres=hb), PX(9790139), x=0.6)])     # du matériel aux normes : la prise ; décennale, SAV : la voiture en charge
dv = ix("devis", apres=hb)
P.b(dv - 1, PX(9790000), inn=1.0, **Z(0.4), big={ix("instantane"), ix("jours")})                               # un devis instantané, 2 jours : la prise branchée, voyant vert

# ---- appel du début ----------------------------------------------------------------------------------------------------------------
vp = ix("votre"); cl = ix("cliquez"); e1 = ix("en", apres=cl)
P.b(vp, PX(19120572), inn=0.5, wipe=True, **Z(0.55), big={ix("defini")})                                       # votre projet est défini ? : la maison
P.chip("En savoir plus", tw(e1), t(ix("on", apres=cl)) - 0.1, 110, 820, cls="or grand", ic="fleche")

# ---- le problème -------------------------------------------------------------------------------------------------------------------
ov = ix("on", apres=cl)
P.b(ov, MK(2459), inn=1.0, wipe=True, **Z(0.45), big={ix("chantier", apres=ov)},                               # « on verra ça en cours de chantier » : le chantier laissé
    seq=[SQ(ix("cest", apres=ov), MK(4533), inn=4.0, x=0.6)])                                                  # les factures grimpent : la calculette
ub = ix("un", apres=ix("factures"))
P.b(ub, MK(25595), inn=1.0, **Z(), big={ix("chiffre"), ix("depart")},                                          # il chiffre tout dès le départ : il écrit
    seq=[SQ(ix("reste"), MK(1442), x=0.55, y=0.45)])                                                           # et reste joignable : il décroche sur l'échafaudage

# ---- la solution -------------------------------------------------------------------------------------------------------------------
d2 = ix("devis", apres=ub); ib = ix("installation", apres=d2); rm = ix("remise"); mt = ix("materiel", apres=rm); sv = ix("service", apres=mt)
gd = ix("garantie", apres=sv); pa = ix("particuliers")
P.b(d2, PX(9790138), inn=1.0, wipe=True, **Z(0.5), seq=[SQ(ib, PX(9790214)), SQ(rm, PX(29731535)), SQ(mt, PX(9788683), x=0.6),
                                                       SQ(sv, PX(6079417), x=0.45), SQ(gd, PX(36820284))])
for k, (txt, i0) in enumerate([("Devis instantané, clair", d2), ("Bornes IRVE", ib), ("Tableaux remis aux normes", rm),
                                ("Matériel aux normes FR et UE", mt), ("SAV et maintenance", sv), ("Garantie décennale", gd)]):
    P.chip(txt, tw(i0), t(pa) - 0.1, 110, PUCE_Y + 88 * k, cls="or", check=True)

# ---- pour qui ----------------------------------------------------------------------------------------------------------------------
P.b(pa, PX(38600106), inn=1.0, wipe=True, **Z(0.55), pin="particuliers · régies · pme", big={ix("genevois"), ix("hautesavoie", apres=pa)})
P.b(ix("pas", apres=pa), MK(4517), inn=1.0, **Z(0.42), big={ix("bas")})                                        # pas pour vous si le prix le plus bas : elle compare les papiers

# ---- appel final -------------------------------------------------------------------------------------------------------------------
c2 = ix("cliquez", apres=pa); e2 = ix("en", apres=c2); ui = ix("une", apres=c2); der = len(P.words) - 1
P.b(c2, PX(29635453), inn=1.0, wipe=True, **Z(0.5), big={ix("instantane", apres=c2)})                          # devis instantané : la maison moderne
P.chip("En savoir plus", tw(e2), t(ui) - 0.1, 110, 820, cls="or grand", ic="fleche")
ce = ix("cest", apres=ui); eu = ix("et", apres=ce)
P.b(ui, PX(4817952), inn=1.0, **Z(0.5), big={ix("proprement")})                                                  # une installation faite proprement : la main branche la prise
P.c(ce, "fin", title=P.rows((ce, eu - 1, 64), (eu, der, 56), box={ix("tableau", apres=ce), ix("normes", apres=ce)}, top=830),
    tlogo=tw(ce) - 0.1, tbtn=tw(eu), tclick=tw(der) + 0.05, by=1090, ly=320, btn="Mon devis instantané")
    # « c'est un tableau aux normes / et une recharge fiable pour des années. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p03"], fin=P.e(len(P.words) - 1)))
