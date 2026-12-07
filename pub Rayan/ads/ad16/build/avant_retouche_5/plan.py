#!/usr/bin/env python3
"""Pub 16 — script 2 du 06/11 : le témoignage de Benjamin (constructeur de maisons, Bouches-du-Rhône ; le script disait « Antoine »).
   « Il m'a dit : Rayan, depuis que mon business ne dépend plus du bouche-à-oreille, je dors beaucoup mieux la nuit… » -> « le service
   était bien plus profond » -> la vraie liste des demandes (Rayan la lit) -> « si vous vous sentez comme Benjamin… » -> formulaire, appel.
   Fil rouge : fiche client, citation, jauges anxiété / stress qui se vident, mois réguliers, iceberg, pastilles de la liste lue + compteur,
   cible atteinte, formulaire puis appel entrant de Rayan. t(i) = début du mot i de words.json ; f2t(n) = image n (identité)."""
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
shot_at = lambda tt: next(k for k, (a, b) in enumerate(SHOT) if a <= round(tt * 30) < b)
end_of = lambda tt: f2t(SHOT[shot_at(tt)][1])                  # fin du plan qui contient l'instant tt

# ───────────── 0:00 « Je parlais récemment avec Benjamin, donc un de mes clients, partenaire, que j'accompagne… Bouches-du-Rhône »
c.flash(0, 0.9, 0.42); c.sfx("impact", 0.0, -2); c.sfx("shutter", 0.02); c.sfx("whoosh", 0.05, -3)
c.emph(0, 4, layout=[("s", 0, 3), ("b", 4, 4)], size=128, small=50, y=1160)                     # JE PARLAIS RÉCEMMENT AVEC / BENJAMIN,
c.punch(t(4), 1.06)
B.client_card(c, c.cam, t(5) - 0.04, end_of(t(4)), "Benjamin", "Client partenaire", cx=540, cy=1000)
c.cam.hide_captions(t(5) - 0.04, t(11) - 0.04)                 # la fiche tient lieu de sous-titre : DONC UN DE MES CLIENTS, PARTENAIRE
c.sfx("cutzoom", t(11) - 0.03)
c.emph(11, 22, layout=[("s", 11, 16), ("b", 17, 17), ("s", 18, 22)], size=104, small=44, y=1140)   # QUE J'ACCOMPAGNE… / MAISONS / DU COUP DANS LES BOUCHES-DU-RHÔNE
B.icon(c, c.cam, "house", 885, 560, 140, t(15) - 0.05, (b1 := end_of(t(15))), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)
B.icon(c, c.cam, "pin", 885, 740, 120, t(20) - 0.05, b1, color="#FF3B3B", sfx=("ping", -2), sw=2.4, hard_out=True)

# ───────────── « Et il m'a dit quelque chose de très intéressant. »
c.sfx("cutzoom", t(23) - 0.03)
B.typing_bubble(c, c.cam, t(23) + 0.05, end_of(t(23)), name="Benjamin", cx=540, cy=1035)
c.norm(23, 31, y=1195, size=46, width=940)                      # ET IL M'A DIT QUELQUE CHOSE DE TRÈS INTÉRESSANT.
c.punch(t(30), 1.05)

# ───────────── la citation : « Rayan, depuis que mon business ne dépend plus du bouche-à-oreille, je dors beaucoup mieux la nuit… »
c.flash(t(32) - 0.04, 0.35, 0.22); c.sfx("whoosh", t(32) - 0.04, -3)
B.quote_tag(c, c.cam, t(32), end_of(t(52)), "Benjamin", sub="client", y=330)
c.emph(32, 35, layout=[("s", 32, 34), ("b", 35, 35)], size=124, y=1160)                     # IL M'A DIT : / RAYAN,
c.emph(36, 46, layout=[("s", 36, 42), ("b", 43, 46)], size=108, small=44, y=1150)   # … NE DÉPEND PLUS / DU BOUCHE À OREILLE
c.sfx("cutzoom", t(47) - 0.03)
c.emph(47, 52, layout=[("s", 47, 50), ("b", 51, 52)], size=128, y=1160)                     # JE DORS BEAUCOUP MIEUX / LA NUIT,
B.icon(c, c.cam, "moon", 885, 640, 150, t(50) - 0.05, t(53) - 0.04, draw=True, color="#FFE08A", sfx=("sparkle", -2), sw=1.8, hard_out=True)
# carte : « j'ai moins d'anxiété, moins de stress, et surtout ses mois sur toute l'année sont beaucoup plus prévisibles »
F0, F1 = SHOT[shot_at(t(53))][0], SHOT[shot_at(t(60))][1]
F0 = round(t(53) * 30) - 1
with c.card(F0, F1) as k:
    k.emph(53, 58, layout=[("s", 53, 55), ("s", 56, 58)], size=60, small=60, y=380)           # J'AI MOINS D'ANXIÉTÉ, / MOINS DE STRESS
    B.meters_down(c, k, [(t(54), "Anxiété"), (t(56), "Stress")], t(59) - 0.05, y=560, w=760)
    k.emph(59, 69, layout=[("s", 59, 65), ("b", 66, 69)], size=86, small=44, y=1180)          # ET SURTOUT SES MOIS SUR TOUTE L'ANNÉE / SONT BEAUCOUP PLUS PRÉVISIBLES
    B.bar_chart(c, k, t(61) - 0.05, t(68) - 0.1, list("JFMAMJJASOND"), [0.62, 0.66, 0.6, 0.65, 0.63, 0.66, 0.61, 0.64, 0.66, 0.62, 0.65, 0.63],
                y_base=1000, h_max=330, bar_w=56, gap=20)
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)

