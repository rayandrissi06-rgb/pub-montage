"""Éléments propres aux pubs de Mathis (2026-11-04), dans le style de kit_mathis/style_ref.py (accent orange tuile) :
   - montant(c, t0, t1, valeur, …)   scène de carte : logo du client, nom, GRAND montant qui défile (0 -> valeur) puis sa légende ;
   - temoin(c, t0, t1, logo, nom, …)  habillage du témoignage (la vidéo du client est déjà dans un cadre arrondi : bake.autre) :
                                       liseré du cadre, en-tête logo + prénom + entreprise, pastille « TÉMOIGNAGE CLIENT » ;
   - fin_mathis(c, t0, t1, …)         écran de fin : bouton « Remplir le formulaire » cliqué, flèche, « 3 places » + « audit gratuit ».
   Les logos sont copiés dans assets/ (le rendu ne lit que le dossier de la vidéo)."""
import os, shutil
import style_ref as R
from style_ref import OR, ic, fit, _carte, _entre, _pop, CURSEUR

D = os.path.dirname(os.path.abspath(__file__))
LOGOS = {"pruvost": os.path.join(D, "..", "ressource", "ADS Podcast Studio", "Logo - Couvreur Pruvost.png"),
         "toitures84": os.path.join(D, "..", "ressource", "ADS Podcast Studio", "Logo - Toitures 84.jpg")}
CADRE = (140, 460, 800, 1422)          # x, y, l, h du cadre arrondi des témoignages (bake.CADRE_W / CADRE_Y) ; en-tête 310-430 (zone sûre)

CSS = f"""
.lg {{ position: absolute; border-radius: 30px; background: #fff; overflow: hidden; box-shadow: 0 14px 40px rgba(0,0,0,.40), 0 0 0 2px rgba(255,255,255,.5); }}
.lg img {{ width: 100%; height: 100%; object-fit: contain; display: block; }}
.mt {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Mont", sans-serif; font-style: italic; font-weight: 900;
       line-height: 1; letter-spacing: -.01em; white-space: nowrap; background: linear-gradient(180deg, #FFCB8E 0%, #FFA04A 45%, #EE7422 100%);
       -webkit-background-clip: text; background-clip: text; color: transparent; padding: 8px 0;
       filter: drop-shadow(0 0 22px rgba(255,140,50,.55)) drop-shadow(0 4px 8px rgba(0,0,0,.45)); }}
.nm {{ font-family: "Mont", sans-serif; font-style: italic; font-weight: 900; text-transform: uppercase; color: #fff; line-height: 1;
       text-shadow: 0 2px 12px rgba(0,0,0,.55); }}
.so {{ font-family: "Inter", sans-serif; font-weight: 600; color: rgba(255,255,255,.86); line-height: 1.15; text-shadow: 0 2px 10px rgba(0,0,0,.6); }}
.lis {{ position: absolute; border-radius: 44px; border: 2.5px solid rgba(255,255,255,.30); box-shadow: 0 0 0 1px rgba(0,0,0,.25), 0 0 34px rgba(255,154,60,.22); }}
.tq {{ position: absolute; display: flex; align-items: center; gap: 10px; padding: 10px 22px 10px 16px; border-radius: 30px;
       background: rgba(20,14,10,.66); border: 1.5px solid rgba(255,255,255,.16); color: #fff; font-family: "Inter", sans-serif;
       font-size: 26px; font-weight: 700; letter-spacing: .07em; text-transform: uppercase; }}
.tq b {{ width: 12px; height: 12px; border-radius: 50%; background: {OR}; box-shadow: 0 0 12px rgba(255,154,60,.9); }}
.au {{ display: flex; align-items: center; gap: 14px; white-space: nowrap;
       padding: 16px 34px; border-radius: 40px; background: rgba(255,154,60,.14); border: 2px solid rgba(255,154,60,.7);
       color: #fff; font-family: "Inter", sans-serif; font-size: 40px; font-weight: 700; }}
"""


def _logo(c, cle, ou=""):
    """ou : suffixe du fichier (le même logo sur la carte du montant et sur le témoignage = deux fichiers, sinon le lint
       y voit un média en double)"""
    os.makedirs(f"{c.ad}/assets", exist_ok=True)
    ext = os.path.splitext(LOGOS[cle])[1]; dst = f"{c.ad}/assets/logo_{cle}{ou}{ext}"
    if not os.path.exists(dst): shutil.copyfile(LOGOS[cle], dst)
    return f"assets/logo_{cle}{ou}{ext}"


