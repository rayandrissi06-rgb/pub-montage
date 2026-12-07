#!/usr/bin/env python3
"""Voltancre — pub 02 « Un parc de bornes sans casse-tête » (script 2 : régies, syndics, PME). Voix ENREGISTRÉE par l'utilisateur
   (voix off/voltancre_voix.m4a ; 3 phrases à réenregistrer : « contrat » ×2, « du début à la fin »). AUCUN asset du client : plans
   PEXELS (licence Pexels) et Mixkit « Free » ; cartes animées : logo et carton de fin ; la liste de la solution en puces ✔.
   usage (racine) : work/.venv/bin/python "client Rayan/Voltancre/pubs/p02_parc_bornes/plan.py"   puis kit_motion/bake.py, rendu, export."""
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

# ---- accroche : vous gérez des immeubles en Haute-Savoie ? ----------------------------------------------------------------------------
P.b(0, PX(33350039), inn=1.0, **Z(0.72), pin="haute-savoie · genevois", big={ix("immeubles"), ix("hautesavoie")})   # VIDÉO : immeubles neufs, collines
eq = ix("equiper")
P.b(eq, PX(19217892), inn=1.0, **Z(0.5), big={ix("places"), ix("bornes")},                                     # équiper plusieurs places : le parking souterrain vide
    seq=[SQ(ix("ne", apres=eq), MK(2459), x=0.45)])                                                           # un chantier sans fin : gravats et outils laissés
en = ix("entre")
P.b(en, MK(10452), inn=2.8, **Z(0.36, 0.5, 1.0, 1.03), big={ix("residents")},                                  # les demandes des résidents : elle appelle
    seq=[SQ(ix("la", apres=en), PX(10664446), x=0.5, a=1.05, b=1.1),                                           # la conformité électrique : l'armoire rouillée
         SQ(ix("et", apres=en), MK(4533), inn=4.0, x=0.6)])                                                   # les coûts qui dérapent : la calculette
P.b(ix("beaucoup"), MK(4701), inn=1.0, **Z(0.68, 0.45, 1.0, 1.04), big={ix("repoussent")})                     # les gestionnaires repoussent : il se prend la tête
P.b(ix("pourtant"), PX(9790134), inn=1.0, **Z(0.45), big={ix("baisser")})                                       # la demande ne va pas baisser : la voiture à la borne

# ---- qui : Voltancre --------------------------------------------------------------------------------------------------------------
lg = ix("voltancre"); hb = ix("habilitations")
P.sfx("riser", t(lg) - 0.05, -5)
P.c(lg, "logo", wipe=True, dark=True, tlogo=tw(lg) - 0.1, nosfx=True, ly=330,
    title=P.rows((lg + 1, lg + 3, 64), (lg + 4, hb - 1, 64), box={ix("solide")}, top=1000)); P.said(lg, lg)   # « [VOLTANCRE] installe vos bornes / avec une structure d'entreprise solide : »
P.b(hb, PX(18780266), inn=1.0, **Z(0.45), big={ix("irve")})                                                    # habilitations IRVE : le technicien, multimètre en main
P.chip("IRVE P1 · P2 · P3", tw(ix("irve")), t(ix("adhesion")) - 0.1, 110, PUCE_Y, cls="or", check=True)
P.b(ix("adhesion"), PX(9788683), inn=1.0, **Z(0.6), big={ix("advenir")})                                        # programme ADVENIR : la station solaire
P.b(ix("garantie"), PX(4817953), inn=2.5, **Z(0.62), big={ix("decennale")})                                      # garantie décennale : elle branche sa voiture
P.b(ix("contrat"), PX(29731535), inn=1.0, **Z(0.5), big={ix("maintenance"), ix("rapide")})                      # maintenance et devis rapide : le technicien répare
vi = ix("vous", apres=ix("rapide"))
P.b(vi, MK(1442), inn=1.0, **Z(0.55, 0.45, 1.0, 1.05), big={ix("interlocuteur"), ix("projet", apres=vi)})        # un interlocuteur qui suit le projet : il décroche sur l'échafaudage

# ---- appel du début ----------------------------------------------------------------------------------------------------------------
pc = ix("parc"); cl = ix("cliquez"); e1 = ix("en", apres=cl)
P.b(pc - 1, PX(3934356), inn=1.0, wipe=True, **Z(0.5), big={ix("parc"), ix("besoin")})                        # un parc de bornes à installer : le parking plein
P.chip("En savoir plus", tw(e1), t(ix("sur", apres=cl + 2)) - 0.1, 110, 820, cls="or grand", ic="fleche")