# ───────────── « Et franchement, c'est à ce moment-là que je me suis rendu compte que le service… était bien plus profond… »
c.emph(70, 81, layout=[("s", 70, 75), ("b", 76, 81)], size=86, small=48, y=1150)             # ET FRANCHEMENT, C'EST À CE MOMENT-LÀ / QUE JE ME SUIS RENDU COMPTE
c.punch(t(71), 1.05)
F0, F1 = SHOT[shot_at(t(82))]
with c.card(F0, F1) as k:
    k.emph(82, 99, layout=[("s", 82, 90), ("b", 91, 94), ("s", 95, 99)], size=96, small=40, y=360)   # QUE LE SERVICE… / ÉTAIT BIEN PLUS PROFOND / QUE CE QUE JE PENSAIS
    B.iceberg(c, k, k.t0 + 0.05, t(92) - 0.1, k.t1, tip="Des prospects",
              deep=[(t(92) + 0.35, "Mieux dormir"), (t(94) + 0.05, "Moins de stress"), (t(95) + 0.1, "Des mois prévisibles")], y_water=1010, dive=230)
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)

# ───────────── « Bon, je vais quand même vous montrer quelques projets qu'on a pu générer du coup pour Benjamin. »
c.emph(100, 106, layout=[("s", 100, 104), ("b", 105, 106)], size=118, y=1160)              # BON, JE VAIS QUAND MÊME / VOUS MONTRER
c.sfx("cutzoom", t(107) - 0.03)
c.emph(107, 116, layout=[("b", 107, 108), ("s", 109, 116)], size=120, small=46, y=1150)     # QUELQUES PROJETS / QU'ON A PU GÉNÉRER DU COUP POUR BENJAMIN
B.icon(c, c.cam, "doc", 885, 640, 150, t(107) - 0.05, end_of(t(107)), draw=True, sfx=("write", -3), sw=2.0, hard_out=True)

# ───────────── la vraie liste des demandes : Rayan la lit, chaque demande lue arrive en pastille, le compteur avance puis « 30+ »
FL0, FL1 = SHOT[shot_at(t(118))][0], SHOT[shot_at(t(163))][1]   # toute la liste (07/11 : redécoupée aux blancs resserrés)
for a_, b_ in SHOT:
    if FL0 < a_ < FL1: c.sfx("cutzoom", f2t(a_), -4)            # raccords internes de la liste (bout zoomé un sur deux)
c.flash(f2t(FL0), 0.45, 0.26); c.sfx("whoosh", f2t(FL0), -2); c.sfx("shutter", f2t(FL0) + 0.01)
c.norm(117, 118, y=1180, until=t(119) + 0.4)                   # DONC VOILÀ.  (tenu : rien d'autre en sous-titre pendant la lecture)
ITEMS = [(119, "Aperçu de tarif · maison"), (125, "Construire une maison"), (128, "Surélévation"), (129, "Construction de maison"),
         (132, "Construire une maison"), (135, "100 m² en rez-de-chaussée"), (139, "Maison de 10 m par 6"), (145, "100 m² de maison"),
         (149, "Extension"), (150, "Projet de maison"), (153, "Appartement")]
B.read_pills(c, c.cam, [(t(i) - 0.05, s) for i, s in ITEMS], f2t(FL1), x=70, y_top=330, count_to="30+", t_count=t(161), count_xy=(850, 420))
c.emph(154, 163, layout=[("s", 154, 160), ("b", 161, 163)], size=112, small=48, y=1150)      # ET COMME ÇA, IL Y EN A / PLUS D'UNE TRENTAINE
c.punch(t(161), 1.06, sfx=False)