def _css(c):
    if not getattr(c, "_css_preuve", False):
        c._css_preuve = True; c.add(f"<style>{CSS}</style>")


def _fmt(n): return f"{n:,}".replace(",", " ")


def montant(c, t0, t1, valeur, t_chiffre, avant="", unite="€", legende=(), logo=None, nom="", societe="", duree=.9):
    """bandeau du haut sur Mathis NET (retour de l'utilisateur, 04/11 : la carte sur le visage flouté cachait celui qui parle pendant
       ~6 s) : [logo + nom + société], puis le montant qui défile de 0 à valeur à t_chiffre (« plus de » en petit avant), legende =
       [(t, "texte")] sur une ligne dessous ; dégradé sombre en haut pour la lecture ; jamais sur le trois-quarts (c.titres).
       Zone sûre Meta : tout entre y 306 et 490, au-dessus de ses sourcils (yeux ≥ 570 en serré / moyen, imposés sous un montant : plan_pub)"""
    _css(c)
    t0, t1 = R._cale_entree(c, t0, False), R._cale_sortie(c, t1, False)
    i = c.uid("mo"); c.titres.append((t0, t1))
    tete = ""
    if logo:
        tete = (f'<div id="{i}t" style="position:absolute;left:0;width:1080px;top:306px;display:flex;justify-content:center;align-items:center;gap:16px">'
                f'<div class="lg" style="position:relative;width:52px;height:52px;border-radius:13px"><img src="{_logo(c, logo)}"/></div>'
                f'<div style="text-align:left"><div class="nm" style="font-size:{fit(nom, 32, .74, 560)}px">{nom}</div>'
                f'<div class="so" style="font-size:20px;margin-top:4px">{societe}</div></div></div>')
    elif nom:
        tete = (f'<div id="{i}t" style="position:absolute;left:0;width:1080px;top:310px;text-align:center">'
                f'<div class="nm" style="font-size:{fit(nom, 38, .74, 900)}px">{nom}</div></div>')
    fs = fit(_fmt(valeur) + " " + unite, 96, .72, 900)
    av = f'<div class="so" id="{i}a" style="position:absolute;left:0;width:1080px;top:352px;text-align:center;font-size:24px;opacity:0">{avant}</div>' if avant else ""
    leg = (f'<div style="position:absolute;left:0;width:1080px;top:{470 if avant else 456}px;text-align:center">' +       # « de chantiers signés · en 1 mois »
           "".join(f'<span class="so" id="{i}g{k}" style="font-size:28px;opacity:0">{"&nbsp;· " if k else ""}{tx}</span>'
                   for k, (_, tx) in enumerate(legende)) + '</div>') if legende else ""
    c.add(f'<div id="{i}" style="position:absolute;inset:0;opacity:0">'
          f'<div style="position:absolute;left:0;top:0;width:1080px;height:700px;background:linear-gradient(180deg,rgba(10,7,4,.80) 0%,'
          f'rgba(10,7,4,.62) 50%,rgba(10,7,4,.22) 72%,rgba(10,7,4,0) 100%)"></div>'
          + tete + av + f'<div class="mt" id="{i}m" style="top:{372 if avant else 360}px;font-size:{fs}px;opacity:0"><span id="{i}n">0</span> {unite}</div>' + leg + '</div>')
    c.ops.append(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.25,ease:"power2.out",immediateRender:false}},{t0:.3f});')
    if tete: _entre(c, f"#{i}t", t0 + .03, .32, -16, 10)
    tc = max(t_chiffre, t0 + .2)
    if avant: _entre(c, f"#{i}a", tc - .15, .25, 10, 8)
    c.ops.append(f'tl.fromTo("#{i}m",{{opacity:0,scale:.82}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)",immediateRender:false}},{tc:.3f});')
    c.ops.append(f'var _v{i}={{v:0}};tl.fromTo(_v{i},{{v:0}},{{v:{valeur},duration:{duree},ease:"power2.out",onUpdate:function(){{'
                 f'document.getElementById("{i}n").textContent=String(Math.round(this.targets()[0].v)).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"\\u2009")}}}},{tc:.3f});')
    for k, (t, _) in enumerate(legende): c.ops.append(f'tl.fromTo("#{i}g{k}",{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{max(t, tc + .2):.3f});')
    if t1 < c.dur - .05: c.ops.append(f'tl.to("#{i}",{{opacity:0,duration:.2,ease:"power2.in"}},{t1 - .2:.3f});')
    return i


