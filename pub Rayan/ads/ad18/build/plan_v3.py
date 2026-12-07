#!/usr/bin/env python3
"""Pub 18 — WEBINAIRE, script 1 « L'exposition » (rush 0033, villa de nuit). « Full motion design, archi beau » + « qu'on voie bien Rayan
   au moment important, essaie de partager » -> trois régimes qui alternent :
     FACE   : Rayan plein cadre aux phrases fortes (accroche, « Tu paies », « je le casse… mérite d'être cassé », appel final) ;
     PARTAGÉ: c.split() — panneau animé en haut, Rayan glisse vers le bas et reste visible (appels, groupe quitté, date du live,
              cadenas qui s'ouvre, 3 000 €, live + invités, vrais chiffres, marché qui se fend, GRATUIT, une seule session, conditions) ;
     CARTE  : deux cartes plein écran pour les schémas (lead partagé + contrat 12 mois ; les 4 étapes).
   Fil rouge : rouge « live » (#FF3B30) pour l'urgence, vert pour ce qui est validé. t(i) = début du mot i de words.json."""
import os, sys, shutil, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose import Comp, f2t
import blocks as B
import blocks_webi as WB

AD = os.path.relpath(os.path.dirname(os.path.abspath(__file__)))
c = Comp(AD)
t, te = c.t, c.te
c.sfx_duck_db = 4
os.makedirs(f"{AD}/assets", exist_ok=True)
shutil.copyfile(f"{ROOT}/kit/img/signe-white.png", f"{AD}/assets/signe-white.png")
E = json.load(open(f"{AD}/edl.json"))
BND = [0]
for s in E["segments"]: BND.append(BND[-1] + s["frames"])
def _k(i): f = round(t(i) * 30) + 1; return max(j for j in range(len(BND) - 1) if BND[j] <= f)
deb = lambda i: f2t(BND[_k(i)])                 # début du morceau qui contient le mot i
fin = lambda i: f2t(BND[_k(i) + 1])             # fin du morceau qui contient le mot i
CAP = 1160                                      # sous-titres face cam (zone sûre Meta : une page centrée vers 1150-1180)
SY = 770                                        # sous-titres dans le panneau partagé
RED, GREEN = WB.RED, WB.GREEN

# ════════ 0:00 FACE — « Si tu es dans le BTP, ça te concerne. Moi, c'est Rayan, je dirige l'agence Signé. »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 5, layout=[("s", 0, 4), ("b", 5, 5)], size=150, small=56, y=CAP)                       # SI TU ES DANS LE / BTP,
c.punch(t(5), 1.07)
c.emph(6, 8, layout=[("s", 6, 7), ("b", 8, 8)], size=140, small=56, y=CAP)                       # ÇA TE / CONCERNE.
B.shake(c, t(8) + 0.05, 9); c.sfx("bass", t(8), -5)
c.sfx("cutzoom", t(9) - 0.05)
c.emph(9, 11, layout=[("s", 9, 10), ("b", 11, 11)], size=130, small=52, y=CAP)                   # MOI, C'EST / RAYAN,
c.emph(12, 15, layout=[("s", 12, 13), ("b", 14, 15)], size=112, small=50, y=CAP)                 # JE DIRIGE / L'AGENCE SIGNÉ
WB.name_tag(c, c.cam, t(10), t(16) + 0.08, name="Rayan", role="Dirigeant de l'agence Signé", y=330)