# ───────────── « Et du coup, si vous, aujourd'hui, vous vous sentez comme Benjamin, que vous ne voulez pas simplement survivre… »
c.flash(f2t(FL1), 0.45, 0.26); c.sfx("whoosh", f2t(FL1), -2); c.sfx("shutter", f2t(FL1) + 0.01)
c.emph(164, 174, layout=[("s", 164, 171), ("b", 172, 174)], size=112, small=46, y=1150)     # ET DU COUP, SI VOUS… / VOUS SENTEZ COMME BENJAMIN,
c.sfx("cutzoom", t(175) - 0.03)
c.emph(175, 181, layout=[("s", 175, 179), ("b", 180, 181)], size=124, y=1160, strike={181: t(181) + 0.35})   # QUE VOUS NE VOULEZ PAS / SIMPLEMENT SURVIVRE
c.sfx("cutzoom", t(182) - 0.03)
c.emph(182, 191, layout=[("s", 182, 187), ("b", 188, 189), ("s", 190, 191)], size=124, y=1150)   # MAIS QUE VOUS CHERCHEZ RÉELLEMENT À / FAIRE GRANDIR / VOTRE ENTREPRISE
B.icon(c, c.cam, "trend", 885, 640, 160, t(188) - 0.05, end_of(t(188)), draw=True, color="#7CF29A", sfx=("write", -2), sw=2.2, hard_out=True)
c.punch(t(189), 1.06)

# ───────────── carte : « il vous manque peut-être simplement un vrai système pour atteindre vos objectifs »
F0, F1 = SHOT[shot_at(t(193))]
with c.card(F0, F1) as k:
    k.emph(192, 203, layout=[("s", 192, 197), ("b", 198, 199), ("s", 200, 203)], size=112, small=44, y=400)   # … / VRAI SYSTÈME / POUR ATTEINDRE VOS OBJECTIFS
    B.target_hit(c, k, k.t0 + 0.1, t(201) + 0.05, k.t1, label="Vos objectifs", cy=900, r=170)
c.sfx("riser_short", f2t(F0) - 0.02); c.sfx("whoosh", f2t(F0)); c.sfx("shutter", f2t(F0) + 0.01); c.sfx("bass", f2t(F0), -4)
c.sfx("whoosh", f2t(F1), -2)

# ───────────── APPEL À L'ACTION (face caméra) : le formulaire, puis Rayan qui appelle
c.cam.hide_captions(t(204) - 0.05, t(211) + 0.35)              # le formulaire tient lieu de sous-titre : REMPLISSEZ LE FORMULAIRE JUSTE EN DESSOUS
B.lead_form(c, t(204) - 0.04, t(205), t(209) + 0.15, c.dur, y=1090, w=560, fields=(("Nom", "Votre nom"), ("Téléphone", "06 •• •• •• ••")), out=t(211) + 0.35)
B.incoming_call(c, t(211) - 0.04, c.dur, y=300)
c.sfx("cutzoom", t(211) - 0.03)
c.emph(210, 214, layout=[("s", 210, 213), ("b", 214, 214)], size=104, y=1160)               # ET JE VOUS APPELLERAI / PERSONNELLEMENT
c.emph(215, 229, layout=[("s", 215, 220), ("s", 221, 225), ("b", 226, 229)], size=100, small=44, y=1135, until=c.dur)   # … / APPORTER DES CHANTIERS
c.punch(t(227), 1.05)

# ───────────── couche de bruitages discrets
c.sfx("textpop", t(23)); c.sfx("textpop", t(117))
for i in (4, 17, 35, 43, 51, 66, 76, 91, 105, 107, 161, 172, 180, 188, 198, 214, 226): c.sfx("swoosh", t(i) + 0.03, -3)
c.sfx("bass", c.dur - 0.5, -3); c.sfx("whoosh", c.dur - 0.2, -6)

# ───────────── caméra + musiques (le temps fort tombe sur « PLUS D'UNE TRENTAINE », la preuve)
c.cam_moves(intro=1.2)
DROP = t(161)
M = lambda f: f"{ROOT}/pub Rayan/musique/{f}"
END = [(te(len(c.words) - 1) + 0.4, c.dur, 3)]
VERSIONS = {}
if os.path.exists(f"{AD}/musiques.py"): exec(open(f"{AD}/musiques.py").read())
c.music = next(iter(VERSIONS.values()), None)
c.build()
if VERSIONS: c.mix_versions(VERSIONS)