def temoin(c, t0, t1, logo, nom, societe):
    """habillage d'un témoignage (plan « temoin » de bake : cadre arrondi CADRE sur fond flou) — en-tête et liseré"""
    _css(c); x, y, w, h = CADRE
    i = c.uid("tm")
    c.add(f'<div id="{i}" style="position:absolute;inset:0;opacity:0">'
          f'<div class="lis" style="left:{x}px;top:{y}px;width:{w - 5}px;height:{h - 5}px"></div>'
          f'<div class="tq" style="left:{x + 26}px;top:{y + 26}px"><b></b>Témoignage client</div>'
          f'<div id="{i}t" style="position:absolute;left:0;width:1080px;top:{y - 150}px;display:flex;justify-content:center;align-items:center;gap:24px">'
          f'<div class="lg" style="position:relative;width:120px;height:120px;border-radius:26px"><img src="{_logo(c, logo, "_t")}"/></div>'
          f'<div style="text-align:left"><div class="nm" style="font-size:{fit(nom, 54, .74, 560)}px">{nom}</div>'
          f'<div class="so" style="font-size:30px;margin-top:8px">{societe}</div></div></div></div>')
    c.ops.append(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{t0:.3f});')
    c.ops.append(f'tl.fromTo("#{i}t",{{y:-24,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out",immediateRender:false}},{t0 + .05:.3f});')
    c.ops.append(f'tl.to("#{i}",{{opacity:0,duration:.15}},{t1 - .15:.3f});')
    return i


def fin_mathis(c, t0, t1, t_places=None, gros="3", texte="places disponibles", bouton="Remplir le formulaire", sous="Audit gratuit", n=3):
    """écran de fin : comme style_ref.fin (bouton cliqué, flèche, chiffre + icônes) + pastille « audit gratuit »"""
    _css(c)
    i = R.fin(c, t0, t1, t_places=t_places, gros=gros, texte=texte, bouton=bouton, n=n)
    j = c.uid("au")
    c.add(f'<div id="{j}" style="position:absolute;left:0;width:1080px;top:650px;display:flex;justify-content:center;opacity:0">'
          f'<div class="au">{R.ic("oui", 40, OR, 2.6)}<span>{sous}</span></div></div>')
    tp = max(t_places if t_places is not None else t0 + 1.2, t0 + .3)
    c.ops.append(f'tl.fromTo("#{j}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.6)",immediateRender:false}},{tp + .45:.3f});')
    if t1 < c.dur - .05: c.ops.append(f'tl.to("#{j}",{{opacity:0,duration:.2}},{t1 - .2:.3f});')
    return i


def illustration(c, t0, t1, fichier, t_src=0.0, cx=0.5, mode="plein", grade=None):
    """plan d'illustration (broll/mixkit_<id>.mp4) posé sur la voix de 0 à t1 (secondes du montage) ; t_src = début dans le plan ;
       grade = étalonnage propre au plan (etalonnage.BROLL_PLAT pour un plan terne), sinon etalonnage.BROLL"""
    if not hasattr(c, "inserts"): c.inserts = []
    src = fichier if os.path.isabs(fichier) else os.path.join(D, "..", "broll", fichier)
    if not os.path.exists(src): raise SystemExit(f"plan d'illustration absent : {src}")
    c.inserts.append((t0, t1, dict({"src": os.path.abspath(src), "t0": t_src, "cx": cx, "mode": mode}, **({"grade": grade} if grade else {}))))