# v2 (19/11) : plus d'écran partagé (« le truc noir qui coupe l'image en deux, ça fait bizarre ») -> Rayan en plein écran, éléments
# au-dessus de la tête / à côté du visage / sur le torse, et 4 cartes plein écran espacées pour les schémas.
# ════════ FACE — « Et après ce samedi, beaucoup de gens de mon secteur ne m'adresseront même plus la parole. »
c.emph(16, 19, layout=[("s", 16, 18), ("b", 19, 19)], size=120, small=50, y=CAP)              # ET APRÈS CE / SAMEDI,
c.emph(20, 31, layout=[("s", 20, 25), ("s", 26, 27), ("b", 28, 31)], size=90, small=46, y=CAP - 10)   # … / MÊME PLUS LA PAROLE.
B.live_badge(c, c.cam, t(19) - 0.05, t(22) + 0.1, text="SAMEDI · EN DIRECT", y=380)
B.icon(c, c.cam, "users", 885, 640, 150, t(21) - 0.05, fin(31), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.red_slash(c, c.cam, t(28), fin(31), 885, 640, 200)
c.punch(t(28), 1.05)

# ════════ FACE — « Je vais te dire ce que personne dans mon métier ne veut que tu saches. »
c.sfx("cutzoom", deb(32))
c.emph(32, 38, layout=[("s", 32, 37), ("b", 38, 38)], size=130, small=50, y=CAP)                 # JE VAIS TE DIRE CE QUE / PERSONNE
c.punch(t(38), 1.06)
c.emph(39, 46, layout=[("s", 39, 44), ("b", 45, 46)], size=120, small=48, y=CAP)                 # DANS MON MÉTIER NE VEUT QUE / TU SACHES.
B.icon(c, c.cam, "eyeoff", 885, 640, 140, t(38) - 0.05, fin(46), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ FACE — « Aujourd'hui, un artisan, un patron de boîte de construction ou de rénovation reçoit des appels toutes les
#          semaines. » « On vous garantit des chantiers. » « On vous envoie des leads. »  (métiers à côté du visage, puis les appels un à un
#          au-dessus de la tête : ce sont eux qui portent les citations)
c.sfx("cutzoom", deb(47))
c.emph(47, 49, layout=[("s", 47, 48), ("b", 49, 49)], size=120, small=50, y=CAP)              # AUJOURD'HUI, UN / ARTISAN,
c.emph(50, 55, layout=[("s", 50, 53), ("b", 54, 55)], size=100, small=48, y=CAP)              # UN PATRON DE BOÎTE / DE CONSTRUCTION
c.emph(56, 58, layout=[("s", 56, 57), ("b", 58, 58)], size=110, small=48, y=CAP)              # OU DE / RÉNOVATION
c.emph(59, 64, layout=[("s", 59, 61), ("b", 62, 64)], size=96, small=48, y=CAP)               # REÇOIT DES APPELS / TOUTES LES SEMAINES.
c.cam.hide_captions(t(65) - 0.05, fin(74))
B.icon(c, c.cam, "helmet", 885, 640, 150, t(49) - 0.05, t(55) - 0.08, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "house", 885, 640, 150, t(55) - 0.05, t(58) - 0.08, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "wrench", 885, 640, 150, t(58) - 0.05, t(59) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "phoneup", 885, 640, 150, t(59) - 0.05, t(65) - 0.12, draw=True, color=GREEN, sfx=("write", -3), sw=2.0, hard_out=True)
WB.notif_stack(c, c.cam, [(t(65) - 0.1, "Agence de leads", "« On vous garantit des chantiers. »", "phoneup", GREEN)], t(70) - 0.12, top=330)
WB.notif_stack(c, c.cam, [(t(70) - 0.1, "Agence de leads", "« On vous envoie des leads. »", "phoneup", GREEN)], fin(74), top=330)
c.punch(t(65), 1.05)

# ════════ FACE — « Et qu'est-ce qui se passe ? Tu paies. »
c.sfx("cutzoom", deb(75))
c.emph(75, 79, layout=[("s", 75, 79)], size=100, small=60, y=CAP)                                # ET QU'EST-CE QUI SE PASSE ?
c.emph(80, 81, layout=[("b", 80, 81)], size=170, y=CAP)                                          # TU PAIES.
c.punch(t(81), 1.08, sfx=False); B.shake(c, t(81) + 0.05, 10); c.sfx("money", t(81) + 0.02, -3); c.sfx("hit", t(81), -4)
B.icon(c, c.cam, "card", 885, 640, 150, t(80) - 0.05, fin(81), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ CARTE 1 — « Les leads sont partagés avec 4 ou 5 concurrents, personne ne décroche et tu es engagé 12 mois. »
with c.card(BND[_k(82)], BND[_k(99) + 1]) as k:
    k.emph(82, 90, layout=[("s", 82, 86), ("b", 87, 90)], size=96, small=46, y=1150)             # LES LEADS SONT PARTAGÉS AVEC / 4 OU 5 CONCURRENTS,
    k.emph(91, 93, layout=[("s", 91, 92), ("b", 93, 93)], size=110, small=48, y=1150)            # PERSONNE NE / DÉCROCHE
    k.emph(94, 99, layout=[("s", 94, 97), ("b", 98, 99)], size=130, small=50, y=1150)            # ET TU ES ENGAGÉ / 12 MOIS.
    WB.lead_share(c, k, k.t0 + 0.12, t(86), t(94) - 0.05, cy=560, t_dead=t(93))
    WB.contract_months(c, k, t(94), t(96), t(98), k.t1, cy=600)
c.sfx("riser_short", f2t(BND[_k(82)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(82)])); c.sfx("bass", f2t(BND[_k(82)]), -4)

# ════════ FACE — « Et pendant ce temps, ces agences gardent leur méthode secrète. Parce que si tu la comprenais, tu n'aurais plus
#          besoin d'elles. »
c.sfx("whoosh", deb(100), -2)
c.emph(100, 105, layout=[("s", 100, 103), ("b", 104, 105)], size=116, small=50, y=CAP)          # ET PENDANT CE TEMPS, / CES AGENCES
c.emph(106, 109, layout=[("s", 106, 107), ("b", 108, 109)], size=112, small=50, y=CAP)          # GARDENT LEUR / MÉTHODE SECRÈTE.
WB.padlock(c, c.cam, t(106) - 0.05, fin(109) - 0.02, cx=880, cy=610, size=150)
c.sfx("cutzoom", deb(110))
c.emph(110, 115, layout=[("s", 110, 114), ("b", 115, 115)], size=112, small=50, y=CAP)          # PARCE QUE SI TU LA / COMPRENAIS,
c.emph(116, 120, layout=[("s", 116, 118), ("b", 119, 120)], size=112, small=50, y=CAP)          # TU N'AURAIS PLUS / BESOIN D'ELLES.
B.icon(c, c.cam, "building", 885, 640, 150, t(116) - 0.05, fin(120), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)   # v2 : à côté du visage (le torse est sous le menton)
B.red_slash(c, c.cam, t(119), fin(120), 885, 640, 200)

# ════════ FACE — « Samedi à 18h, je fais l'inverse : j'ouvre tout. Le système complet que je vends à partir de 3 000 euros à mes
#          clients, et qui génère en moyenne 3 chantiers signés par mois. »  (le temps fort : Rayan à l'image, éléments autour de lui)
c.flash(deb(121), 0.35); c.sfx("cutzoom", deb(121))
c.emph(121, 123, layout=[("s", 121, 122), ("b", 123, 123)], size=150, small=56, y=CAP)         # SAMEDI À / 18H,
c.emph(124, 126, layout=[("s", 124, 125), ("b", 126, 126)], size=120, small=52, y=CAP)         # JE FAIS / L'INVERSE,
c.emph(127, 128, layout=[("b", 127, 128)], size=140, y=CAP)                                    # J'OUVRE TOUT.
c.emph(129, 139, layout=[("s", 129, 134), ("s", 135, 137), ("b", 138, 139)], size=110, small=44, y=CAP - 10)   # … / 3 000 EUROS
c.emph(140, 152, layout=[("s", 140, 147), ("b", 148, 150), ("s", 151, 152)], size=100, small=42, y=CAP - 10)     # À MES CLIENTS, ET QUI GÉNÈRE EN MOYENNE / 3 CHANTIERS SIGNÉS / PAR MOIS.
B.live_badge(c, c.cam, deb(121) + 0.02, t(124) - 0.04, text="SAMEDI · 18H", y=380)
c.punch(t(123), 1.06)
WB.padlock(c, c.cam, t(124), t(129) + 0.25, t_open=t(127) + 0.05, cx=880, cy=610, size=150)
B.rolling_number(c, c.cam, t(133), 0.6, t(140) + 0.3, text="3 000 €", y=385, size=118)
B.big_counter(c, c.cam, t(147), 0.35, 3, y=380, size=160, prefix="", suffix="", t1=fin(152))
c.punch(t(148), 1.05)
# masquage (18/11) : les « tics » du compteur couvraient « génère en moyenne » (aigus 3-8 kHz à −3 dB de la voix) -> retirés, un pop sur le « 3 »
c.sfxs = [z for z in c.sfxs if not (z[0] == "tick" and t(147) - 0.01 <= z[1] <= t(147) + 0.45)]; c.sfx("pop", t(148), -6)
c.sfx("riser", t(127) - 0.9, -6)

# ════════ CARTE 2 — « Comment on fait les publicités, comment on qualifie les demandes, comment on prend les rendez-vous et comment
#          on relance les devis qui traînent. »
with c.card(BND[_k(153)], BND[_k(175) + 1]) as k:
    k.emph(153, 157, layout=[("s", 153, 156), ("b", 157, 157)], size=96, small=46, y=1150)       # COMMENT ON FAIT LES / PUBLICITÉS,
    k.emph(158, 162, layout=[("s", 158, 161), ("b", 162, 162)], size=96, small=46, y=1150)       # COMMENT ON QUALIFIE LES / DEMANDES,
    k.emph(163, 167, layout=[("s", 163, 166), ("b", 167, 167)], size=96, small=46, y=1150)       # COMMENT ON PREND LES / RENDEZ-VOUS
    k.emph(168, 175, layout=[("s", 168, 172), ("b", 173, 175)], size=96, small=46, y=1150)       # ET COMMENT ON RELANCE LES / DEVIS QUI TRAÎNENT.
    WB.steps(c, k, [(t(153) + 0.05, "megaphone", "Les publicités"), (t(158) + 0.05, "filter", "Qualifier les demandes"),
                    (t(163) + 0.05, "calendar", "Prendre les rendez-vous"), (t(168) + 0.05, "refresh", "Relancer les devis")],
             k.t1, x=120, y0=470, gap=140, w=860, title="TOUT LE SYSTÈME", t_title=k.t0 + 0.15)
c.sfx("riser_short", f2t(BND[_k(153)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(153)])); c.sfx("bass", f2t(BND[_k(153)]), -4)

# ════════ FACE — « Étape par étape, en direct, sans rien cacher. Et je ne te demande pas de me croire sur parole. »
c.sfx("whoosh", deb(176), -2)
c.emph(176, 178, layout=[("b", 176, 178)], size=120, y=CAP)                                      # ÉTAPE PAR ÉTAPE,
c.emph(179, 183, layout=[("s", 179, 180), ("b", 181, 183)], size=120, small=54, y=CAP)          # EN DIRECT, / SANS RIEN CACHER.
B.live_badge(c, c.cam, t(179) - 0.05, fin(183) - 0.05, text="EN DIRECT", y=380)
c.punch(t(181), 1.05)
c.sfx("cutzoom", deb(184))
c.emph(184, 194, layout=[("s", 184, 190), ("b", 191, 194)], size=112, small=46, y=CAP)          # ET JE NE TE DEMANDE PAS DE / ME CROIRE SUR PAROLE.

# ════════ CARTE 3 — « Des chefs d'entreprise du BTP qui ont ce système et qui l'utilisent seront présents pendant le live. Ils donneront
#          leurs vrais chiffres, les bons comme les moins bons, et tu pourras leur poser les questions directement. »
with c.card(round((t(195) + 0.1) * 30), BND[_k(230) + 1]) as k:
    k.emph(195, 199, layout=[("s", 195, 198), ("b", 199, 199)], size=110, small=44, y=1150)        # DES CHEFS D'ENTREPRISE DU / BTP
    k.emph(200, 206, layout=[("s", 200, 202), ("b", 203, 203), ("s", 204, 206)], size=96, small=44, y=1150)   # QUI ONT CE / SYSTÈME / ET QUI L'UTILISENT
    k.emph(207, 211, layout=[("s", 207, 210), ("b", 211, 211)], size=110, small=46, y=1150)        # SERONT PRÉSENTS PENDANT LE / LIVE.
    k.emph(212, 216, layout=[("s", 212, 214), ("b", 215, 216)], size=100, small=46, y=1150)        # ILS DONNERONT LEURS / VRAIS CHIFFRES,
    k.emph(217, 222, layout=[("s", 217, 220), ("b", 221, 222)], size=100, small=46, y=1150)        # LES BONS COMME LES / MOINS BONS,
    k.emph(223, 230, layout=[("s", 223, 228), ("b", 229, 230)], size=88, small=44, y=1150)         # ET TU POURRAS LEUR POSER LES / QUESTIONS DIRECTEMENT.
    WB.live_screen(c, k, t(195) + 0.2, t(212) - 0.06, top=360, h=380,
                   guests=[(t(196), "Chef d'entreprise", "BTP"), (t(199), "Chef d'entreprise", "BTP"),
                           (t(203), "Chef d'entreprise", "BTP"), (t(206), "Chef d'entreprise", "BTP")])
    WB.truth_bars(c, k, t(212), t(219) + 0.1, t(223) - 0.06, cy=600)
    WB.live_screen(c, k, t(223), fin(230), top=360, h=380, chat=[(t(227), "Ta question, en direct")],
                   guests=[(t(223) + 0.05, "Chef d'entreprise", "BTP"), (t(223) + 0.12, "Chef d'entreprise", "BTP")])
c.sfx("riser_short", t(195) + 0.08); c.sfx("whoosh", t(195) + 0.1); c.sfx("bass", t(195) + 0.1, -4)

# ════════ FACE — « Et je sais exactement ce que cela va me coûter. Des agences vont m'en vouloir. »
c.sfx("cutzoom", deb(231))
c.emph(231, 240, layout=[("s", 231, 233), ("b", 234, 234), ("s", 235, 240)], size=118, small=50, y=CAP - 20)   # ET JE SAIS / EXACTEMENT / CE QUE CELA VA ME COÛTER.
c.emph(241, 245, layout=[("s", 241, 242), ("b", 243, 245)], size=116, small=52, y=CAP)          # DES AGENCES / VONT M'EN VOULOIR.
WB.angry_row(c, c.cam, t(241) - 0.05, fin(245), n=3, cy=385, label="")

# ════════ FACE — « On va me dire que je casse le marché. Et puis c'est vrai, je le casse. »  (« le marché » barré à côté du visage)
c.sfx("cutzoom", deb(246))
c.emph(246, 254, layout=[("s", 246, 251), ("b", 252, 254)], size=110, small=48, y=CAP)         # ON VA ME DIRE QUE JE / CASSE LE MARCHÉ.
c.emph(255, 261, layout=[("s", 255, 258), ("b", 259, 261)], size=124, small=50, y=CAP)         # ET PUIS C'EST VRAI, / JE LE CASSE.
B.icon(c, c.cam, "chart", 885, 640, 150, t(252) - 0.05, fin(261), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.red_slash(c, c.cam, t(260), fin(261), 885, 640, 200)
c.punch(t(259), 1.06)

# ════════ FACE — « Parce qu'un marché qui repose sur l'ignorance de ses clients mérite d'être cassé. »
c.sfx("cutzoom", deb(262))
c.emph(262, 268, layout=[("s", 262, 266), ("b", 267, 268)], size=110, small=48, y=CAP)          # PARCE QU'UN MARCHÉ QUI REPOSE / SUR L'IGNORANCE
c.emph(269, 274, layout=[("s", 269, 271), ("b", 272, 274)], size=118, small=50, y=CAP)          # DE SES CLIENTS / MÉRITE D'ÊTRE CASSÉ.
c.punch(t(274), 1.07, sfx=False); B.shake(c, t(274) + 0.05, 12); c.sfx("impact", t(274), -3)
B.icon(c, c.cam, "hammer", 885, 630, 140, t(272) - 0.05, fin(274), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ════════ FACE — « Et écoute bien : c'est gratuit parce que c'est la première fois. Et ça ne se reproduira pas. Une seule session,
#          pas de deuxième chance. »  (tampon GRATUIT au-dessus de la tête, « 2e chance » barrée à côté du visage)
c.sfx("cutzoom", deb(275))
c.emph(275, 279, layout=[("s", 275, 278), ("b", 279, 279)], size=140, small=50, y=CAP)         # ET ÉCOUTE BIEN, C'EST / GRATUIT (en vert)
c.add("", f'tl.set(\'[id$="w279"]\',{{color:"{GREEN}"}},0);')
c.emph(280, 285, layout=[("s", 280, 283), ("b", 284, 285)], size=110, small=48, y=CAP)         # PARCE QUE C'EST LA / PREMIÈRE FOIS
c.emph(286, 291, layout=[("s", 286, 289), ("b", 290, 291)], size=110, small=48, y=CAP)         # ET ÇA NE SE / REPRODUIRA PAS.
c.emph(292, 294, layout=[("b", 292, 294)], size=110, y=CAP)                                    # UNE SEULE SESSION,
c.emph(295, 298, layout=[("s", 295, 296), ("b", 297, 298)], size=110, small=48, y=CAP)         # PAS DE / DEUXIÈME CHANCE.
B.stamp(c, c.cam, t(279), t(286) - 0.06, "GRATUIT", cy=395, rot=-6)
B.icon(c, c.cam, "clock", 885, 640, 140, t(286) - 0.04, t(292) - 0.06, draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "refresh", 885, 640, 150, t(292) - 0.04, fin(298), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.red_slash(c, c.cam, t(297), fin(298), 885, 640, 200)
c.punch(t(297), 1.05)

# ════════ FACE — « Je prends 10 entreprises du BTP, pas une de plus. »
c.sfx("cutzoom", deb(299))
c.emph(299, 302, layout=[("s", 299, 300), ("b", 301, 302)], size=128, small=54, y=CAP, count={301: (0, 10, 0.45)})   # JE PRENDS / 10 ENTREPRISES
c.emph(303, 308, layout=[("s", 303, 304), ("b", 305, 308)], size=120, small=52, y=CAP)          # DU BTP, / PAS UNE DE PLUS.
c.punch(t(301), 1.05)
B.icon_row(c, c.cam, "building", 10, 390, 62, t(301), 0.05, fin(308), gap=16, hard_out=True)

# ════════ CARTE 4 — « Et il faut être une boîte bien établie, avec de bons avis. » puis APPEL À L'ACTION : « Je valide les profils ce
#          week-end. Si tu lis ça, » — conditions cochées, puis carte « Candidature » (clic, tampon VALIDÉ). UN SEUL écran partagé (deux
#          à la suite faisaient rebondir l'image ; lint « overlapping_gsap_tweens »).
#          (« Clique sur le lien, remplis la candidature » retiré : « candidature » avalé, seule prise, coupe bloquée par le garde-fou)
with c.card(BND[_k(309)], round((t(331) - 0.04) * 30)) as k:
    k.emph(309, 316, layout=[("s", 309, 313), ("b", 314, 316)], size=96, small=46, y=1150)         # ET IL FAUT ÊTRE UNE / BOÎTE BIEN ÉTABLIE,
    k.emph(317, 320, layout=[("s", 317, 318), ("b", 319, 320)], size=110, small=48, y=1150)        # AVEC DE / BONS AVIS.
    B.criteria(c, k, [(t(311), t(316) + 0.1, "Boîte bien établie", "building"), (t(317), t(320) + 0.05, "De bons avis", "star")],
               fin(320), title="CONDITIONS", y=420, row_h=150)
    k.emph(321, 326, layout=[("s", 321, 324), ("b", 325, 326)], size=110, small=48, y=1150)        # JE VALIDE LES PROFILS / CE WEEK-END,
    k.emph(327, 330, layout=[("s", 327, 330)], size=80, small=60, y=1150)                           # SI TU LIS ÇA,
    WB.apply_card(c, k, deb(321) + 0.05, t(322) - 0.05, t(324) + 0.05, t(331) - 0.04, cy=600)
c.sfx("riser_short", f2t(BND[_k(309)]) - 0.02); c.sfx("whoosh", f2t(BND[_k(309)])); c.sfx("bass", f2t(BND[_k(309)]), -4)

# ════════ FACE — FIN : « il reste peut-être encore une place. » (la dernière des 10 places clignote)
c.emph(331, 336, layout=[("s", 331, 334), ("b", 335, 336)], size=128, small=50, y=CAP, until=c.dur)   # IL RESTE PEUT-ÊTRE ENCORE / UNE PLACE.
WB.seat_grid(c, c.cam, t(331), c.dur, n=10, cols=10, cy=395, size=74, gap=12, taken_t=t(331) + 0.15, last=(t(335) - 0.05, ""), hard_out=False)
c.punch(t(335), 1.05)

# ════════ couche de bruitages discrets (gros mots)
for i in (5, 11, 19, 38, 49, 64, 81, 90, 99, 109, 123, 128, 139, 150, 178, 183, 194, 199, 211, 216, 222, 234, 245, 254, 261, 274,
          279, 285, 291, 298, 302, 308, 316, 320, 326, 336):
    c.sfx("swoosh", t(i) + 0.03, -5)
c.sfx("bass", c.dur - 0.5, -4); c.sfx("whoosh", c.dur - 0.2, -7)

# ════════ caméra + musiques (le temps fort tombe sur « Samedi à 18h »)
c.voiles_auto(logo_fin="assets/signe-white.png")                 # v3 (19/11) : flou foncé sur chaque regard hors caméra (plus d'image figée)
c.snap_cuts()                                                     # v2 : snap zoom sur chaque coupe visible
c.cam_moves(intro=1.18)
DROP = t(121)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
