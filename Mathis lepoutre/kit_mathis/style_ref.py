"""Pubs de Mathis Lepoutre (2026-11-04) : moteur repris du style v2 de l'agence avocats, accent ORANGE TUILE (#FF9A3C) au lieu de
   l'or, icônes du métier (maison, mégaphone, relance, devis, nuage), éléments de la preuve dans kit_mathis/preuve.py.
   ---- d'origine : Style v2 des pubs de l'agence (ScaleLabs) : celui des vidéos de RÉFÉRENCE de l'autre monteur (« agence avocats/ref/ », pubs 5 et 7),
   relevé image par image le 2026-11-03 (travail/ref/) :
   - plans face caméra très serrés, étalonnage chaud (LUT de la réf : bake.py), lent zoom avant sur chaque plan (≈ +2,5 %/s), petit
     « pop » (zoom + bascule de 1,5°) à l'ouverture et au retour d'une scène ;
   - SCÈNES DE CARTES plein écran : l'image devient très floue et sombre (assets/cam_flou.mp4) et une carte occupe le haut du cadre
     (pastille or en tête, panneau de verre fumé, icônes au trait, coches or) ; environ la moitié de la pub ;
   - sous-titres en Montserrat ExtraBold italique capitales, blancs avec halo, mots forts en or, par pages de DEUX lignes : la 1re
     ligne apparaît (flou -> net), la 2e arrive dessous, plus grande, et la 1re remonte ; centre y ≈ 1186 / 1270 (poitrine) ;
   - titres or en italique au-dessus de la tête sur les plans face (« 3 CATÉGORIES », « ACTIVITÉ STABLE »), pastille sombre
     « ⚖ AVOCAT INDÉPENDANT » pendant l'accroche ;
   - fin : bouton or « Voir si je suis éligible » que le curseur clique, flèche vers le bas, « 5 PLACES PAR TRIMESTRE » et 5 icônes ;
   - musique « Le Monde » (Richard Carter) ≈ 14 dB sous la voix, niveau constant, aucun bruitage.
   Les instants viennent toujours des mots (A = cartes.Ancres(c) : A.t("phrase"), A.e("phrase")).
       c = CompRef(VID); c.sous_titres(hl=…, text=…); pilule(c, …); titre(c, …); parcours(c, …); fin(c, …); c.build()"""
import json, os, re, shutil
from compose_jordan import CompJ, word_text, ROOT, W, H, FPS

OR = "#FF9A3C"                           # Mathis : orange tuile (au lieu de l'or de l'agence ; l'orange du logo Toitures 84)
# ZONE SÛRE Meta (retour de l'utilisateur, 04/11) : tout texte dans x 65-1015, y 300-1250 (haut : nom de la page ; bas : texte de la
# pub, bouton, icônes) ; sous-titres sur UNE ligne vers y 1150. Visage mesuré : serré (S) cheveux 324, yeux 745, bouche 1037, menton
# 1145 ; large (L) cheveux 292, yeux 648, bouche 886, menton 983 -> titres sur les cheveux (300-480), sous-titres sous la bouche.
ZX0, ZX1, ZY0, ZY1 = 65, 1015, 300, 1250
YS, F1 = 1150, 66                        # sous-titre : centre de la ligne, corps
LARG = ZX1 - ZX0                         # largeur utile des sous-titres et des titres
QUEUE, FONDU = 1.1, 0.4                  # fin : écran de fin 1,1 s après le dernier mot, musique pleine 0,4 s puis éteinte (réf : 0,9 / 0,4)
YT, YT_PILULE, YP = 350, 440, 340        # titre seul / titre sous la pastille / pastille (haut de la zone sûre, sur les cheveux)
YC = 402                                 # haut d'un panneau de carte à pastille (pastille à YC - 92 = 310)