def bouton_bas(c, t0, t1, texte="Remplir le formulaire", y=1000):
    """bouton orange juste AU-DESSUS du sous-titre (zone sûre Meta : rien sous y 1250 ; avant : y 1400, sous les sous-titres), sous
       son menton — plan large imposé pendant le bouton (c.bas -> plan_pub.monter2 : en serré, il cacherait sa bouche) ; cliqué par
       le curseur"""
    i = c.uid("bb")
    if not hasattr(c, "bas"): c.bas = []
    c.bas.append((t0, t1))
    c.add(f'<div id="{i}" style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;font-family:Inter,sans-serif">'
          f'<div id="{i}b" style="position:absolute;left:0;width:1080px;top:{y}px;display:flex;justify-content:center">'
          f'<div class="bt" style="position:static;transform:none;padding:24px 52px;font-size:38px">{texte}</div></div>'
          f'<div id="{i}c" style="position:absolute;left:660px;top:{y + 34}px">{CURSEUR}</div></div>')
    c.ops.append(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.15,immediateRender:false}},{t0:.3f});')
    c.ops.append(f'tl.fromTo("#{i}b",{{scale:.7,y:20}},{{scale:1,y:0,duration:.4,ease:"back.out(1.8)",immediateRender:false}},{t0:.3f});')
    c.ops.append(f'tl.fromTo("#{i}c",{{x:240,y:140,opacity:0}},{{x:0,y:0,opacity:1,duration:.45,ease:"power2.out",immediateRender:false}},{t0 + .15:.3f});')
    c.ops.append(f'tl.to("#{i}c",{{scale:.82,duration:.08,yoyo:true,repeat:1}},{t0 + .62:.3f});')
    c.ops.append(f'tl.to("#{i}b",{{scale:.93,duration:.08,yoyo:true,repeat:1}},{t0 + .62:.3f});')
    c.ops.append(f'tl.to("#{i}c",{{x:160,y:240,opacity:0,duration:.4,ease:"power2.in"}},{t0 + .95:.3f});')
    c.ops.append(f'tl.to("#{i}",{{opacity:0,duration:.18}},{t1 - .18:.3f});')
    return i


def courbe(c, t0, t1, titre_, legende=(), points_=(8, 30, 70, 22, 64, 14, 58, 26, 72, 18), tag=None, y=R.YC):
    """scène de carte : panneau avec une courbe en dents de scie qui se dessine (chiffre d'affaires en yo-yo) ; points_ = hauteurs
       (0-100) ; legende = [(t, "texte")] sous la courbe"""
    wd, ht = 800, 360; n = len(points_)
    pts = " ".join(f"{60 + k * wd / (n - 1):.0f},{40 + ht - v * ht / 100:.0f}" for k, v in enumerate(points_))
    long = sum(((wd / (n - 1)) ** 2 + ((points_[k + 1] - points_[k]) * ht / 100) ** 2) ** .5 for k in range(n - 1))
    svg = (f'<svg width="920" height="{ht + 80}" viewBox="0 0 920 {ht + 80}" style="position:absolute;left:0;top:70px">'
           f'<line x1="60" y1="{40 + ht}" x2="{60 + wd}" y2="{40 + ht}" stroke="rgba(255,255,255,.18)" stroke-width="2"/>'
           f'<polyline id="§k" points="{pts}" fill="none" stroke="{OR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" '
           f'stroke-dasharray="{long:.0f}" stroke-dashoffset="{long:.0f}" style="filter:drop-shadow(0 0 10px rgba(255,154,60,.7))"/></svg>')
    head = f'<div class="lh">{ic("graphe", 40, OR, 2)}<span>{titre_}</span></div>'
    leg = "".join(f'<div class="sb" id="§g{k}" style="top:{y + ht + 210}px;font-size:44px;font-weight:600;opacity:0">{tx}</div>'
                  for k, (_, tx) in enumerate(legende))
    i = _carte(c, t0, t1, (R._tag(tag, y - 92) if tag else "") + f'<div class="pn" style="top:{y}px;height:{ht + 160}px">{head}{svg}</div>' + leg)
    c.ops.append(f'tl.to("#{i}k",{{attr:{{"stroke-dashoffset":0}},duration:{max(.8, min(2.2, t1 - t0 - .5)):.2f},ease:"power1.inOut"}},{t0 + .25:.3f});')
    for k, (t, _) in enumerate(legende):
        _entre(c, f"#{i}g{k}", max(t, t0 + .2), .26, 10, 8)
        if k + 1 < len(legende): R._sort(c, f"#{i}g{k}", legende[k + 1][0] - .1, .14)
    return i
