#!/usr/bin/env python3
"""Voltancre — pub 01 « Votre borne en 2 jours, sans frais cachés » (script/voltancre_scripts.md, script 1 : particuliers).
   Voix ENREGISTRÉE par l'utilisateur (voix off/voltancre_voix.m4a ; outils/voix_complete.sh). AUCUN asset du client : plans PEXELS
   (licence Pexels) et Mixkit « Free » ; cartes animées seulement pour le logo et le carton de fin (méthode v4 Diagonales), les
   garanties en puces ✔ sur les images. Les mots sont visés par leur TEXTE (choix.ancre).
   usage (racine) : work/.venv/bin/python "client Rayan/Voltancre/pubs/p01_borne_2_jours/plan.py"   puis kit_motion/bake.py, rendu, export."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "kit_motion"))
from compose import Plan
from musique import versions

P = Plan(HERE); t, tw = P.t, P.tw
CLIENT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, CLIENT)
from choix import PX, MK, MUSIQUES, ancre, pages_optimales, PUCE_Y
ix = ancre(P)
Z = lambda x=0.5, y=0.5, a=1.0, b=1.06: dict(c0=(x, y, a), c1=(x, y, b))      # cadrage : centre x, y ; zoom de départ / d'arrivée

# ---- accroche : une borne chez vous, dans le Genevois ? -------------------------------------------------------------------------------
P.b(0, PX(27421573), inn=1.2, **Z(0.45), pin="vulbens · valleiry · genevois", big={ix("borne"), ix("genevois")})   # VIDÉO : il branche sa voiture
P.b(ix("plus") - 1, PX(9790000), inn=1.0, **Z(0.4), big={ix("probleme")})                                          # le problème n'est pas la borne : la prise branchée, voyant vert
P.b(ix("cest"), PX(5391403), inn=3.0, **Z(0.5), big={ix("linstallation")})                                   # c'est l'installation : l'électricien au plafond
P.b(ix("mal"), PX(10664445), inn=1.0, **Z(0.5, 0.5, 1.05, 1.15), big={ix("posee"), ix("dimensionnee")})        # mal posée, mal dimensionnée : l'armoire aux fils emmêlés
P.b(ix("ou"), MK(25595), inn=1.0, **Z(), big={ix("frais"), ix("signature")})                                 # des frais après la signature : le crayon signe

# ---- ce qu'on veut : recharger chez soi, simplement ------------------------------------------------------------------------------------
vv = ix("voulez") - 1
P.b(vv, PX(4817953), inn=2.5, wipe=True, **Z(0.62), big={ix("simplement"), ix("recharger")},                  # recharger votre voiture : elle branche la sienne (en pleine lumière)
    seq=[dict(i=ix("chez", apres=vv), src=PX(19120572), inn=0.5, c0=(0.55, 0.5, 1.0), c1=(0.55, 0.5, 1.05), xf=4)])  # chez vous : la maison, la voiture devant
P.b(ix("vite"), PX(9790134), inn=1.0, **Z(0.42), big={ix("vite"), ix("souci")})                               # vite et sans souci : elle sourit, le câble branché
pd = ix("pas", apres=ix("souci")); lg_ = ix("ligne")
P.b(pd, PX(10664446), inn=1.0, **Z(0.5, 0.5, 1.05, 1.12), big={ix("conforme")},                               # un tableau non conforme : l'armoire rouillée
    seq=[dict(i=lg_, src=MK(4533), inn=4.0, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), xf=4)])                  # une ligne en plus sur la facture : la calculette

# ---- qui : Voltancre ---------------------------------------------------------------------------------------------------------------
lg = ix("chez", apres=pd); de = ix("deux", apres=lg); ha = ix("habilites")
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg + 1) - 0.1, nosfx=True, ly=330,
    title=P.rows((de, ix("electrotechniciens"), 64), (ix("avec", apres=de), ix("dexperience"), 72), box={ix("30"), ix("ans")}, top=1000)); P.said(lg, de - 1)   # « [VOLTANCRE] deux électrotechniciens / avec 30 ans d'expérience, »
P.b(ha, PX(18780266), inn=1.0, **Z(0.45), big={ix("irve")})                                                    # habilités IRVE : le technicien, multimètre en main
P.chip("IRVE P1 · P2 · P3", tw(ix("irve")), t(ix("installent")) - 0.1, 110, PUCE_Y, cls="or", check=True)
P.b(ix("installent"), PX(9790002), inn=1.0, **Z(0.5), big={ix("borne", apres=ha)})                             # installent votre borne : la prise en main
va = ix("vous", apres=ha)
P.b(va, PX(9790139), inn=1.0, **Z(0.6), big={ix("instantane"), ix("jours")},                                   # devis instantané, 2 jours : la voiture blanche en charge
    seq=[dict(i=ix("la", apres=va), src=PX(6312477), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.08), xf=4)])  # décennale, SAV : la prise de la voiture

# ---- appel du début ----------------------------------------------------------------------------------------------------------------
ve = ix("vehicule"); cl = ix("cliquez"); en = ix("en", apres=cl)
P.b(ve - 3, PX(4818030), inn=1.0, wipe=True, **Z(0.55), big={ix("electrique", apres=ve - 1)})                 # vous avez un véhicule électrique ? : elle branche la sienne
P.chip("En savoir plus", tw(en), t(ix("une", apres=cl)) - 0.1, 110, 820, cls="or grand", ic="fleche")

# ---- le problème -------------------------------------------------------------------------------------------------------------------
ub = ix("une", apres=cl)
P.b(ub, PX(4818143), inn=1.0, wipe=True, **Z(0.82), big={ix("lente")})                                         # une recharge lente : elle attend, son téléphone en main
P.b(ix("un", apres=ub), PX(6520278), inn=1.0, **Z(0.5), big={ix("disjoncteur")})                              # un disjoncteur qui saute : les interrupteurs basculent
P.b(ix("parfois"), PX(4304754), inn=7.5, **Z(0.4), big={ix("securite")})                                       # un risque de sécurité : le composant qui fume
eq = ix("et", apres=ix("securite"))
P.b(eq, PX(6079417), inn=1.0, **Z(0.45), big={ix("normes")})                                                   # le tableau pas aux normes : des fils dénudés
P.b(ix("cest", apres=eq), MK(4508), inn=0.5, **Z(0.5, 0.45), big={ix("surcout")})                              # le surcoût après coup : il se prend la tête

# ---- la solution -------------------------------------------------------------------------------------------------------------------
so = ix("voltancre", apres=eq)
P.b(so, PX(34572318), inn=0.3, wipe=True, **Z(0.55), big={ix("installe")},                                   # Voltancre installe votre borne : il tire le câble au mur
    seq=[dict(i=ix("remet"), src=PX(28886877), inn=1.0, c0=(0.45, 0.5, 1.0), c1=(0.45, 0.5, 1.05), xf=4)])     # et remet votre tableau en conformité : le technicien au tableau
dv = ix("devis", apres=so); ma = ix("materiel"); ga = ix("garantie", apres=so); ai = ix("aide"); pa = ix("particuliers")
P.b(dv, PX(9790138), inn=1.0, **Z(0.5), seq=[dict(i=ma, src=PX(9788683), inn=1.0, c0=(0.6, 0.5, 1.0), c1=(0.6, 0.5, 1.05), xf=4),   # matériel aux normes : la station solaire
                                            dict(i=ga, src=PX(9790214), inn=1.0, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.05), xf=4),  # décennale : les bornes alignées
                                            dict(i=ai, src=MK(4526), inn=1.0, c0=(0.4, 0.5, 1.0), c1=(0.4, 0.5, 1.05), xf=4)])   # démarches : elle remplit le dossier
for k, (txt, i0) in enumerate([("Devis instantané, détaillé", dv), ("Installation en 2 jours", ix("installation", apres=dv)),
                                ("Matériel aux normes FR et UE", ma), ("Décennale + maintenance", ga), ("Aide ADVENIR", ai)]):
    P.chip(txt, tw(i0), t(pa) - 0.1, 110, PUCE_Y + 92 * k, cls="or", check=True)

# ---- pour qui ----------------------------------------------------------------------------------------------------------------------
P.b(pa, PX(38600106), inn=1.0, wipe=True, **Z(0.55), pin="haute-savoie · genevois", big={ix("hautesavoie")})  # Haute-Savoie : le lac d'Annecy vu du ciel
P.b(ix("qui", apres=pa), PX(20036017), inn=1.0, **Z(0.5), big={ix("borne", apres=pa)})                          # installer une borne chez eux : la maison, la voiture

# ---- appel final -------------------------------------------------------------------------------------------------------------------
c2 = ix("cliquez", apres=pa); e2 = ix("en", apres=c2); de2 = ix("decrivez"); ud = ix("un", apres=de2); fi = ix("et", apres=ix("pret")); der = len(P.words) - 1
P.b(c2, PX(29635453), inn=1.0, wipe=True, **Z(0.5), big={ix("logement")})                                     # décrivez votre logement : la maison moderne
P.chip("En savoir plus", tw(e2), t(ud) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.b(ud, PX(4817952), inn=1.0, **Z(0.5), big={ix("aujourdhui"), ix("jours", apres=ud)})                         # une borne installée en 2 jours : la main branche
pr = ix("prise")
P.c(fi, "fin", title=P.rows((fi, pr - 2, 56), (pr - 1, pr + 1, 72), (pr + 2, der, 56), box={pr, pr + 1}, top=830), tlogo=tw(fi) - 0.1,
    tbtn=tw(pr), tclick=tw(der) + 0.05, by=1090, ly=320, btn="Recevoir mon devis")   # « et fini les recharges / sur prise standard / pendant des heures. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p01"], fin=P.e(len(P.words) - 1)))