CSS = f"""
@font-face {{ font-family: "Inter"; src: url("assets/Inter.ttf") format("truetype"); font-weight: 100 900; font-style: normal; }}
@font-face {{ font-family: "Mont"; src: url("assets/Montserrat-Italic.ttf") format("truetype"); font-weight: 100 900; font-style: italic; }}
html, body {{ margin: 0; padding: 0; background: #000; width: 1080px; height: 1920px; overflow: hidden; }}
#root {{ position: relative; width: 1080px; height: 1920px; background: #000; overflow: hidden; }}
#punch, #push {{ position: absolute; inset: 0; transform-origin: 50% 31%; }}
#cam {{ display: block; width: 1080px; height: 1920px; object-fit: cover; }}
#flou {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; opacity: 0; }}
.sl {{ position: absolute; left: {ZX0}px; width: {LARG}px; text-align: center; white-space: nowrap; opacity: 0; line-height: 1;
       font-family: "Mont", sans-serif; font-style: italic; font-weight: 800; text-transform: uppercase; color: #fff; letter-spacing: -.005em;
       text-shadow: 0 0 20px rgba(255,255,255,.30), 0 2px 10px rgba(0,0,0,.62), 0 0 2px rgba(0,0,0,.35); }}
.sl .o {{ color: {OR}; text-shadow: 0 0 20px rgba(255,154,60,.55), 0 2px 10px rgba(0,0,0,.62); }}
.tt {{ position: absolute; left: {ZX0}px; width: {LARG}px; text-align: center; white-space: nowrap; opacity: 0; line-height: 1.05;
       font-family: "Mont", sans-serif; font-style: italic; font-weight: 900; text-transform: uppercase; letter-spacing: -.005em;
       background: linear-gradient(180deg, #FFCB8E 0%, #FFA04A 45%, #EE7422 100%); -webkit-background-clip: text; background-clip: text;
       color: transparent; filter: drop-shadow(0 0 16px rgba(255,140,50,.50)) drop-shadow(0 3px 6px rgba(0,0,0,.45)); padding: 4px 0; }}
.pl {{ position: absolute; left: 50%; opacity: 0; display: flex; align-items: center; gap: 12px; white-space: nowrap;
       padding: 13px 30px 13px 24px; border-radius: 50px; background: rgba(28,21,15,.80); border: 1.5px solid rgba(255,255,255,.13);
       box-shadow: 0 8px 26px rgba(0,0,0,.30); color: #fff; font-family: "Inter", sans-serif; font-size: 31px; font-weight: 600;
       letter-spacing: .05em; text-transform: uppercase; }}
.cd {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; font-family: "Inter", sans-serif; color: #fff; }}
.tg {{ position: absolute; left: 50%; transform: translateX(-50%); white-space: nowrap; padding: 12px 30px; border-radius: 40px;
       background: linear-gradient(180deg, #FFC27E 0%, #FF8E33 100%); color: #1f1206; font-size: 30px; font-weight: 800;
       letter-spacing: .06em; text-transform: uppercase; box-shadow: 0 0 30px rgba(255,142,51,.45), 0 6px 18px rgba(0,0,0,.35); }}
.pn {{ position: absolute; left: 80px; width: 920px; box-sizing: border-box; border-radius: 34px; background: rgba(30,26,22,.58);
       border: 1.5px solid rgba(255,255,255,.09); box-shadow: 0 30px 80px rgba(0,0,0,.40), inset 0 1px 0 rgba(255,255,255,.07); }}
.rw {{ position: absolute; left: 0; right: 0; height: 128px; display: flex; align-items: center; }}
.rw .ic {{ position: absolute; left: 38px; width: 82px; height: 82px; border-radius: 50%; box-sizing: border-box;
           border: 2px solid rgba(255,255,255,.17); background: rgba(20,17,14,.9); display: flex; align-items: center; justify-content: center; }}
.rw .ic i {{ position: absolute; inset: -2px; border-radius: 50%; border: 2.5px solid {OR}; background: rgba(44,26,12,.95);
             box-shadow: 0 0 22px rgba(255,154,60,.45); display: flex; align-items: center; justify-content: center; opacity: 0; }}
.rw .tx {{ position: absolute; left: 150px; right: 90px; font-size: 41px; font-weight: 500; line-height: 1.12; color: #fff; opacity: .36; }}
.rw .ck {{ position: absolute; right: 38px; opacity: 0; }}
.rl, .ro {{ position: absolute; left: 78px; width: 3px; margin-left: 0; background: rgba(255,255,255,.13); }}
.ro {{ background: {OR}; transform: scaleY(0); transform-origin: 50% 0; box-shadow: 0 0 10px rgba(255,154,60,.6); }}
.lh {{ display: flex; align-items: center; gap: 18px; padding: 34px 42px 26px; font-size: 34px; font-weight: 800; letter-spacing: .05em;
       text-transform: uppercase; border-bottom: 1.5px solid rgba(255,255,255,.09); }}
.lr {{ display: flex; align-items: center; gap: 26px; height: 112px; padding: 0 42px; font-size: 40px; font-weight: 500; }}
.lr .bx {{ position: relative; flex: none; width: 50px; height: 50px; border-radius: 12px; border: 2px solid rgba(255,255,255,.18); box-sizing: border-box; }}
.lr .bx i {{ position: absolute; inset: -2px; border-radius: 12px; display: flex; align-items: center; justify-content: center; transform: scale(0); }}
.lr .bx i.oui {{ background: {OR}; box-shadow: 0 0 18px rgba(255,154,60,.55); }} .lr .bx i.non {{ background: #D9534A; box-shadow: 0 0 18px rgba(217,83,74,.45); }}
.lr .t {{ opacity: .34; }}
.gt {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Mont", sans-serif; font-style: italic; font-weight: 900;
       text-transform: uppercase; line-height: 1; }}
.gt.or {{ background: linear-gradient(180deg, #FFCB8E 0%, #FFA04A 45%, #EE7422 100%); -webkit-background-clip: text; background-clip: text;
          color: transparent; filter: drop-shadow(0 0 18px rgba(255,140,50,.55)) drop-shadow(0 3px 6px rgba(0,0,0,.4)); padding: 6px 0; }}
.gt.bl {{ color: #fff; text-shadow: 0 0 20px rgba(255,255,255,.28), 0 2px 10px rgba(0,0,0,.6); }}
.sb {{ position: absolute; left: 0; width: 1080px; text-align: center; font-size: 36px; font-weight: 500; color: rgba(255,255,255,.82); }}
.ps {{ position: absolute; left: 50%; transform: translateX(-50%); display: flex; gap: 22px; }}
.ps i {{ position: relative; width: 104px; height: 104px; border-radius: 22px; box-sizing: border-box; border: 2.5px solid rgba(255,154,60,.85);
         background: rgba(44,26,12,.55); box-shadow: 0 0 22px rgba(255,154,60,.35); display: flex; align-items: center; justify-content: center; }}
.ps i b {{ position: absolute; inset: -2.5px; border-radius: 22px; background: linear-gradient(180deg, #FFC27E, #FF8E33); display: flex;
           align-items: center; justify-content: center; transform: scale(0); }}
.bt {{ position: absolute; left: 50%; transform: translateX(-50%); white-space: nowrap; padding: 30px 62px; border-radius: 60px;
       background: linear-gradient(180deg, #FFC27E 0%, #FF8E33 100%); color: #1f1206; font-size: 42px; font-weight: 700;
       box-shadow: 0 0 46px rgba(255,142,51,.50), 0 10px 26px rgba(0,0,0,.35); }}
.dt {{ position: absolute; border-radius: 50%; background: rgba(255,255,255,.88); }}
.dt b {{ position: absolute; inset: 0; border-radius: 50%; background: {OR}; box-shadow: 0 0 12px rgba(255,154,60,.7); transform: scale(0); }}
.br {{ position: relative; display: inline-block; }}
.br s {{ position: absolute; left: -8%; top: 48%; width: 116%; height: 9px; border-radius: 5px; background: #D9534A; transform: scaleX(0); transform-origin: 0 50%; }}
#fontwarm {{ position: absolute; left: 0; top: 0; opacity: 0; }}
"""