# ---- le problème -------------------------------------------------------------------------------------------------------------------
sp = ix("sur", apres=cl + 2)                                                                 # « Sur un projet » (cl + 1 = « Cliquez SUR » : apres est inclusif)
P.b(sp, PX(4693664), inn=1.0, wipe=True, **Z(0.5), big={ix("multisites"), ix("risques")})                       # projet multi-sites : les immeubles en contre-plongée
P.b(ix("installations"), PX(10664445), inn=1.0, **Z(0.5, 0.5, 1.05, 1.15), big={ix("heterogenes")})            # installations hétérogènes : les fils emmêlés
P.b(ix("tableaux"), PX(6520278), inn=1.0, **Z(0.5), big={ix("conformes")})                                      # tableaux non conformes : les interrupteurs
P.b(ix("absence"), MK(1587), inn=4.0, **Z(0.33, 0.5, 1.0, 1.06), big={ix("suivi")})                             # absence de suivi : le chantier déserté
P.b(ix("et", apres=ix("pose")), MK(4508), inn=0.5, **Z(0.5, 0.45), big={ix("imprevus")})                        # frais imprévus : il se prend la tête

# ---- la solution -------------------------------------------------------------------------------------------------------------------
so = ix("voltancre", apres=ix("imprevus")); im = ix("installation", apres=so); mi = ix("mise"); dv = ix("devis", apres=so)
ct = ix("contrat", apres=so); ac = ix("accompagnement"); rg = ix("regies")
P.b(so, PX(9790214), inn=1.0, wipe=True, **Z(0.5), big={ix("deploie"), ix("entretient")})                      # Voltancre déploie et entretient : les bornes alignées
P.b(im, PX(36820284), inn=1.0, **Z(0.5), seq=[SQ(mi, PX(28886877), x=0.45), SQ(dv, MK(25595)),                   # plusieurs immeubles ; les tableaux ; le devis signé ;
                                             SQ(ct, PX(6079417), x=0.45), SQ(ac, MK(4526), x=0.4)])                   # la maintenance ; le dossier
for k, (txt, i0) in enumerate([("Plusieurs immeubles ou sites", im), ("Tableaux remis aux normes", mi), ("Devis rapide, sans frais cachés", dv),
                                ("Maintenance et SAV", ct), ("Accompagnement administratif", ac)]):
    P.chip(txt, tw(i0), t(rg) - 0.1, 110, PUCE_Y + 92 * k, cls="or", check=True)

# ---- pour qui ----------------------------------------------------------------------------------------------------------------------
P.b(rg, PX(38600106), inn=1.0, wipe=True, **Z(0.55), pin="régies · syndics · pme", big={ix("hautesavoie", apres=rg)})   # Haute-Savoie : le lac d'Annecy
P.b(ix("pas", apres=rg), PX(34448154), inn=1.0, **Z(0.5), big={ix("defini")})                                  # pas sans projet défini : le parking résidentiel

# ---- appel final -------------------------------------------------------------------------------------------------------------------
c2 = ix("cliquez", apres=rg); e2 = ix("en", apres=c2); pt = ix("tot") - 1; pv = ix("plus", apres=pt + 1); der = len(P.words) - 1
P.b(c2, PX(9790002), inn=1.0, wipe=True, **Z(0.5), big={ix("site"), ix("adapte", apres=c2), ix("tot")},          # décrivez votre site : la prise en main ;
    seq=[SQ(pt, PX(4693665))])                                                                                  # plus tôt on cadre le projet : la façade d'immeuble
P.chip("En savoir plus", tw(e2), t(pt) - 0.1, 110, 820, cls="or grand", ic="fleche")
P.c(pv, "fin", title=P.rows((pv, ix("chantiers"), 64), (ix("sans", apres=pv), der, 56), box={pv, pv + 1}, top=830), tlogo=tw(pv) - 0.1,
    tbtn=tw(ix("chantiers")), tclick=tw(der) + 0.05, by=1090, ly=320, btn="Décrire mon projet")   # « plus vite on planifie les chantiers / sans gêner vos occupants. »

pages_optimales(P)

if __name__ == "__main__":
    P.build(versions(CLIENT, P.t(lg) - 0.12, MUSIQUES["p02"], fin=P.e(len(P.words) - 1)))