# icônes au trait (24×24)
_IC = {
    "cible": '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5.5"/><circle cx="12" cy="12" r="1.6"/>',
    "tel": '<path d="M21.5 16.6v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 1.6 3.9 2 2 0 0 1 3.6 1.7h3a2 2 0 0 1 2 1.7c.13.96.36 1.9.7 2.8a2 2 0 0 1-.45 2.1L7.6 9.6a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.45c.9.34 1.84.57 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "manque": '<path d="M21.5 16.6v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 1.6 3.9 2 2 0 0 1 3.6 1.7h3a2 2 0 0 1 2 1.7c.13.96.36 1.9.7 2.8a2 2 0 0 1-.45 2.1L7.6 9.6a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.45c.9.34 1.84.57 2.8.7a2 2 0 0 1 1.7 2z"/><path d="M16 2l6 6M22 2l-6 6"/>',
    "filtre": '<path d="M22 3H2l8 9.5V19l4 2v-8.5z"/>',
    "loupe": '<circle cx="11" cy="11" r="7.5"/><path d="M21 21l-4.6-4.6"/>',
    "envoi": '<path d="M22 2L11 13"/><path d="M22 2l-7 20-4-9-9-4z"/>',
    "horloge": '<circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2"/>',
    "agenda": '<rect x="3" y="4.5" width="18" height="17" rx="2.5"/><path d="M16 2.5v4M8 2.5v4M3 10h18"/>',
    "bouclier": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M8.6 12l2.4 2.4 4.6-4.6"/>',
    "perso": '<circle cx="12" cy="8" r="4"/><path d="M4 21v-1.5A5.5 5.5 0 0 1 9.5 14h5a5.5 5.5 0 0 1 5.5 5.5V21"/>',
    "oui": '<path d="M5 12.5l4.3 4.3L19 7"/>',
    "non": '<path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/>',
    "balance": '<path d="M12 3v18M7 21h10M3.5 7h2c2 0 5-1 6.5-2 1.5 1 4.5 2 6.5 2h2"/><path d="M2 16l3-8 3 8c-.9.6-1.9 1-3 1s-2.1-.4-3-1zM16 16l3-8 3 8c-.9.6-1.9 1-3 1s-2.1-.4-3-1z"/>',
    "euro": '<path d="M17.5 6.2A7 7 0 1 0 17.5 17.8"/><path d="M3.5 10h9M3.5 14h9"/>',
    "lune": '<path d="M20.5 13.2A8.5 8.5 0 1 1 10.8 3.5 6.6 6.6 0 0 0 20.5 13.2z"/>',
    "fleche": '<path d="M12 3v17M5 13l7 7 7-7"/>',
    "liste": '<path d="M8 6h13M8 12h13M8 18h13M3.5 6h.01M3.5 12h.01M3.5 18h.01"/>',
    "eclair": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "avion": '<path d="M17.8 19.2L16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "billet": '<path d="M3 7.5h18v3a1.8 1.8 0 0 0 0 3.6v3H3v-3a1.8 1.8 0 0 0 0-3.6z"/><path d="M14.5 7.5v10" stroke-dasharray="1.6 1.8"/>',
    "toit": '<path d="M2.5 12L12 4l9.5 8"/><path d="M5 10v10.5h14V10"/><path d="M10 20.5v-5.5h4v5.5"/>',
    "megaphone": '<path d="M3 10v4a1 1 0 0 0 1 1h2.5l6 4.5V4.5l-6 4.5H4a1 1 0 0 0-1 1z"/><path d="M16 9a4.5 4.5 0 0 1 0 6M18.8 6.2a8.5 8.5 0 0 1 0 11.6"/>',
    "relance": '<path d="M20 11a8 8 0 0 0-14.7-4.4L3 9"/><path d="M3 4v5h5"/><path d="M4 13a8 8 0 0 0 14.7 4.4L21 15"/><path d="M21 20v-5h-5"/>',
    "devis": '<path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5M8 13h8M8 17h5"/>',
    "nuage": '<path d="M17.5 17.5H7a4.5 4.5 0 1 1 .9-8.9A6 6 0 0 1 19.4 10.6a3.5 3.5 0 0 1-1.9 6.9z"/><path d="M11 20l-1.5 2.5M15 20l-1.5 2.5"/>',
    "graphe": '<path d="M3 3v18h18"/><path d="M7 15.5l3.5-4 3 2.5L19 7.5"/>',
    "valise": '<rect x="3" y="7" width="18" height="13.5" rx="2.2"/><path d="M8.5 7V5a1.8 1.8 0 0 1 1.8-1.8h3.4A1.8 1.8 0 0 1 15.5 5v2M8 11v6M16 11v6"/>',
}


def ic(nom, s=40, c="#fff", w=1.9):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round">{_IC[nom]}</svg>')


CURSEUR = ('<svg width="62" height="62" viewBox="0 0 24 24"><path d="M5 2.5l13.5 12.6-6.1.6 3.6 6.9-2.9 1.4-3.5-7-4.6 4.2z" fill="#fff" '
           'stroke="#111" stroke-width="1.3" stroke-linejoin="round"/></svg>')


def fr(t):
    """typographie française : espace fine insécable avant ? et !"""
    return re.sub(r"\s*([?!])$", "\u202f\\1", t)


def fit(texte, base, k=0.69, larg=LARG):
    """corps qui fait tenir le texte sur une ligne (Montserrat ExtraBold italique capitales : ≈ 0,69 cadratin par signe)"""
    return min(base, int(larg / (k * max(1, len(texte)))))


class CompRef(CompJ):
    def __init__(self, vid):
        super().__init__(vid)
        self.scenes = []; self.lignes = []; self.pilules = []; self.titres = []
        # fin comme la réf : l'écran de fin tient QUEUE s après le dernier mot (image tenue, voix muette) ; la musique reste pleine
        # jusqu'à FONDU s après ce mot puis s'éteint (fade_from) — jamais de fondu sous les derniers mots
        self.fin_voix = self.words[-1]["e"]
        self.queue = max(0, -int(-(self.fin_voix + QUEUE - self.dur) * FPS))          # en images
        self.dur += self.queue / FPS

    # ---------------------------------------------------------------- sous-titres
    def sous_titres(self, hl=(), text=None):
        """lignes de 1 à 4 mots (≤ 20 signes, coupées aux ponctuations et aux pauses : paginate), UNE par page (zone sûre Meta :
           une seule ligne vers y 1150 ; les pages de deux lignes de la réf descendaient à 1306)"""
        text = text or {}; hl = set(hl); ws = self.words
        lignes = [list(a) for a in self.paginate(0, len(ws) - 1, hl=hl, max_chars=20, hard_chars=24)]
        # ligne qui ne resterait pas 0,3 s (« Mathis. » puis « Vous voyez bien ») : elle prend le dernier mot de la précédente
        # (« avec Mathis. ») — les pages de deux lignes l'absorbaient
        lg = lambda a: len(" ".join(text.get(i, word_text(ws[i]["w"])) for i in a))
        for k in range(1, len(lignes)):
            a, p = lignes[k], lignes[k - 1]
            nxt = ws[lignes[k + 1][0]]["s"] if k + 1 < len(lignes) else self.dur
            if nxt - ws[a[0]]["s"] < 0.3 and len(p) >= 2 and lg([p[-1]] + a) <= 24:
                lignes[k] = [p.pop()] + a
        self.lignes = [((a,), hl, text) for a in lignes]
        return self

    def _html_sous_titres(self, html, ops):
        ws = self.words; P = self.lignes
        mot = lambda i, hl, text: (f'<span class="o">{fr(text.get(i, word_text(ws[i]["w"])))}</span>' if i in hl
                                   else fr(text.get(i, word_text(ws[i]["w"]))))
        for k, (page, hl, text) in enumerate(P):
            start = ws[page[0][0]]["s"]
            nxt = ws[P[k + 1][0][0][0]]["s"] if k + 1 < len(P) else self.dur
            end = min(nxt, ws[page[-1][-1]]["e"] + 0.45, self.dur) if nxt - ws[page[-1][-1]]["e"] > 1.2 else min(nxt, self.dur)
            if k == len(P) - 1: end = min(ws[page[-1][-1]]["e"] + 0.45, self.dur)    # écran de fin seul, comme la réf
            for j, ln in enumerate(page):
                t = " ".join(text.get(i, word_text(ws[i]["w"])) for i in ln)
                fs = fit(t, F1); y = YS - fs / 2
                html.append(f'<div class="sl" id="s{k}l{j}" style="top:{y:.0f}px;font-size:{fs}px">{" ".join(mot(i, hl, text) for i in ln)}</div>')
                t0 = max(0.0, ws[ln[0]]["s"] - 0.03)
                ops.append(f'tl.fromTo("#s{k}l{j}",{{opacity:0,y:12,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.15,'
                           f'ease:"power2.out",immediateRender:false}},{t0:.3f});')
                if (end - ws[ln[0]]["s"]) < 0.3: self.warn.append(f'sous-titre « {t} » visible {end - ws[ln[0]]["s"]:.2f} s (à {ws[ln[0]]["s"]:.2f} s)')
                if fs < 50: self.warn.append(f'sous-titre « {t} » en {fs} px (ligne trop longue)')
            sels = ",".join(f'"#s{k}l{j}"' for j in range(len(page)))
            ops.append(f'tl.to([{sels}],{{opacity:0,duration:.06}},{end - 0.06:.3f});')
        n = sum(len(ln) for page, _, _ in P for ln in page)
        if n != len(ws): self.warn.append(f"{len(ws) - n} mot(s) sans sous-titre")
        return len(P)

    # ---------------------------------------------------------------- image
    def _ops_image(self):
        ops = []; e = json.load(open(f"{self.ad}/edl.json"))
        tem = [(sh["f"][0] / FPS, sh["f"][1] / FPS) for sh in e.get("shots", []) if sh.get("type") == "temoin"]
        for sh in e.get("shots", []):                                    # lent zoom avant sur chaque plan (pas sur un témoignage :
            t0, t1 = sh["f"][0] / FPS, sh["f"][1] / FPS; d = t1 - t0      # son cadre et son liseré doivent rester alignés)
            if sh.get("type") == "temoin":
                ops.append(f'tl.fromTo("#push",{{scale:1}},{{scale:1,duration:{d - .004:.3f},immediateRender:false}},{t0:.3f});'); continue
            ops.append(f'tl.fromTo("#push",{{scale:1}},{{scale:{1 + min(0.09, 0.025 * d):.4f},duration:{d - .004:.3f},ease:"none",immediateRender:false}},{t0:.3f});')
        ops.append('tl.fromTo("#punch",{scale:1.08,rotation:1.6},{scale:1,rotation:0,duration:.55,ease:"power3.out",immediateRender:false},0);')
        for a, b in self._scenes():
            ops.append(f'tl.fromTo("#flou",{{opacity:0}},{{opacity:1,duration:.26,ease:"power2.out",immediateRender:false}},{max(0, a - .12):.3f});')
            if b < self.dur - 0.05:
                ops.append(f'tl.to("#flou",{{opacity:0,duration:.24,ease:"power2.inOut"}},{b - .12:.3f});')
                if not any(x - .4 <= b <= y for x, y in tem): ops.append(f'tl.fromTo("#punch",{{scale:1.07,rotation:-1.2}},{{scale:1,rotation:0,duration:.5,ease:"power3.out",immediateRender:false}},{b - .1:.3f});')
        return ops

    def _scenes(self):
        out = []
        for a, b in sorted(self.scenes):
            if out and a - out[-1][1] < 0.6: out[-1][1] = max(out[-1][1], b)
            else: out.append([a, b])
        return out

    def build(self):
        vid = self.ad; os.makedirs(f"{vid}/assets", exist_ok=True)
        shutil.copyfile(f"{ROOT}/webserve/kit_ws/fonts/Inter.ttf", f"{vid}/assets/Inter.ttf")
        shutil.copyfile(f"{ROOT}/kit/fonts/Montserrat-Italic.ttf", f"{vid}/assets/Montserrat-Italic.ttf")
        shutil.copyfile(f"{ROOT}/kit/vendor/gsap.min.js", f"{vid}/assets/gsap.min.js")
        d = f"{self.dur:.4f}"; html, ops = [], []
        n_pages = self._html_sous_titres(html, ops)
        ops = self._ops_image() + self.ops + ops
        if "tl.call(" in "".join(ops): self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        sc = self._scenes(); tot = sum(b - a for a, b in sc)
        page = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Inter.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="preload" href="assets/Montserrat-Italic.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="punch"><div id="push"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video></div></div>
  <video id="flou" class="clip" src="assets/cam_flou.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="2" data-has-audio="false"></video>
  {''.join(self.html)}
  {''.join(html)}
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="fontwarm"><span style="font-family:Inter;font-weight:800">a</span><span style="font-family:Mont;font-style:italic;font-weight:900">a</span></div>
</div>
<script>
  if (typeof gsap === "undefined") {{ document.body.innerHTML = '<div style="position:absolute;inset:0;background:#f00;color:#fff;font-size:90px;padding:80px">GSAP ABSENT : RENDU INVALIDE</div>'; }}
  window.__timelines = window.__timelines || {{}};
  var tl = gsap.timeline({{paused:true}});
  {''.join(ops)}
  tl.to({{}},{{duration:{d}}},0);
  window.__timelines["root"] = tl;
</script>
</body></html>"""
        open(f"{vid}/index.html", "w").write(page)
        self._mix()
        print(f"composition : {vid}/index.html  ({self.dur:.2f}s, {n_pages} pages de sous-titres, scènes de cartes {tot:.1f} s = {100 * tot / self.dur:.0f} %)")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun sous-titre trop bref ni trop long")


# -------------------------------------------------------------------- éléments (plans face)
def _entre(c, sel, t, d=.32, y=14, blur=12):
    c.ops.append(f'tl.fromTo("{sel}",{{opacity:0,y:{y},filter:"blur({blur}px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:{d},'
                 f'ease:"power3.out",immediateRender:false}},{t:.3f});')


def _sort(c, sel, t, d=.22):
    c.ops.append(f'tl.to("{sel}",{{opacity:0,filter:"blur(8px)",duration:{d},ease:"power2.in"}},{t:.3f});')


def pilule(c, t0, t1, texte="Couvreurs", icone="toit"):
    i = c.uid("pl"); c.pilules.append((t0, t1))
    c.add(f'<div id="{i}" style="position:absolute;left:0;width:1080px;top:{YP - 30}px;display:flex;justify-content:center;opacity:0">'
          f'<div class="pl" style="position:static;opacity:1">{ic(icone, 34, "#FFD3A8", 1.7)}<span>{texte}</span></div></div>')
    _entre(c, f"#{i}", t0 + .04, .3, 8, 8); _sort(c, f"#{i}", t1 - .22)


def titre(c, t0, t1, texte):
    """titre or en italique au-dessus de la tête (plans face) ; sous la pastille si elle est là"""
    t0, t1 = _cale_entree(c, t0, False), _cale_sortie(c, t1, False)
    i = c.uid("tt"); fs = fit(texte, 76, 0.74)
    y = YT_PILULE if any(a < t1 and t0 < b for a, b in c.pilules) else YT
    c.add(f'<div id="{i}" style="position:absolute;left:0;top:0;width:1080px;opacity:0"><div class="tt" style="opacity:1;top:{y - fs * .55:.0f}px;font-size:{fs}px">{texte}</div></div>')
    c.ops.append(f'tl.fromTo("#{i}",{{opacity:0,scale:1.12,filter:"blur(10px)"}},'
                 f'{{opacity:1,scale:1,filter:"blur(0px)",duration:.3,ease:"power3.out",immediateRender:false}},{t0:.3f});')
    c.ops.append(f'tl.to("#{i}",{{opacity:0,duration:.2,ease:"power2.in"}},{t1 - .2:.3f});')
    for a, b in c.pilules:                     # la pastille s'en va avant le titre : il remonte à sa place (sinon il touche la tête)
        if a < t1 and t0 < b and t1 > b + .4:
            c.ops.append(f'tl.to("#{i}",{{y:{YT - YT_PILULE},duration:.35,ease:"power2.inOut"}},{b - .1:.3f});')
    c.titres.append((t0, t1))


# -------------------------------------------------------------------- scènes de cartes (image floue derrière)
# ------------------------------------------------ entrées / sorties calées sur les coupes (retour de l'utilisateur, 04/11)
# Une coupe de plan juste avant l'arrivée d'une carte (ou juste après son départ) se voyait : « le plan saute, puis l'animation ».
# Carte (fond flou) : le flou monte AVANT la coupe et le changement d'angle se fait sous le flou plein ; à la sortie, la coupe tombe
# encore sous le flou, qui se dissipe ensuite sur le nouvel angle. Titre, montant (pas de flou) : entrée / sortie pile sur la coupe.
# c.coupes = instants des changements de plan (plan_pub.monter2, avant scenes()).
def _cale_entree(c, t0, flou):
    cs = getattr(c, "coupes", ())
    if flou:                          # flou plein ~0,22 s après son départ (t0 - .12) : la carte part 0,10 s avant la coupe
        x = [k for k in cs if t0 - .7 <= k < t0 + .10]
        return max(.05, max(x) - .10) if x else t0
    x = [k for k in cs if t0 - .6 <= k <= t0 + .10]
    return max(x) if x else t0


def _cale_sortie(c, t1, flou):
    cs = getattr(c, "coupes", ())
    if flou:                          # le flou commence à partir à t1 - .12 : la coupe tombe juste après (t1 = coupe + .07)
        x = [k for k in cs if t1 - .17 < k <= t1 + .7]
        return min(c.dur, min(x) + .07) if x else t1
    x = [k for k in cs if t1 - .25 <= k <= t1 + .6]
    return min(x) if x else t1


def _carte(c, t0, t1, inner):
    t0, t1 = _cale_entree(c, t0, True), _cale_sortie(c, t1, True)
    i = c.uid("cd"); c.scenes.append((t0, t1))
    c.add(f'<div class="cd" id="{i}">{inner.replace("§", i)}</div>')
    c.ops.append(f'tl.fromTo("#{i}",{{opacity:0,scale:.95,filter:"blur(14px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.36,'
                 f'ease:"power3.out",immediateRender:false}},{t0:.3f});')
    if t1 < c.dur - 0.05: c.ops.append(f'tl.to("#{i}",{{opacity:0,filter:"blur(10px)",duration:.22,ease:"power2.in"}},{t1 - .22:.3f});')
    return i


def _tag(texte, y): return f'<div class="tg" style="top:{y}px">{texte}</div>'


def parcours(c, t0, t1, titre_, etapes, y=YC, deja=0):
    """frise verticale du parcours (comme « NOTRE ÉQUIPE » de la réf) : etapes = [(t_allumage, "Libellé", "icône")] ;
       deja = nombre d'étapes déjà allumées au départ (suite d'une scène précédente)"""
    n = len(etapes); h = 128 * n + 40
    rows = "".join(f'<div class="rw" id="§r{k}" style="top:{20 + 128 * k}px"><span class="ic">{ic(icn, 38, "rgba(255,255,255,.55)")}'
                   f'<i>{ic(icn, 38, OR, 2.1)}</i></span><span class="tx">{lab}</span><span class="ck">{ic("oui", 40, OR, 2.6)}</span></div>'
                   for k, (_, lab, icn) in enumerate(etapes))
    rail = f'<div class="rl" style="top:{84}px;height:{128 * (n - 1)}px"></div><div class="ro" id="§ro" style="top:{84}px;height:{128 * (n - 1)}px"></div>'
    i = _carte(c, t0, t1, _tag(titre_, y - 92) + f'<div class="pn" style="top:{y}px;height:{h}px">{rail}{rows}</div>')
    if deja > 1 and n > 1:                     # étapes déjà faites : la ligne d'or est déjà tirée jusqu'à elles
        c.ops.append(f'tl.fromTo("#{i}ro",{{scaleY:{(deja - 1) / (n - 1):.4f}}},{{scaleY:{(deja - 1) / (n - 1):.4f},duration:.01,immediateRender:false}},{t0:.3f});')
    for k, (t, _, _) in enumerate(etapes):
        t = t0 + .05 if k < deja else max(t, t0 + .2)
        c.ops.append(f'tl.fromTo("#{i}r{k} .tx",{{opacity:.36}},{{opacity:1,duration:.22,immediateRender:false}},{t:.3f});')
        c.ops.append(f'tl.fromTo("#{i}r{k} .ic i",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)",immediateRender:false}},{t:.3f});')
        c.ops.append(f'tl.fromTo("#{i}r{k} .ck",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.28,ease:"back.out(2.4)",immediateRender:false}},{t + .12:.3f});')
        if k >= max(1, deja) and n > 1:
            c.ops.append(f'tl.to("#{i}ro",{{scaleY:{k / (n - 1):.4f},duration:.3,ease:"power2.out"}},{t - .15:.3f});')


def liste(c, t0, t1, titre_, lignes, icone="liste", tag=None, y=YC):
    """liste à cocher (comme « CHAQUE MOIS » de la réf) : lignes = [(t, "texte", "oui"|"non")] — la case se remplit à t"""
    rows = "".join(f'<div class="lr" id="§l{k}"><span class="bx"><i class="{kind}">{ic(kind, 34, "#1f1206" if kind == "oui" else "#fff", 3)}</i></span>'
                   f'<span class="t">{tx}</span></div>' for k, (_, tx, kind) in enumerate(lignes))
    head = f'<div class="lh">{ic(icone, 40, OR, 2)}<span>{titre_}</span></div>'
    inner = (_tag(tag, y - 92) if tag else "") + f'<div class="pn" style="top:{y}px;padding-bottom:16px">{head}<div style="padding-top:10px">{rows}</div></div>'
    i = _carte(c, t0, t1, inner)
    for k, (t, _, _) in enumerate(lignes):
        t = max(t, t0 + .2)
        c.ops.append(f'tl.fromTo("#{i}l{k} .t",{{opacity:.34}},{{opacity:1,duration:.2,immediateRender:false}},{t:.3f});')
        c.ops.append(f'tl.fromTo("#{i}l{k} .bx i",{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2.4)",immediateRender:false}},{t + .08:.3f});')


def garantie(c, t0, t1, mot="Garantie", sous="Engagement sur le volume"):
    """bouclier or + grand mot or + ligne (comme « GARANTIE » de la réf)"""
    inner = (f'<div style="position:absolute;left:0;width:1080px;top:380px;display:flex;justify-content:center" id="§b">'
             f'{ic("bouclier", 190, OR, 1.3)}</div>'
             f'<div id="§m" style="position:absolute;left:0;top:640px;width:1080px"><div class="gt or" style="position:static;font-size:{fit(mot, 132, .74)}px">{mot}</div></div>'
             f'<div class="sb" id="§s" style="top:820px">{sous}</div>')
    i = _carte(c, t0, t1, inner)
    c.ops.append(f'tl.fromTo("#{i}b",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(1.8)",immediateRender:false}},{t0 + .05:.3f});')
    _entre(c, f"#{i}m", t0 + .25, .35, 20, 14); _entre(c, f"#{i}s", t0 + .45, .3, 10, 8)


def etats(c, t0, t1, etats_, tag=None, y=420, h=420):
    """panneau dont le contenu change aux instants donnés : etats_ = [(t, html)] ; html libre (classes gt or / gt bl / sb, ic(), barre())"""
    body = "".join(f'<div id="§e{k}" style="position:absolute;inset:0;opacity:0">{html}</div>' for k, (_, html) in enumerate(etats_))
    inner = (_tag(tag, y - 92) if tag else "") + f'<div class="pn" style="top:{y}px;height:{h}px;overflow:hidden">{body}</div>'
    i = _carte(c, t0, t1, inner)
    for k, (t, html) in enumerate(etats_):
        t = max(t, t0 + .05)
        _entre(c, f"#{i}e{k}", t, .28, 16, 10)
        if k + 1 < len(etats_): _sort(c, f"#{i}e{k}", max(etats_[k + 1][0], t0 + .05) - .1, .14)
        if "class=\"br\"" in html:
            c.ops.append(f'tl.fromTo("#{i}e{k} .br s",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power2.inOut",immediateRender:false}},{t + .45:.3f});')


def barre(texte): return f'<span class="br">{texte}<s></s></span>'


def points(c, t0, t1, n, etapes, tag=None, cols=10, d=46, gap=18, y=YC):
    """grille de n points ; etapes = [(t, k_allumés, "légende", or?)] : au-delà de k les points s'éteignent ; or=True : les restants passent à l'or"""
    larg = cols * d + (cols - 1) * gap; rows = -(-n // cols); haut = rows * d + (rows - 1) * gap
    x0 = (920 - larg) // 2
    dots = "".join(f'<i class="dt" id="§p{k}" style="left:{x0 + (k % cols) * (d + gap)}px;top:{48 + (k // cols) * (d + gap)}px;width:{d}px;height:{d}px"><b></b></i>'
                   for k in range(n))
    lg = "".join(f'<div class="sb" id="§g{k}" style="top:{48 + haut + 34}px;width:920px;font-size:40px;font-weight:600;opacity:0">{e[2]}</div>' for k, e in enumerate(etapes))
    inner = (_tag(tag, y - 92) if tag else "") + f'<div class="pn" style="top:{y}px;height:{haut + 170}px">{dots}{lg}</div>'
    i = _carte(c, t0, t1, inner)
    c.ops.append(f'tl.fromTo("#{i} .dt",{{scale:0}},{{scale:1,duration:.2,ease:"back.out(2)",stagger:{min(.008, .5 / n):.4f},immediateRender:false}},{t0 + .1:.3f});')
    allumes = n
    for k, (t, kk, _, *opt) in enumerate(etapes):
        t = max(t, t0 + .1)
        _entre(c, f"#{i}g{k}", t, .22, 8, 6)
        if k + 1 < len(etapes): _sort(c, f"#{i}g{k}", max(etapes[k + 1][0], t0 + .1) - .1, .12)
        if kk < allumes:
            sel = ",".join(f'"#{i}p{j}"' for j in range(kk, allumes))
            c.ops.append(f'tl.to([{sel}],{{opacity:.12,duration:.3,stagger:{min(.008, .45 / max(1, allumes - kk)):.4f}}},{t:.3f});')
        allumes = min(allumes, kk)
        if opt and opt[0]:
            sel = ",".join(f'"#{i}p{j} b"' for j in range(kk))
            c.ops.append(f'tl.fromTo([{sel}],{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)",stagger:.05,immediateRender:false}},{t:.3f});')


def _places_html(n, y, op=1):
    return (f'<div class="ps" id="§ps" style="top:{y}px;opacity:{op}">' +
            "".join(f'<i id="§q{k}">{ic("perso", 52, OR, 1.8)}<b>{ic("perso", 52, "#1f1206", 2.1)}</b></i>' for k in range(n)) + "</div>")


def _pop(c, sel, t, d=.32, s0=0):
    c.ops.append(f'tl.fromTo("{sel}",{{scale:{s0}}},{{scale:1,duration:{d},ease:"back.out(2.2)",immediateRender:false}},{t:.3f});')


def places(c, t0, t1, n, etapes, gros="5", texte="places ce trimestre", y=400):
    """grand chiffre or + texte + n icônes ; etapes = [(t, k_pris, "légende")] : les k premières se remplissent d'or"""
    fs = fit(texte, 60, .7, 760)
    inner = (f'<div class="gt" id="§h" style="top:{y}px;display:flex;justify-content:center;align-items:baseline;gap:22px">'
             f'<span class="gt or" style="position:static;width:auto;font-size:170px">{gros}</span>'
             f'<span class="gt bl" style="position:static;width:auto;font-size:{fs}px">{texte}</span></div>'
             + _places_html(n, y + 230)
             + "".join(f'<div class="sb" id="§g{k}" style="top:{y + 380}px;font-size:42px;font-weight:600;opacity:0">{e[2]}</div>' for k, e in enumerate(etapes)))
    i = _carte(c, t0, t1, inner)
    _entre(c, f"#{i}h", t0 + .05, .35, 18, 12)
    for k in range(n): _pop(c, f"#{i}q{k}", t0 + .25 + .08 * k, .3)
    pris = 0
    for k, (t, kk, _) in enumerate(etapes):
        t = max(t, t0 + .1)
        if etapes[k][2]:
            _entre(c, f"#{i}g{k}", t, .22, 8, 6)
            if k + 1 < len(etapes): _sort(c, f"#{i}g{k}", max(etapes[k + 1][0], t0 + .1) - .1, .12)
        if kk > pris:
            sel = ",".join(f'"#{i}q{j} b"' for j in range(pris, kk))
            c.ops.append(f'tl.fromTo([{sel}],{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)",stagger:.12,immediateRender:false}},{t:.3f});')
        pris = max(pris, kk)
    return i


def fin(c, t0, t1, t_places=None, gros="5", texte="places par trimestre", bouton="Voir si je suis éligible", n=5):
    """écran de fin de la réf : bouton or cliqué par le curseur, flèche vers le bas, puis « 5 PLACES PAR TRIMESTRE » et 5 icônes"""
    fs = fit(texte, 56, .7, 780)
    # zone sûre : chiffre 330-480, icônes 505, (pastille « audit » de preuve.fin_mathis 650), bouton 770, flèche 960-1052 ; sous-titre 1150
    inner = (f'<div class="gt" id="§h" style="top:330px;display:flex;justify-content:center;align-items:baseline;gap:20px;opacity:0">'
             f'<span class="gt or" style="position:static;width:auto;font-size:150px">{gros}</span>'
             f'<span class="gt bl" style="position:static;width:auto;font-size:{fs}px">{texte}</span></div>'
             + _places_html(n, 505, 0)
             + f'<div id="§b" style="position:absolute;left:0;width:1080px;top:770px;display:flex;justify-content:center"><div class="bt" style="position:static;transform:none">{bouton}</div></div>'
             f'<div id="§c" style="position:absolute;left:640px;top:850px">{CURSEUR}</div>'
             f'<div id="§f" style="position:absolute;left:0;width:1080px;top:960px;display:flex;justify-content:center;opacity:0">{ic("fleche", 92, "#fff", 1.5)}</div>')
    i = _carte(c, t0, t1, inner)
    c.ops.append(f'tl.fromTo("#{i}b",{{scale:.7,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(1.8)",immediateRender:false}},{t0 + .05:.3f});')
    # curseur : arrive d'en bas à droite, clique (bouton qui s'enfonce), repart
    c.ops.append(f'tl.fromTo("#{i}c",{{x:260,y:420,opacity:0}},{{x:0,y:0,opacity:1,duration:.5,ease:"power2.out",immediateRender:false}},{t0 + .15:.3f});')
    c.ops.append(f'tl.to("#{i}c",{{scale:.82,duration:.08,yoyo:true,repeat:1}},{t0 + .68:.3f});')
    c.ops.append(f'tl.to("#{i}b",{{scale:.93,duration:.08,yoyo:true,repeat:1}},{t0 + .68:.3f});')
    c.ops.append(f'tl.to("#{i}c",{{x:180,y:300,opacity:0,duration:.45,ease:"power2.in"}},{t0 + 1.0:.3f});')
    c.ops.append(f'tl.fromTo("#{i}f",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3,ease:"power2.out",immediateRender:false}},{t0 + .9:.3f});')
    rep = max(1, int((t1 - t0 - 1.3) / .5) - 1)
    c.ops.append(f'tl.fromTo("#{i}f",{{y:0}},{{y:18,duration:.5,ease:"sine.inOut",repeat:{rep},yoyo:true,immediateRender:false}},{t0 + 1.25:.3f});')
    tp = max(t_places if t_places is not None else t0 + 1.2, t0 + .3)
    c.ops.append(f'tl.fromTo("#{i}h",{{opacity:0,y:18,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.35,ease:"power3.out",immediateRender:false}},{tp:.3f});')
    c.ops.append(f'tl.fromTo("#{i}ps",{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{tp + .1:.3f});')
    for k in range(n): _pop(c, f"#{i}q{k}", tp + .15 + .1 * k, .3)
    return i
