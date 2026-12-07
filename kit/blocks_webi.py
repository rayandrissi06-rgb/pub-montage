#!/usr/bin/env python3
"""Briques du WEBINAIRE Signé (pubs 18-20, 18/11 : « au max de tes capacités, archi beau, full motion design ; qu'on voie bien Rayan
   au moment important, essaie de partager »). Identité : noir / blanc Signé + ROUGE live (#FF3B30) pour l'urgence, VERT (#34C759)
   pour ce qui est validé. Pensées pour le panneau de l'écran partagé (c.split : contenu entre y 300 et 740) mais utilisables partout.
   Règles du kit respectées : aucun tl.call, tout fromTo à départ visible a immediateRender:false, sons posés dans la brique.
   Aucun chiffre inventé : seuls ceux que Rayan dit (3 000 €, 3 chantiers, 10 entreprises, 12 mois, 4 ou 5 concurrents…)."""
import math
from blocks import svg, pop_in, fade_out, _put, ICONS

ICONS.update({
    "play":    "M8 5.5v13l10.5-6.5z",
    "x":       "M6 6l12 12 M18 6 6 18",
    "star":    "M12 3.4l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.8l-5.2 2.8 1-5.9L3.5 9.6l5.9-.8z",
    "filter":  "M3.5 5h17l-6.6 8v6.2l-3.8-1.9V13z",
    "card":    "M3 6.5h18v11H3z M3 10.5h18 M6.5 14.5h4",
    "eye":     "M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
    "refresh": "M19.5 9A8 8 0 0 0 5.2 7.2L3.5 9 M3.5 4.5V9H8 M4.5 15a8 8 0 0 0 14.3 1.8L20.5 15 M20.5 19.5V15H16",
    "unlock":  "M7.5 11V7.5a4.5 4.5 0 0 1 8.7-1.6 M5 11h14v10H5z M12 15v2.5",
    "hammer":  "M14.5 3.5l6 6-2.6 2.6-6-6z M11.6 8.6 3.5 16.7l3.8 3.8 8.1-8.1",
    "chatq":   "M4 5h16v11H9l-5 4z M10 9a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6.9v.4 M12 14.2v.1",
    "money":   "M3 7h18v10H3z M12 14.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z M6 10v4 M18 10v4",
})

RED, GREEN = "#FF3B30", "#34C759"


def _sv(name, size, color="#fff", sw=2.2, extra=""):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" style="stroke:{color};stroke-width:{sw}" {extra}><path d="{ICONS[name]}"/></svg>'


# ───────────────────────── date du live : SAMEDI 18H ─────────────────────────
def date_card(c, layer, t0, t1, cx=540, cy=520, day="SAMEDI", hour="18H", sub=None, t_hour=None, w=470, hard_out=True):
    """Carte-calendrier du live : bandeau rouge « EN DIRECT » (point qui pulse), jour en gros, heure qui monte à t_hour, sous-titre
       (« heure française »). Elle bascule vers l'avant en arrivant (perspective)."""
    did = c.uid("dc"); t_hour = t_hour if t_hour is not None else t0 + 0.35; reps = max(1, int((t1 - t0 - 0.6) / 0.4))
    html = (f'<div class="wdate" id="{did}" style="left:{cx - w / 2:.0f}px;top:{cy - 190:.0f}px;width:{w}px">'
            f'<div class="wdh"><i id="{did}d"></i>EN DIRECT</div><div class="wdb"><div class="wdd">{day}</div>'
            f'<div class="wdt"><span id="{did}h">{hour}</span></div>' + (f'<div class="wds" id="{did}s">{sub}</div>' if sub else "") + '</div></div>')
    ops = (f'tl.fromTo("#{did}",{{opacity:0,rotationX:-80,y:-60,transformPerspective:900,transformOrigin:"50% 0%"}},'
           f'{{opacity:1,rotationX:0,y:0,duration:0.5,ease:"back.out(1.5)"}},{t0:.3f});'
           f'tl.fromTo("#{did}h",{{opacity:0,y:60,scale:0.7}},{{opacity:1,y:0,scale:1,duration:0.32,ease:"back.out(2.2)"}},{t_hour:.3f});'
           f'tl.to("#{did}d",{{opacity:0.2,duration:0.4,yoyo:true,repeat:{reps},ease:"sine.inOut"}},{t0 + 0.4:.3f});')
    if sub: ops += f'tl.fromTo("#{did}s",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.25}},{t_hour + 0.25:.3f});'
    _put(c, layer, html, ops + fade_out(f"#{did}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -2); c.sfx("hit", t0 + 0.35, -5); c.sfx("pop", t_hour, -1)


# ───────────────────────── pile de notifications (appels, prélèvements…) ─────────────────────────
def notif_stack(c, layer, items, t1, top=330, w=900, step=150, hard_out=True):
    """Bandeaux façon téléphone qui tombent l'un après l'autre en haut ; les précédents descendent et s'estompent (pile).
       items = [(t, « titre », « sous-titre », icône, couleur de l'icône)]."""
    sid = c.uid("ns"); x = 540 - w / 2; html = f'<div class="wns" id="{sid}">'; ops = ""
    for k, (t, title, sub, ic, col) in enumerate(items):
        bid = f"{sid}b{k}"
        html += (f'<div class="wnb" id="{bid}" style="left:{x:.0f}px;top:{top}px;width:{w}px">'
                 f'<span class="wnic" style="background:{col}">{_sv(ic, 46, "#fff", 2.2)}</span>'
                 f'<span class="wntx"><b>{title}</b><i>{sub}</i></span><span class="wntm">maintenant</span></div>')
        ops += f'tl.fromTo("#{bid}",{{opacity:0,y:-110,scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.36,ease:"back.out(1.6)"}},{t:.3f});'
        for j in range(k):
            d = k - j
            ops += f'tl.to("#{sid}b{j}",{{y:{d * step},scale:{1 - 0.05 * d:.2f},opacity:{max(0.25, 1 - 0.28 * d):.2f},duration:0.32,ease:"power3.out"}},{t:.3f});'
        c.sfx("notif", t + 0.05, -2); c.sfx("swoosh", t, -6)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{sid}", t1, hard=hard_out))


# ───────────────────────── un lead partagé entre 5 entreprises ─────────────────────────
def lead_share(c, layer, t0, t_split, t1, cy=470, t_dead=None, labels=("TOI", "CONCURRENT", "CONCURRENT", "CONCURRENT", "CONCURRENT"), hard_out=True, scale=1.0):
    """« Les leads sont partagés avec 4 ou 5 concurrents » : une fiche « Nouveau lead » au centre ; à t_split, des traits pointillés
       partent vers 5 tuiles (TOI en blanc + 4 concurrents) et une copie de la fiche file vers chacune. t_dead : « ne décroche pas »
       (pastille rouge, téléphone barré) sur la fiche."""
    lid = c.uid("ls"); n = len(labels); tw, gap = 168, 18; total = n * tw + (n - 1) * gap; x0 = 540 - total / 2; ty = cy + 150
    html = (f'<div class="wls" id="{lid}" style="transform:scale({scale});transform-origin:540px {cy + 80}px"><svg class="wlsv" viewBox="0 0 1080 1920">')
    for k in range(n):
        xk = x0 + k * (tw + gap) + tw / 2
        html += f'<path id="{lid}p{k}" d="M540 {cy + 62} C 540 {cy + 110}, {xk:.0f} {ty - 70}, {xk:.0f} {ty - 6}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    html += "</svg>"
    html += (f'<div class="wlc" id="{lid}c" style="left:{540 - 230}px;top:{cy - 70}px">'
             f'<span class="wlci">{_sv("lead", 50, "#0b0b0b", 2.1)}</span><span class="wlct"><b>Nouveau lead</b><i>Demande de devis</i></span>'
             f'<span class="wlcx" id="{lid}x">{_sv("phoneup", 30, "#fff", 2.4)}<em>NE DÉCROCHE PAS</em></span></div>')
    for k, lab in enumerate(labels):
        xk = x0 + k * (tw + gap); you = k == 0
        html += (f'<div class="wlt{" you" if you else ""}" id="{lid}t{k}" style="left:{xk:.0f}px;top:{ty:.0f}px;width:{tw}px">'
                 f'{_sv("person" if you else "building", 44, "#0b0b0b" if you else "#fff", 2.0)}<b>{lab}</b>'
                 f'<span class="wltd" id="{lid}d{k}">{_sv("doc", 26, "#0b0b0b", 2.2)}</span></div>')
    html += "</div>"
    ops = f'tl.fromTo("#{lid}c",{{opacity:0,y:40,scale:0.85,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.32,ease:"back.out(1.8)"}},{t0:.3f});'
    for k in range(n):
        tk = t_split + 0.07 * k
        ops += (f'tl.fromTo("#{lid}t{k}",{{opacity:0,y:30,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.28,ease:"back.out(2)"}},{tk - 0.12:.3f});'
                f'tl.to("#{lid}p{k}",{{strokeDashoffset:0,duration:0.35,ease:"power2.out"}},{tk:.3f});'
                f'tl.fromTo("#{lid}d{k}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{tk + 0.3:.3f});')
        c.sfx("pop", tk + 0.3, -3 - k * 0.6)
    c.sfx("whoosh", t_split, -3)
    if t_dead:
        ops += (f'tl.fromTo("#{lid}x",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.18,ease:"power3.in"}},{t_dead:.3f});'
                f'tl.to("#{lid}c",{{x:-10,duration:0.05,yoyo:true,repeat:5}},{t_dead + 0.16:.3f});')
        c.sfx("hit", t_dead + 0.16, -3)
    _put(c, layer, html, ops + fade_out(f"#{lid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -2)


# ───────────────────────── contrat d'engagement 12 mois ─────────────────────────
def contract_months(c, layer, t0, t_fill, t_lock, t1, n=12, cy=520, label="ENGAGÉ 12 MOIS", hard_out=True):
    """Contrat : une frise de n mois se remplit (t_fill), puis un cadenas rouge se referme dessus avec « ENGAGÉ 12 MOIS » (t_lock)."""
    kid = c.uid("cm"); w = 860; cw = (w - 60 - (n - 1) * 8) / n
    html = (f'<div class="wcm" id="{kid}" style="left:{540 - w / 2:.0f}px;top:{cy - 160:.0f}px;width:{w}px">'
            f'<div class="wcmh">{_sv("doc", 40, "#0b0b0b", 2.2)}<span>Contrat d\'engagement</span></div><div class="wcmr">')
    for k in range(n): html += f'<i id="{kid}m{k}" style="width:{cw:.1f}px"></i>'
    html += (f'</div><div class="wcml"><span></span><span></span><span class="s"></span></div></div>'
             f'<div class="wcmk" id="{kid}k" style="top:{cy + 130:.0f}px"><span class="wcmb"><span class="wcmp">{_sv("lock", 44, "#fff", 2.4)}</span>{label}</span></div>')
    ops = f'tl.fromTo("#{kid}",{{opacity:0,y:50,rotation:-2,filter:"blur(10px)"}},{{opacity:1,y:0,rotation:0,filter:"blur(0px)",duration:0.34,ease:"back.out(1.6)"}},{t0:.3f});'
    D = max(0.5, min(1.1, t_lock - t_fill - 0.1))
    for k in range(n):
        ops += f'tl.fromTo("#{kid}m{k}",{{backgroundColor:"rgba(11,11,11,.08)"}},{{backgroundColor:"#0b0b0b",duration:0.06,immediateRender:false}},{t_fill + D * k / n:.3f});'
        if k % 3 == 0: c.sfx("tick", t_fill + D * k / n, -6)
    ops += (f'tl.fromTo("#{kid}k",{{opacity:0,scale:1.9,rotation:-8}},{{opacity:1,scale:1,rotation:-3,duration:0.2,ease:"power3.in"}},{t_lock:.3f});'
            f'tl.to("#{kid}",{{y:8,duration:0.07,yoyo:true,repeat:1}},{t_lock + 0.18:.3f});')
    c.sfx("stamp", t_lock + 0.16, -2); c.sfx("bass", t_lock + 0.16, -5)
    _put(c, layer, html, ops + fade_out(f"#{kid}", t1, hard=hard_out) + fade_out(f"#{kid}k", t1, hard=hard_out))
    c.sfx("swoosh", t0, -3)


# ───────────────────────── cadenas : méthode secrète / j'ouvre tout ─────────────────────────
def padlock(c, layer, t0, t1, t_open=None, cx=540, cy=470, size=230, label=None, label_open=None, hard_out=True):
    """Grand cadenas au trait. Fermé à t0 (étiquette `label`, ex. « MÉTHODE SECRÈTE ») ; à t_open l'anse se soulève et pivote, le corps
       s'illumine, des rayons partent, l'étiquette devient `label_open` (« J'OUVRE TOUT »)."""
    pid = c.uid("pl"); s = size
    html = (f'<div class="wpl" id="{pid}" style="left:{cx - s / 2:.0f}px;top:{cy - s * 0.62:.0f}px;width:{s}px;height:{s * 1.24:.0f}px">'
            f'<div class="wplr" id="{pid}r"></div>'
            f'<svg viewBox="0 0 100 124" class="wpls"><path id="{pid}a" class="anse" d="M28 58 V38 a22 22 0 0 1 44 0 V58"/>'
            f'<rect id="{pid}b" x="14" y="56" width="72" height="62" rx="12"/><path class="kh" d="M50 80 v14 M50 80 a5 5 0 1 0 0.01 0"/></svg></div>')
    if label:
        html += (f'<div class="wpll" id="{pid}l" style="top:{cy + s * 0.66:.0f}px"><span id="{pid}l0">{label}</span>'
                 + (f'<span class="o" id="{pid}l1">{label_open}</span>' if label_open else "") + '</div>')
    ops = f'tl.fromTo("#{pid}",{{opacity:0,y:-40,scale:0.7}},{{opacity:1,y:0,scale:1,duration:0.36,ease:"back.out(2)"}},{t0:.3f});'
    if label: ops += f'tl.fromTo("#{pid}l",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.25}},{t0 + 0.2:.3f});'
    c.sfx("swoosh", t0, -2); c.sfx("hit", t0 + 0.3, -6)
    if t_open:
        ops += (f'tl.to("#{pid}a",{{y:-14,rotation:-28,svgOrigin:"72 58",duration:0.32,ease:"back.out(2.5)"}},{t_open:.3f});'
                f'tl.to("#{pid}b",{{fill:"rgba(255,255,255,.95)",duration:0.18}},{t_open + 0.08:.3f});'
                f'tl.fromTo("#{pid}r",{{opacity:0,scale:0.4}},{{opacity:1,scale:1.35,duration:0.5,ease:"power2.out"}},{t_open + 0.05:.3f});'
                f'tl.to("#{pid}r",{{opacity:0,duration:0.5}},{t_open + 0.55:.3f});'
                f'tl.to("#{pid}",{{scale:1.08,duration:0.12,yoyo:true,repeat:1}},{t_open:.3f});')
        if label and label_open:
            ops += f'tl.to("#{pid}l0",{{opacity:0,y:-10,duration:0.12}},{t_open:.3f});tl.fromTo("#{pid}l1",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.2}},{t_open + 0.1:.3f});'
        elif label:
            ops += f'tl.to("#{pid}l0",{{opacity:0,y:-10,filter:"blur(6px)",duration:0.2}},{t_open:.3f});'
        c.sfx("click", t_open, -1); c.sfx("sparkle", t_open + 0.1, -2); c.sfx("bass", t_open + 0.05, -5)
    _put(c, layer, html, ops + fade_out(f"#{pid}", t1, hard=hard_out) + (fade_out(f"#{pid}l", t1, hard=hard_out) if label else ""))


# ───────────────────────── prix barré -> GRATUIT ─────────────────────────
def price_free(c, layer, t0, t_strike, t_free, t1, old="3 000 €", pre="à partir de", new="GRATUIT", cy=470, hard_out=True):
    """Le prix du système (« à partir de 3 000 € ») ; trait rouge à t_strike ; tampon « GRATUIT » qui s'écrase à t_free."""
    fid = c.uid("pf")
    html = (f'<div class="wpf" id="{fid}" style="top:{cy - 110:.0f}px"><div class="wpfp">{pre}</div>'
            f'<div class="wpfo"><span id="{fid}o">{old}</span><i id="{fid}s"></i></div></div>'
            f'<div class="wpfn" id="{fid}n" style="top:{cy + 40:.0f}px"><span>{new}</span></div>')
    ops = (f'tl.fromTo("#{fid}",{{opacity:0,scale:0.8,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(2)"}},{t0:.3f});'
           f'tl.fromTo("#{fid}s",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power3.out"}},{t_strike:.3f});'
           f'tl.to("#{fid}o",{{opacity:0.45,duration:0.2}},{t_strike + 0.1:.3f});'
           f'tl.fromTo("#{fid}n",{{opacity:0,scale:2.2,rotation:-14}},{{opacity:1,scale:1,rotation:-6,duration:0.2,ease:"power3.in"}},{t_free:.3f});'
           f'tl.to("#{fid}",{{y:10,duration:0.07,yoyo:true,repeat:1}},{t_free + 0.18:.3f});')
    c.sfx("money", t0 + 0.05, -5); c.sfx("slash", t_strike, -2); c.sfx("stamp", t_free + 0.17, -1); c.sfx("impact", t_free + 0.17, -6)
    _put(c, layer, html, ops + fade_out(f"#{fid}", t1, hard=hard_out) + fade_out(f"#{fid}n", t1, hard=hard_out))


# ───────────────────────── étapes numérotées ─────────────────────────
def steps(c, layer, items, t1, x=100, y0=330, gap=104, w=880, title=None, t_title=None, hard_out=True):
    """Liste d'étapes 01, 02… : chaque ligne glisse depuis la droite à son temps (icône dans un rond blanc + texte) ; un rail
       vertical relie les numéros. items = [(t, icône, « LES PUBLICITÉS »)]."""
    sid = c.uid("st"); h = gap - 16
    html = f'<div class="wst" id="{sid}">'
    ops = ""
    if title:
        html += f'<div class="wstt" id="{sid}h" style="top:{y0 - 70}px">{title}</div>'
        ops += f'tl.fromTo("#{sid}h",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.25}},{(t_title if t_title is not None else items[0][0] - 0.2):.3f});'
    html += f'<div class="wstr" id="{sid}r" style="left:{x + 47}px;top:{y0 + h / 2}px;height:{gap * (len(items) - 1)}px"></div>'
    ops += f'tl.fromTo("#{sid}r",{{scaleY:0}},{{scaleY:1,duration:{max(0.3, items[-1][0] - items[0][0]):.2f},ease:"none"}},{items[0][0]:.3f});'
    for k, (t, ic, txt) in enumerate(items):
        rid = f"{sid}i{k}"
        html += (f'<div class="wsti" id="{rid}" style="left:{x}px;top:{y0 + k * gap}px;width:{w}px;height:{h}px">'
                 f'<span class="wstn">{k + 1:02d}</span><span class="wstc">{_sv(ic, 40, "#0b0b0b", 2.2)}</span><span class="wstx">{txt}</span></div>')
        ops += (f'tl.fromTo("#{rid}",{{opacity:0,x:120,filter:"blur(8px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.3,ease:"power3.out"}},{t:.3f});'
                f'tl.fromTo("#{rid} .wstc",{{scale:0}},{{scale:1,duration:0.26,ease:"back.out(3)"}},{t + 0.08:.3f});')
        c.sfx("swoosh", t, -4); c.sfx("pop", t + 0.1, -3)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{sid}", t1, hard=hard_out))


# ───────────────────────── fenêtre du live + invités ─────────────────────────
def live_screen(c, layer, t0, t1, guests=(), chat=(), cx=540, top=310, w=820, h=430, host="Rayan · Signé", hard_out=True):
    """Fenêtre de diffusion en direct : barre « ● EN DIRECT » + œil, grande tuile de l'hôte (logo Signé), tuiles d'invités qui
       arrivent (casque + métier). guests = [(t, « Chef d'entreprise », « Rénovation »)] ; chat = [(t, « texte »)] bulles en bas."""
    wid = c.uid("lw"); reps = max(1, int((t1 - t0 - 0.6) / 0.4)); gx = w * 0.56
    html = (f'<div class="wlv" id="{wid}" style="left:{cx - w / 2:.0f}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<div class="wlvb"><span class="wlvp"><i id="{wid}d"></i>EN DIRECT</span><span class="wlve">{_sv("eye", 30, "#fff", 2)}LIVE</span></div>'
            f'<div class="wlvh" style="width:{gx - 30:.0f}px;height:{h - 96}px"><span class="lg"></span><b>{host}</b></div>')
    n = len(guests); cols = 2 if n > 2 else 1; rows = math.ceil(n / cols) if n else 1
    gw = (w - gx - 24 - (cols - 1) * 12) / cols; gh = (h - 96 - (rows - 1) * 12) / rows
    ops = (f'tl.fromTo("#{wid}",{{opacity:0,y:50,scale:0.9,filter:"blur(12px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.36,ease:"back.out(1.5)"}},{t0:.3f});'
           f'tl.to("#{wid}d",{{opacity:0.2,duration:0.4,yoyo:true,repeat:{reps},ease:"sine.inOut"}},{t0 + 0.3:.3f});')
    for k, (t, a, b) in enumerate(guests):
        gid = f"{wid}g{k}"; col, row = k % cols, k // cols
        html += (f'<div class="wlvg" id="{gid}" style="left:{gx + col * (gw + 12):.0f}px;top:{70 + row * (gh + 12):.0f}px;width:{gw:.0f}px;height:{gh:.0f}px">'
                 f'{_sv("helmet", min(54, gh * 0.42), "#fff", 2)}<b>{a}</b><i>{b}</i></div>')
        ops += f'tl.fromTo("#{gid}",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.2)"}},{t:.3f});'
        c.sfx("pop", t, -2 - k * 0.5)
    html += "</div>"
    for k, (t, txt) in enumerate(chat):
        mid = f"{wid}m{k}"
        html += (f'<div class="wlvm" id="{mid}" style="left:{cx - 230 + k * 40:.0f}px;top:{top + h - 30:.0f}px">'
                 f'{_sv("chatq", 30, "#0b0b0b", 2)}<span>{txt}</span></div>')
        ops += f'tl.fromTo("#{mid}",{{opacity:0,y:30,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.26,ease:"back.out(2)"}},{t:.3f});'
        if k: ops += f'tl.to("#{wid}m{k - 1}",{{opacity:0,y:-20,duration:0.2}},{t:.3f});'
        c.sfx("notif", t, -3)
    _put(c, layer, html, ops + fade_out(f"#{wid}", t1, hard=hard_out) + "".join(fade_out(f"#{wid}m{k}", t1, hard=hard_out) for k in range(len(chat))))
    c.sfx("swoosh", t0, -2); c.sfx("ping", t0 + 0.2, -4)


# ───────────────────────── vrais chiffres : les bons comme les moins bons ─────────────────────────
def truth_bars(c, layer, t0, t_bad, t1, cy=520, hard_out=True):
    """Six barres : les vertes montent d'abord (« les bons »), puis deux rouges courtes (« comme les moins bons ») — aucune valeur."""
    bid = c.uid("tb"); H = [0.62, 0.8, 0.55, 0.3, 0.92, 0.22]; bad = {3, 5}; bw, gap = 92, 30; total = 6 * bw + 5 * gap; x0 = 540 - total / 2
    base = cy + 150; html = f'<div class="wtb" id="{bid}"><div class="wtbl" style="top:{base}px"></div>'
    ops = ""
    for k, hh in enumerate(H):
        r = k in bad; hpx = hh * 300
        html += f'<i class="{"r" if r else "g"}" id="{bid}b{k}" style="left:{x0 + k * (bw + gap):.0f}px;top:{base - hpx:.0f}px;width:{bw}px;height:{hpx:.0f}px"></i>'
        tk = (t_bad + 0.08 * (k - 3)) if r else (t0 + 0.08 * k)
        ops += f'tl.fromTo("#{bid}b{k}",{{scaleY:0}},{{scaleY:1,duration:0.35,ease:"back.out(1.6)"}},{tk:.3f});'
    html += (f'<div class="wtbt g" id="{bid}g" style="top:{cy - 200}px;left:{x0 - 10:.0f}px">{_sv("trend", 34, GREEN, 2.6)}LES BONS</div>'
             f'<div class="wtbt r" id="{bid}r" style="top:{cy - 200}px;right:{x0 - 10:.0f}px">LES MOINS BONS</div></div>')
    ops += (f'tl.fromTo("#{bid}g",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.25}},{t0 + 0.2:.3f});'
            f'tl.fromTo("#{bid}r",{{opacity:0,x:30}},{{opacity:1,x:0,duration:0.25}},{t_bad:.3f});')
    c.sfx("swoosh", t0, -3); c.sfx("pop", t0 + 0.3, -3); c.sfx("hit", t_bad + 0.1, -5)
    _put(c, layer, html, ops + fade_out(f"#{bid}", t1, hard=hard_out))


# ───────────────────────── « je casse le marché » : le mot se fend ─────────────────────────
def crack_word(c, layer, t0, t_crack, t1, word="LE MARCHÉ", cy=520, w=760, hard_out=True):
    """Plaque blanche « LE MARCHÉ » ; à t_crack une fissure se dessine, la plaque se fend en deux moitiés qui basculent, éclats,
       flash et secousse."""
    kid = c.uid("ck"); h = 200; x = 540 - w / 2
    crack = f"M{w * .53:.0f} 0 L{w * .49:.0f} {h * .28:.0f} L{w * .56:.0f} {h * .47:.0f} L{w * .5:.0f} {h * .7:.0f} L{w * .54:.0f} {h}"
    L = f"polygon(0 0,53% 0,49% 28%,56% 47%,50% 70%,54% 100%,0 100%)"; R = f"polygon(53% 0,100% 0,100% 100%,54% 100%,50% 70%,56% 47%,49% 28%)"
    slab = f'<div class="wckp">{word}</div>'
    html = (f'<div class="wck" id="{kid}" style="left:{x:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px">'
            f'<div class="wckh" id="{kid}l" style="clip-path:{L}">{slab}</div><div class="wckh" id="{kid}r" style="clip-path:{R}">{slab}</div>'
            f'<svg class="wckc" viewBox="0 0 {w} {h}"><path id="{kid}c" d="{crack}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
    import random
    rnd = random.Random(7)
    for k in range(9):
        html += f'<i class="wckd" id="{kid}d{k}" style="left:{w * .52 + rnd.uniform(-20, 20):.0f}px;top:{h * rnd.uniform(.2, .8):.0f}px"></i>'
    html += "</div>"
    ops = (f'tl.fromTo("#{kid}",{{opacity:0,scale:1.25,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.25,ease:"power3.out"}},{t0:.3f});'
           f'tl.to("#{kid}c",{{strokeDashoffset:0,duration:0.12,ease:"power2.in"}},{t_crack - 0.1:.3f});'
           f'tl.to("#{kid}l",{{x:-46,y:26,rotation:-7,duration:0.45,ease:"power3.out"}},{t_crack + 0.03:.3f});'
           f'tl.to("#{kid}r",{{x:52,y:38,rotation:8,duration:0.45,ease:"power3.out"}},{t_crack + 0.03:.3f});'
           f'tl.to("#{kid}c",{{opacity:0,duration:0.1}},{t_crack + 0.05:.3f});')
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(90, 230)
        ops += (f'tl.fromTo("#{kid}d{k}",{{opacity:1,x:0,y:0,rotation:0}},{{opacity:0,x:{math.cos(a) * d:.0f},y:{math.sin(a) * d + 60:.0f},rotation:{rnd.uniform(-200, 200):.0f},'
                f'duration:0.6,ease:"power2.out",immediateRender:false}},{t_crack + 0.02:.3f});')
    c.flash(t_crack + 0.02, 0.35, 0.25)
    from blocks import shake
    shake(c, t_crack + 0.03, 16)
    c.sfx("hit", t_crack, -1); c.sfx("impact", t_crack + 0.02, -2); c.sfx("bass", t_crack + 0.02, -4); c.sfx("swoosh", t0, -3)
    _put(c, layer, html, ops + fade_out(f"#{kid}", t1, hard=hard_out))


# ───────────────────────── une seule session ─────────────────────────
def one_session(c, layer, t0, t1, rows=(), cy=470, title="SEULE SESSION", hard_out=True):
    """Gros « 1 » dans un cercle qui se trace + « SEULE SESSION » ; rows = [(t, « 2E CHANCE », t_barre)] : lignes barrées en rouge."""
    oid = c.uid("os1")
    html = (f'<div class="wos" id="{oid}" style="top:{cy - 190:.0f}px"><div class="wosn"><svg viewBox="0 0 120 120">'
            f'<circle id="{oid}c" cx="60" cy="60" r="54" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg><b>1</b></div>'
            f'<div class="wost">{title}</div>')
    for k, (t, txt, tx) in enumerate(rows):
        html += f'<div class="wosr" id="{oid}r{k}"><span>{_sv("x", 30, RED, 3)}{txt}</span><i id="{oid}s{k}"></i></div>'
    html += "</div>"
    ops = (f'tl.fromTo("#{oid}",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"}},{t0:.3f});'
           f'tl.to("#{oid}c",{{strokeDashoffset:0,duration:0.5,ease:"power2.inOut"}},{t0 + 0.05:.3f});')
    for k, (t, txt, tx) in enumerate(rows):
        ops += f'tl.fromTo("#{oid}r{k}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.24,ease:"power2.out"}},{t:.3f});'
        if tx: ops += f'tl.fromTo("#{oid}s{k}",{{scaleX:0}},{{scaleX:1,duration:0.16,ease:"power3.out"}},{tx:.3f});tl.to("#{oid}r{k} span",{{opacity:0.5,duration:0.15}},{tx + 0.1:.3f});'; c.sfx("slash", tx, -2)
        c.sfx("pop", t, -3)
    c.sfx("swoosh", t0, -2); c.sfx("write", t0 + 0.05, -4)
    _put(c, layer, html, ops + fade_out(f"#{oid}", t1, hard=hard_out))


# ───────────────────────── 10 places ─────────────────────────
def seat_grid(c, layer, t0, t1, n=10, cols=5, cy=500, size=128, gap=22, extra=None, last=None, icon_name="building", hard_out=True, taken_t=None, label_y=None, taken_step=0.05, taken_n=None):
    """n places en grille (cols par ligne) qui « pop » vite ; extra = (t, « 11 ») : une case de trop qui arrive grisée et reçoit une croix
       rouge ; last = (t, « LA TIENNE ? ») : la dernière place pulse en blanc."""
    gid = c.uid("sg"); rows = math.ceil(n / cols); W = cols * size + (cols - 1) * gap; x0 = 540 - W / 2; y0 = cy - (rows * size + (rows - 1) * gap) / 2
    html = f'<div class="wsg" id="{gid}">'; ops = ""
    for k in range(n):
        x = x0 + (k % cols) * (size + gap); y = y0 + (k // cols) * (size + gap); kid = f"{gid}k{k}"
        html += f'<div class="wsgk" id="{kid}" style="left:{x:.0f}px;top:{y:.0f}px;width:{size}px;height:{size}px">{_sv(icon_name, size * 0.42, "#fff", 2)}<b>{k + 1}</b></div>'
        ops += pop_in(f"#{kid}", t0 + 0.05 * k, d=0.24)
        if k % 2 == 0: c.sfx("pop", t0 + 0.05 * k, -3 - k * 0.3)
    if extra:
        te, lab = extra; kid = f"{gid}x"; x = min(x0 + W + gap * 1.5, 1015 - size); y = y0 + (rows - 1) * (size + gap)   # à droite de la grille
        html += f'<div class="wsgk off" id="{kid}" style="left:{x:.0f}px;top:{y:.0f}px;width:{size}px;height:{size}px"><b>{lab}</b><span class="xx">{_sv("x", size * 0.8, RED, 3.2)}</span></div>'
        ops += pop_in(f"#{kid}", te, d=0.22) + f'tl.fromTo("#{kid} .xx",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.16,ease:"power3.in"}},{te + 0.25:.3f});'
        c.sfx("pop", te, -3); c.sfx("slash", te + 0.25, -2)
    if taken_t is not None:                      # les n-1 premières places se remplissent en blanc, l'une après l'autre (prises)
        for k in range(n - 1 if taken_n is None else taken_n):
            kid = f"{gid}k{k}"; tk = taken_t + taken_step * k
            ops += (f'tl.to("#{kid}",{{backgroundColor:"#ffffff",duration:0.1}},{tk:.3f});tl.to("#{kid} svg",{{stroke:"#0b0b0b",duration:0.1}},{tk:.3f});'
                    f'tl.to("#{kid} b",{{color:"#0b0b0b",duration:0.1}},{tk:.3f});')
            if k % 3 == 0: c.sfx("tick", tk, -5)
    if last and taken_t is not None:             # la dernière reste LIBRE : contour qui pulse
        tl_, txt = last; kid = f"{gid}k{n - 1}"
        if txt: html += f'<div class="wsgl" id="{gid}l" style="top:{label_y if label_y is not None else y0 + rows * (size + gap) + 10:.0f}px">{txt}</div>'
        ops += (f'tl.to("#{kid}",{{scale:1.14,borderColor:"#FF3B30",boxShadow:"0 0 34px rgba(255,59,48,.85)",duration:0.35,yoyo:true,repeat:{max(1, int((t1 - tl_) / 0.35) - 1)},ease:"sine.inOut"}},{tl_:.3f});'
                + (f'tl.fromTo("#{gid}l",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.25,ease:"back.out(2)"}},{tl_ + 0.05:.3f});' if txt else ""))
        c.sfx("ping", tl_, -2); last = None
    if last:
        tl_, txt = last; kid = f"{gid}k{n - 1}"
        html += f'<div class="wsgl" id="{gid}l" style="top:{y0 + rows * (size + gap) + 10:.0f}px">{txt}</div>'
        ops += (f'tl.to("#{kid}",{{backgroundColor:"#ffffff",duration:0.12}},{tl_:.3f});tl.to("#{kid} svg",{{stroke:"#0b0b0b",duration:0.12}},{tl_:.3f});'
                f'tl.to("#{kid} b",{{color:"#0b0b0b",duration:0.12}},{tl_:.3f});'
                f'tl.to("#{kid}",{{scale:1.1,boxShadow:"0 0 40px rgba(255,255,255,.9)",duration:0.35,yoyo:true,repeat:{max(1, int((t1 - tl_) / 0.35) - 1)},ease:"sine.inOut"}},{tl_:.3f});'
                f'tl.fromTo("#{gid}l",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.25,ease:"back.out(2)"}},{tl_ + 0.05:.3f});')
        c.sfx("ping", tl_, -2)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{gid}", t1, hard=hard_out))


# ───────────────────────── groupe de discussion qu'on quitte ─────────────────────────
def group_left(c, layer, t0, msgs, t1, title="Agences BTP", top=320, w=820, hard_out=True):
    """En-tête de groupe de discussion ; des messages système « ████ a quitté le groupe » arrivent l'un sous l'autre (noms masqués)."""
    gid = c.uid("gl"); x = 540 - w / 2
    html = (f'<div class="wgl" id="{gid}" style="left:{x:.0f}px;top:{top}px;width:{w}px"><div class="wglh"><span class="wgla">{_sv("users", 42, "#fff", 2)}</span>'
            f'<span class="wglt"><b>{title}</b><i>groupe</i></span></div>')
    ops = f'tl.fromTo("#{gid}",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.6)"}},{t0:.3f});'
    for k, (t, wbar) in enumerate(msgs):
        mid = f"{gid}m{k}"
        html += f'<div class="wglm" id="{mid}"><span><i style="width:{wbar}px"></i> a quitté le groupe</span></div>'
        ops += f'tl.fromTo("#{mid}",{{opacity:0,y:24,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.24,ease:"back.out(2)"}},{t:.3f});'
        c.sfx("notif", t, -4 - k)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{gid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -3)


# ───────────────────────── balance : pour / contre ─────────────────────────
def balance(c, layer, t0, t_tilt, t1, left="POUR", right="CONTRE", cx=540, cy=470, hard_out=True):
    """Balance au trait : elle oscille, puis penche du côté « POUR » à t_tilt."""
    bid = c.uid("bl")
    html = (f'<div class="wbl" id="{bid}" style="left:{cx - 330:.0f}px;top:{cy - 200:.0f}px"><svg viewBox="0 0 660 400" class="wblv">'
            f'<path d="M330 70 V360 M250 362 H410"/><circle cx="330" cy="62" r="12"/>'
            f'<g id="{bid}b"><path d="M90 92 H570"/><g id="{bid}l"><path d="M90 92 L40 210 M90 92 L140 210"/><path class="pan" d="M28 210 H152 a62 30 0 0 1-124 0z"/></g>'
            f'<g id="{bid}r"><path d="M570 92 L520 210 M570 92 L620 210"/><path class="pan" d="M508 210 H632 a62 30 0 0 1-124 0z"/></g></g></svg>'
            f'<div class="wbll" id="{bid}tl" style="left:30px">{left}</div><div class="wbll" id="{bid}tr" style="right:30px">{right}</div></div>')
    ops = (f'tl.fromTo("#{bid}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.3,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{bid}b",{{rotation:-6,svgOrigin:"330 92"}},{{rotation:6,svgOrigin:"330 92",duration:0.42,yoyo:true,repeat:{max(0, int((t_tilt - t0 - 0.2) / 0.42) - 1)},ease:"sine.inOut",immediateRender:false}},{t0 + 0.2:.3f});'
           f'tl.to("#{bid}b",{{rotation:-12,svgOrigin:"330 92",duration:0.5,ease:"back.out(2)"}},{t_tilt:.3f});'
           f'tl.to("#{bid}tl",{{y:44,scale:1.12,color:"{GREEN}",duration:0.5,ease:"back.out(2)"}},{t_tilt:.3f});'
           f'tl.to("#{bid}tr",{{y:-44,opacity:0.5,duration:0.5,ease:"back.out(2)"}},{t_tilt:.3f});'
           f'tl.to("#{bid}l",{{rotation:12,svgOrigin:"90 92",duration:0.5,ease:"back.out(2)"}},{t_tilt:.3f});'
           f'tl.to("#{bid}r",{{rotation:12,svgOrigin:"570 92",duration:0.5,ease:"back.out(2)"}},{t_tilt:.3f});')
    c.sfx("swoosh", t0, -3); c.sfx("bass", t_tilt + 0.1, -5); c.sfx("check", t_tilt + 0.3, -3)
    _put(c, layer, html, ops + fade_out(f"#{bid}", t1, hard=hard_out))


# ───────────────────────── lecteur vidéo qui s'arrête au moment intéressant ─────────────────────────
def video_cut(c, layer, t0, t_stop, t_x, t1, cy=500, w=800, hard_out=True):
    """Lecteur : la barre de lecture avance puis se FIGE (t_stop) — « La suite est payante » avec un cadenas ; à t_x, grande croix rouge."""
    vid = c.uid("vc"); h = w * 9 / 16
    html = (f'<div class="wvc" id="{vid}" style="left:{540 - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px">'
            f'<span class="wvcp">{_sv("play", 70, "#fff", 2)}</span>'
            f'<div class="wvcl" id="{vid}l">{_sv("lock", 44, "#fff", 2.2)}<b>La suite est payante</b></div>'
            f'<div class="wvcb"><i id="{vid}p"></i><em id="{vid}h"></em></div><span class="wvcx" id="{vid}x">{_sv("x", 300, RED, 2.6)}</span></div>')
    pos = 0.38 * (w - 60)
    ops = (f'tl.fromTo("#{vid}",{{opacity:0,scale:0.88,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{vid}p",{{width:0}},{{width:{pos:.0f},duration:{max(0.3, t_stop - t0 - 0.1):.2f},ease:"none"}},{t0 + 0.1:.3f});'
           f'tl.fromTo("#{vid}h",{{x:0}},{{x:{pos:.0f},duration:{max(0.3, t_stop - t0 - 0.1):.2f},ease:"none"}},{t0 + 0.1:.3f});'
           f'tl.fromTo("#{vid}l",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)"}},{t_stop:.3f});'
           f'tl.fromTo("#{vid}x",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.18,ease:"power3.in"}},{t_x:.3f});')
    c.sfx("swoosh", t0, -3); c.sfx("click", t_stop, -2); c.sfx("hit", t_stop + 0.05, -6); c.sfx("slash", t_x + 0.15, -2)
    _put(c, layer, html, ops + fade_out(f"#{vid}", t1, hard=hard_out))


# ───────────────────────── semaine de chantier puis le soir ─────────────────────────
def week_grind(c, layer, t0, t_night, t1, days=("LUN", "MAR", "MER", "JEU", "VEN", "SAM"), cy=440, word="MARKETING ?", hard_out=True):
    """Une colonne par jour qui se remplit d'un casque (le chantier) ; à t_night la lune se lève et « MARKETING ? » arrive, flou."""
    gid = c.uid("wg"); n = len(days); cw, gap = 128, 16; W = n * cw + (n - 1) * gap; x0 = 540 - W / 2
    html = f'<div class="wwg" id="{gid}">'; ops = ""
    D = max(0.6, t_night - t0 - 0.3)
    for k, d in enumerate(days):
        kid = f"{gid}k{k}"; tk = t0 + D * k / n
        html += f'<div class="wwgd" id="{kid}" style="left:{x0 + k * (cw + gap):.0f}px;top:{cy - 120:.0f}px;width:{cw}px"><i>{d}</i><span id="{kid}h">{_sv("helmet", 64, "#0b0b0b", 2)}</span></div>'
        ops += (f'tl.fromTo("#{kid}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.04 * k:.3f});'
                f'tl.fromTo("#{kid}h",{{opacity:0,scale:0.3,backgroundColor:"rgba(255,255,255,0)"}},{{opacity:1,scale:1,backgroundColor:"#ffffff",duration:0.22,ease:"back.out(3)"}},{tk + 0.15:.3f});')
        c.sfx("pop", tk + 0.15, -4 - 0.3 * k)
    html += (f'<div class="wwgn" id="{gid}n" style="top:{cy + 80:.0f}px">{_sv("moon", 70, "#fff", 2)}<b>{word}</b></div></div>')
    ops += (f'tl.to("#{gid} .wwgd",{{opacity:0.35,duration:0.3}},{t_night:.3f});'
            f'tl.fromTo("#{gid}n",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.35,ease:"power2.out"}},{t_night:.3f});'
            f'tl.to("#{gid}n b",{{filter:"blur(3px)",opacity:0.7,duration:0.5,yoyo:true,repeat:{max(1, int((t1 - t_night - 0.5) / 0.5))},ease:"sine.inOut"}},{t_night + 0.4:.3f});')
    c.sfx("swoosh", t_night, -3)
    _put(c, layer, html, ops + fade_out(f"#{gid}", t1, hard=hard_out))


# ───────────────────────── trois questions ─────────────────────────
def three_q(c, layer, items, t1, cy=500, title="AVANT DE SIGNER", t_title=None, hard_out=True):
    """Trois cartes « ? » numérotées qui se retournent l'une après l'autre. items = [t1, t2, t3]."""
    qid = c.uid("tq"); cw, gap = 250, 30; W = 3 * cw + 2 * gap; x0 = 540 - W / 2
    html = f'<div class="wtq" id="{qid}"><div class="wtqt" id="{qid}h" style="top:{cy - 210:.0f}px">{title}</div>'
    ops = f'tl.fromTo("#{qid}h",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.25}},{(t_title if t_title is not None else items[0] - 0.15):.3f});'
    for k, t in enumerate(items):
        kid = f"{qid}k{k}"
        html += f'<div class="wtqc" id="{kid}" style="left:{x0 + k * (cw + gap):.0f}px;top:{cy - 130:.0f}px;width:{cw}px"><b>?</b><i>QUESTION {k + 1}</i></div>'
        ops += f'tl.fromTo("#{kid}",{{opacity:0,rotationY:-90,transformPerspective:800}},{{opacity:1,rotationY:0,duration:0.4,ease:"back.out(1.7)"}},{t:.3f});'
        c.sfx("whoosh", t, -5); c.sfx("pop", t + 0.15, -3)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{qid}", t1, hard=hard_out))


# ───────────────────────── pastille d'échéance ─────────────────────────
def deadline(c, layer, t0, t1, text="JUSQU'À VENDREDI", y=330, hard_out=False):
    """Pastille rouge avec horloge qui tourne : la date limite."""
    did = c.uid("dl"); reps = max(1, int((t1 - t0 - 0.4) / 0.8))
    html = f'<div class="wdl" id="{did}" style="top:{y - 40}px"><span><span class="ck" id="{did}c">{_sv("clock", 40, "#fff", 2.4)}</span>{text}</span></div>'
    ops = (f'tl.fromTo("#{did}",{{opacity:0,y:-40,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(2)"}},{t0:.3f});'
           f'tl.to("#{did}c",{{rotation:360,duration:0.8,repeat:{reps},ease:"none"}},{t0 + 0.2:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{did}", t1, hard=hard_out))
    c.sfx("pop", t0, -2); c.sfx("tick", t0 + 0.3, -4); c.sfx("tick", t0 + 0.6, -5)


# ───────────────────────── étiquette de nom (Rayan, Signé) ─────────────────────────
def name_tag(c, layer, t0, t1, name="Rayan", role="Fondateur de Signé", y=330, logo="assets/signe-white.png", hard_out=True):
    """Bandeau nom façon reportage : trait blanc qui se trace, logo Signé, nom en gras, fonction en dessous."""
    nid = c.uid("nt")
    html = (f'<div class="wnt" id="{nid}" style="top:{y}px"><span class="wntl" style="background-image:url({logo})"></span>'
            f'<span class="wntt"><b>{name}</b><i>{role}</i></span><em id="{nid}u"></em></div>')
    ops = (f'tl.fromTo("#{nid}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:0.35,ease:"power3.out"}},{t0:.3f});'
           f'tl.fromTo("#{nid}u",{{scaleX:0}},{{scaleX:1,duration:0.45,ease:"power2.out"}},{t0 + 0.1:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{nid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -3)


# ───────────────────────── réactions d'agences mécontentes ─────────────────────────
def angry_row(c, layer, t0, t1, n=3, cy=520, label="AGENCES", hard_out=True):
    """Trois bâtiments « agence » qui arrivent puis virent au rouge l'un après l'autre avec un « ! » qui tremble."""
    aid = c.uid("ar"); s, gap = 170, 40; W = n * s + (n - 1) * gap; x0 = 540 - W / 2
    html = f'<div class="war" id="{aid}">'
    ops = ""
    for k in range(n):
        kid = f"{aid}k{k}"; tk = t0 + 0.18 * k
        html += (f'<div class="wark" id="{kid}" style="left:{x0 + k * (s + gap):.0f}px;top:{cy - s / 2:.0f}px;width:{s}px;height:{s}px">'
                 f'{_sv("building", 86, "#fff", 2)}<span class="bang" id="{kid}b">!</span></div>')
        ops += (pop_in(f"#{kid}", tk) + f'tl.to("#{kid}",{{borderColor:"{RED}",boxShadow:"0 0 34px rgba(255,59,48,.7)",duration:0.15}},{tk + 0.35:.3f});'
                f'tl.to("#{kid} svg",{{stroke:"{RED}",duration:0.15}},{tk + 0.35:.3f});'
                f'tl.fromTo("#{kid}b",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.16,ease:"power3.in"}},{tk + 0.35:.3f});'
                f'tl.to("#{kid}b",{{rotation:12,duration:0.08,yoyo:true,repeat:{max(1, int((t1 - tk - 0.6) / 0.08))}}},{tk + 0.55:.3f});')
        c.sfx("pop", tk, -3); c.sfx("hit", tk + 0.35, -7)
    html += f'<div class="warl" id="{aid}l" style="top:{cy + s / 2 + 18:.0f}px">{label}</div></div>'
    ops += f'tl.fromTo("#{aid}l",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.22}},{t0 + 0.3:.3f});'
    _put(c, layer, html, ops + fade_out(f"#{aid}", t1, hard=hard_out))


# ───────────────────────── pastilles compactes ─────────────────────────
def tags(c, layer, items, t1, y=480, hard_out=True):
    """Pastilles blanches compactes (icône + mot) qui « pop » l'une après l'autre, centrées, dans la zone sûre (x 65-1015).
       items = [(t, icône, « texte »)]."""
    gid = c.uid("tg"); html = f'<div class="wtg" id="{gid}" style="top:{y - 36:.0f}px">'; ops = ""
    for k, (tk, ic, txt) in enumerate(items):
        html += f'<span class="wtgk" id="{gid}k{k}">{_sv(ic, 34, "#0b0b0b", 2.4)}<span>{txt}</span></span>'
        ops += pop_in(f"#{gid}k{k}", tk); c.sfx("pop", tk, -2 - k * 0.5)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{gid}", t1, hard=hard_out))


# ───────────────────────── carte de candidature (appel à l'action) ─────────────────────────
def apply_card(c, layer, t0, t_click, t_valid, t1, cy=520, w=640, sub="Webinaire Signé · samedi 18h",
               fields=(("Entreprise", "Votre entreprise du BTP"), ("Avis clients", "★★★★★")), button="CANDIDATER", hard_out=True,
               stamp="VALIDÉ", stamp_color="#34C759", title="Candidature"):
    """Carte blanche « Candidature » : les champs se remplissent, le curseur clique sur le bouton (t_click, il passe au vert
       « ENVOYÉE »), puis un tampon « VALIDÉ » s'écrase dessus (t_valid)."""
    aid = c.uid("ap"); cur = c.uid("apc"); x = 540 - w / 2; top = cy - 190
    html = (f'<div class="wap" id="{aid}" style="left:{x:.0f}px;top:{top:.0f}px;width:{w}px">'
            f'<div class="waph">{_sv("doc", 36, "#0b0b0b", 2.3)}<b>{title}</b></div><div class="waps">{sub}</div>')
    for k, (lab, val) in enumerate(fields):
        html += f'<div class="wapf"><i>{lab}</i><div class="wapv"><span id="{aid}v{k}">{val}</span></div></div>'
    html += (f'<div class="wapb" id="{aid}b"><span id="{aid}b0">{button}</span><span class="ok" id="{aid}b1">{_sv("check", 30, "#fff", 3)}ENVOYÉE</span></div>'
             f'<div class="wapt" id="{aid}t"><span style="color:{stamp_color};border-color:{stamp_color}">{stamp}</span></div></div>'
             f'<svg class="cursor" id="{cur}" viewBox="0 0 24 24" style="left:{x + w - 170:.0f}px;top:{top + 330:.0f}px">'
             f'<path d="M5 2.5 19 12.2l-6.3 1.3 3.7 7.1-2.7 1.4-3.6-7.2L5 19.2z" fill="#fff" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/></svg>')
    ops = f'tl.fromTo("#{aid}",{{opacity:0,y:60,scale:0.9,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.32,ease:"back.out(1.6)"}},{t0:.3f});'
    D = max(0.25, (t_click - 0.35 - t0 - 0.25) / len(fields))
    for k in range(len(fields)):
        tk = t0 + 0.25 + k * D
        ops += f'tl.fromTo("#{aid}v{k}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{max(0.18, D - 0.06):.2f},ease:"steps(10)"}},{tk:.3f});'
        for j in range(3): c.sfx("tick", tk + j * D / 4, -7)
    ops += (f'tl.fromTo("#{cur}",{{opacity:0,x:150,y:160}},{{opacity:1,x:0,y:0,duration:0.32,ease:"power2.out"}},{t_click - 0.36:.3f});'
            f'tl.to("#{cur}",{{scale:0.82,duration:0.07,yoyo:true,repeat:1}},{t_click:.3f});'
            f'tl.to("#{aid}b",{{scale:0.94,duration:0.08,yoyo:true,repeat:1}},{t_click:.3f});'
            f'tl.to("#{aid}b",{{backgroundColor:"#34C759",duration:0.12}},{t_click + 0.08:.3f});'
            f'tl.to("#{aid}b0",{{opacity:0,duration:0.06}},{t_click + 0.08:.3f});tl.to("#{aid}b1",{{opacity:1,duration:0.12}},{t_click + 0.1:.3f});'
            f'tl.to("#{cur}",{{opacity:0,duration:0.15}},{t_click + 0.35:.3f});'
            + (f'tl.fromTo("#{aid}t",{{opacity:0,scale:2.2,rotation:-16}},{{opacity:1,scale:1,rotation:-9,duration:0.2,ease:"power3.in"}},{t_valid:.3f});'
               f'tl.to("#{aid}",{{y:8,duration:0.07,yoyo:true,repeat:1}},{t_valid + 0.18:.3f});' if t_valid else ""))
    c.sfx("swoosh", t0, -2); c.sfx("pop", t0 + 0.02, -2); c.sfx("click", t_click, 0); c.sfx("check", t_click + 0.1, -2)
    if t_valid: c.sfx("stamp", t_valid + 0.17, -1); c.sfx("bass", t_valid + 0.17, -6)
    _put(c, layer, html, ops + fade_out(f"#{aid}", t1, hard=hard_out) + fade_out(f"#{cur}", t1, hard=True))


# ───────────────────────── pastille simple ─────────────────────────
def pill(c, layer, t0, t1, text, y=600, color="#FF3B30", icon_name=None, hard_out=True):
    """Pastille pleine (rouge par défaut) qui « pop » : un verdict court (« 0 RÉSULTAT »)."""
    pid = c.uid("pi")
    html = (f'<div class="wpi" id="{pid}" style="top:{y - 40:.0f}px"><span style="background:{color}">'
            + (_sv(icon_name, 38, "#fff", 2.6) if icon_name else "") + f'{text}</span></div>')
    _put(c, layer, html, pop_in(f"#{pid}", t0) + fade_out(f"#{pid}", t1, hard=hard_out))
    c.sfx("pop", t0, -2); c.sfx("hit", t0 + 0.05, -6)


# ═════════════════════════ IMMOBILIER (pubs 21-23, 18/11 : agents immobiliers) ═════════════════════════
ICONS.update({
    "key":    "M8.5 15.5a4.5 4.5 0 1 1 3.9-6.7L21 8.8v3.4h-2.4v2.4h-2.6v-2.4h-3.6a4.5 4.5 0 0 1-3.9 3.3z M7.5 12.2h.01",
    "ban":    "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M5.6 5.6l12.8 12.8",
    "map":    "M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20z M9 4v13.5 M15 6.5V20",
})


def ban_call(c, layer, t0, t_ban, t1, cx=540, cy=470, size=210, label="SANS SON ACCORD", hard_out=True):
    """Appel interdit : un téléphone dans un rond blanc ; à t_ban un cercle rouge barré se trace dessus, secousse, étiquette rouge."""
    bid = c.uid("bc"); s = size
    html = (f'<div class="wbc" id="{bid}" style="left:{cx - s / 2:.0f}px;top:{cy - s / 2:.0f}px;width:{s}px;height:{s}px">'
            f'<span class="wbcp">{_sv("phoneup", s * 0.46, "#0b0b0b", 2.2)}</span>'
            f'<svg class="wbcx" viewBox="0 0 100 100"><circle id="{bid}c" cx="50" cy="50" r="45" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<path id="{bid}s" d="M18 18 L82 82" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>'
            f'<div class="wpi" id="{bid}l" style="top:{cy + s / 2 + 12:.0f}px"><span style="background:{RED}">{label}</span></div>')
    ops = (pop_in(f"#{bid}", t0, d=0.3) +
           f'tl.to("#{bid}c",{{strokeDashoffset:0,duration:0.28,ease:"power2.inOut"}},{t_ban:.3f});'
           f'tl.to("#{bid}s",{{strokeDashoffset:0,duration:0.14,ease:"power3.in"}},{t_ban + 0.24:.3f});'
           f'tl.to("#{bid}",{{x:10,duration:0.05,yoyo:true,repeat:5}},{t_ban + 0.38:.3f});' + pop_in(f"#{bid}l", t_ban + 0.4, d=0.24))
    c.sfx("pop", t0, -2); c.sfx("slash", t_ban + 0.24, -1); c.sfx("hit", t_ban + 0.38, -3)
    _put(c, layer, html, ops + fade_out(f"#{bid}", t1, hard=hard_out) + fade_out(f"#{bid}l", t1, hard=hard_out))


def sale_sign(c, layer, t0, t1, cx=540, cy=470, w=440, text="À VENDRE", sub="Propriétaire", hard_out=True):
    """Panneau d'agence planté sur son poteau : bandeau rouge « À VENDRE », corps blanc (maison + sous-titre) ; il tombe et se balance."""
    sid = c.uid("ss"); reps = max(1, int((t1 - t0 - 0.8) / 0.5))
    html = (f'<div class="wss" id="{sid}" style="left:{cx - w / 2:.0f}px;top:{cy - 190:.0f}px;width:{w}px">'
            f'<div class="wssb"><div class="wssh">{text}</div><div class="wssc">{_sv("house", 70, "#0b0b0b", 2)}<b>{sub}</b></div></div>'
            f'<i class="wssp"></i></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,y:-260,rotation:-14,transformOrigin:"50% 100%"}},{{opacity:1,y:0,rotation:0,duration:0.6,ease:"bounce.out"}},{t0:.3f});'
           f'tl.to("#{sid} .wssb",{{rotation:2.5,transformOrigin:"50% 100%",duration:0.5,yoyo:true,repeat:{reps},ease:"sine.inOut"}},{t0 + 0.6:.3f});')
    c.sfx("swoosh", t0, -2); c.sfx("hit", t0 + 0.45, -4)
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))


def month_track(c, layer, t0, t_end, t1, n=9, cy=470, unit="MOIS", hard_out=True):
    """« 9 mois avant de vendre » : grand compteur qui monte de 1 à n et une frise de n cases qui se remplissent jusqu'à t_end."""
    mid = c.uid("mt"); cw, gap = 88, 10; W = n * cw + (n - 1) * gap; x0 = 540 - W / 2
    html = (f'<div class="wmt" id="{mid}"><div class="wmtn" style="top:{cy - 190:.0f}px"><b id="{mid}v">1</b> <span>{unit}</span></div>')
    for k in range(n):
        html += f'<i class="wmtc" id="{mid}k{k}" style="left:{x0 + k * (cw + gap):.0f}px;top:{cy + 40:.0f}px;width:{cw}px"><em>{k + 1}</em></i>'
    html += "</div>"
    D = max(0.4, t_end - t0 - 0.2)
    ops = (f'tl.fromTo("#{mid} .wmtn",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)"}},{t0:.3f});'
           f'var _m{mid}={{v:1}};tl.fromTo(_m{mid},{{v:1}},{{v:{n},duration:{D:.2f},ease:"none",onUpdate:function(){{'
           f'document.getElementById("{mid}v").textContent=Math.round(this.targets()[0].v)}}}},{t0 + 0.1:.3f});')
    for k in range(n):
        tk = t0 + 0.1 + D * k / max(1, n - 1)
        ops += f'tl.fromTo("#{mid}k{k}",{{opacity:0.25,backgroundColor:"rgba(255,255,255,0.06)"}},{{opacity:1,backgroundColor:"#ffffff",duration:0.12,immediateRender:false}},{tk:.3f});'
        c.sfx("tick", tk, -5)
    ops += f'tl.set("#{mid} .wmtc",{{opacity:0.25}},{t0 - 0.01:.3f});'
    c.sfx("swoosh", t0, -3)
    _put(c, layer, html, ops + fade_out(f"#{mid}", t1, hard=hard_out))


def agency_compare(c, layer, t0, t_pick, t1, n=4, cy=480, labels=None, pick_label="1ER CONTACT", hard_out=True):
    """« Il compare les agences » : n agences, une loupe passe de l'une à l'autre ; à t_pick la 1re s'allume (« 1ER CONTACT »), les autres s'éteignent."""
    aid = c.uid("ac"); labels = labels or [f"AGENCE {chr(65 + k)}" for k in range(n)]; tw, gap = 196, 22; W = n * tw + (n - 1) * gap; x0 = 540 - W / 2
    html = f'<div class="wac" id="{aid}">'
    for k in range(n):
        html += (f'<div class="wack" id="{aid}k{k}" style="left:{x0 + k * (tw + gap):.0f}px;top:{cy - 95:.0f}px;width:{tw}px">'
                 f'{_sv("building", 64, "#fff", 2)}<b>{labels[k]}</b></div>')
    html += (f'<span class="wacl" id="{aid}l" style="left:{x0 + tw / 2 - 45:.0f}px;top:{cy - 210:.0f}px">{_sv("search", 90, "#fff", 2.4)}</span>'
             f'<div class="wacp" id="{aid}p" style="left:{x0 - 20:.0f}px;top:{cy + 110:.0f}px;width:{tw + 40}px"><span>{pick_label}</span></div></div>')
    ops = "".join(pop_in(f"#{aid}k{k}", t0 + 0.07 * k, d=0.24) for k in range(n))
    ops += f'tl.fromTo("#{aid}l",{{opacity:0}},{{opacity:1,duration:0.2}},{t0 + 0.3:.3f});'
    steps = [n - 1, 1, n - 2, 0] if n >= 3 else [1, 0]
    span = max(0.6, t_pick - t0 - 0.5)
    for j, k in enumerate(steps):
        ops += f'tl.to("#{aid}l",{{x:{k * (tw + gap):.0f},duration:{span / len(steps) * 0.8:.2f},ease:"power2.inOut"}},{t0 + 0.35 + j * span / len(steps):.3f});'
    ops += (f'tl.to("#{aid}k0",{{backgroundColor:"#ffffff",scale:1.08,duration:0.18,ease:"back.out(3)"}},{t_pick:.3f});'
            f'tl.to("#{aid}k0 svg",{{stroke:"#0b0b0b",duration:0.12}},{t_pick:.3f});tl.to("#{aid}k0 b",{{color:"#0b0b0b",duration:0.12}},{t_pick:.3f});'
            + "".join(f'tl.to("#{aid}k{k}",{{opacity:0.35,duration:0.25}},{t_pick:.3f});' for k in range(1, n))
            + f'tl.to("#{aid}l",{{opacity:0,duration:0.15}},{t_pick:.3f});' + pop_in(f"#{aid}p", t_pick + 0.1, d=0.26))
    c.sfx("swoosh", t0, -3); c.sfx("ping", t_pick, -2); c.sfx("check", t_pick + 0.12, -3)
    _put(c, layer, html + "", ops + fade_out(f"#{aid}", t1, hard=hard_out))


def zone_map(c, layer, t0, t1, cx=540, cy=470, w=800, h=360, label="VOTRE ZONE", t_pins=(), hard_out=True):
    """Ciblage local : un plan de ville stylisé (rues), un rayon qui pulse autour de l'agence, des maisons qui « pop » dans la zone."""
    zid = c.uid("zm"); import random as _r; rnd = _r.Random(11)
    streets = "".join(f'<path d="M{rnd.randint(0, w)} 0 L{rnd.randint(0, w)} {h}"/>' for _ in range(6)) + \
              "".join(f'<path d="M0 {rnd.randint(0, h)} L{w} {rnd.randint(0, h)}"/>' for _ in range(5))
    html = (f'<div class="wzm" id="{zid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px">'
            f'<svg class="wzms" viewBox="0 0 {w} {h}">{streets}</svg>'
            f'<i class="wzmr" id="{zid}r"></i><i class="wzmr" id="{zid}r2"></i>'
            f'<span class="wzmc">{_sv("pin", 54, "#fff", 2.4)}</span><span class="wzml" id="{zid}l">{label}</span>')
    pts = [(0.30, 0.30), (0.68, 0.36), (0.40, 0.72), (0.62, 0.70), (0.24, 0.55), (0.76, 0.58)]
    ops = (f'tl.fromTo("#{zid}",{{opacity:0,scale:0.9,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{zid}r",{{scale:0.2,opacity:0.9}},{{scale:1,opacity:0.25,duration:1.0,repeat:{max(1, int((t1 - t0) / 1.0))},ease:"power1.out",immediateRender:false}},{t0 + 0.2:.3f});'
           f'tl.fromTo("#{zid}r2",{{scale:0.2,opacity:0.9}},{{scale:1,opacity:0.25,duration:1.0,repeat:{max(1, int((t1 - t0) / 1.0) - 1)},ease:"power1.out",immediateRender:false}},{t0 + 0.7:.3f});'
           + pop_in(f"#{zid}l", t0 + 0.25, d=0.24))
    for k, tp in enumerate(t_pins):
        px, py = pts[k % len(pts)]
        html += f'<span class="wzmh" id="{zid}h{k}" style="left:{px * w - 26:.0f}px;top:{py * h - 26:.0f}px">{_sv("house", 30, "#0b0b0b", 2.4)}</span>'
        ops += pop_in(f"#{zid}h{k}", tp, d=0.22); c.sfx("pop", tp, -4 - k * 0.5)
    html += "</div>"
    c.sfx("swoosh", t0, -2); c.sfx("ping", t0 + 0.2, -4)
    _put(c, layer, html, ops + fade_out(f"#{zid}", t1, hard=hard_out))


def stop_sign(c, layer, t0, t1, cx=540, cy=470, size=280, text="STOP", hard_out=True):
    """Panneau STOP rouge (octogone, liseré blanc) qui s'écrase en tournant ; secousse."""
    sid = c.uid("st"); s = size
    oct_ = " ".join(f"{50 + 47 * math.cos(math.pi / 8 + k * math.pi / 4):.1f},{50 + 47 * math.sin(math.pi / 8 + k * math.pi / 4):.1f}" for k in range(8))
    html = (f'<div class="wsp" id="{sid}" style="left:{cx - s / 2:.0f}px;top:{cy - s / 2:.0f}px;width:{s}px;height:{s}px">'
            f'<svg viewBox="0 0 100 100"><polygon points="{oct_}"/></svg><b>{text}</b></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,scale:2.4,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:0.24,ease:"power3.in"}},{t0:.3f});'
           f'tl.to("#{sid}",{{scale:1.06,duration:0.1,yoyo:true,repeat:1}},{t0 + 0.24:.3f});')
    from blocks import shake
    shake(c, t0 + 0.24, 14); c.sfx("impact", t0 + 0.22, -2); c.sfx("hit", t0 + 0.24, -2)
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))


def chase(c, layer, t0, t1, n=4, cx=540, cy=470, r=230, center="1 PROPRIÉTAIRE", you=True, hard_out=True):
    """Tout le monde court après le même propriétaire : maison au centre, agences (dont « VOUS ») sur un cercle, flèches qui foncent vers elle."""
    hid = c.uid("ch")
    html = (f'<div class="wch" id="{hid}"><svg class="wchv" viewBox="0 0 1080 1920">')
    pos = []
    m = n + (1 if you else 0)
    for k in range(m):
        a = math.pi * (0.9 + 1.2 * k / max(1, m - 1))            # arc du haut (gauche -> droite)
        x, y = cx + r * 1.55 * math.cos(a), cy + r * 0.62 * math.sin(a) - 30
        pos.append((x, y)); html += f'<path id="{hid}a{k}" d="M{x:.0f} {y:.0f} L{cx + (x - cx) * 0.32:.0f} {cy + (y - cy) * 0.32:.0f}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
    html += "</svg>"
    html += f'<div class="wchh" id="{hid}h" style="left:{cx - 85:.0f}px;top:{cy - 75:.0f}px">{_sv("house", 74, "#0b0b0b", 2.2)}<b>{center}</b></div>'
    ops = pop_in(f"#{hid}h", t0, d=0.3)
    for k, (x, y) in enumerate(pos):
        me = you and k == 0
        html += (f'<div class="wchk{" me" if me else ""}" id="{hid}k{k}" style="left:{x - 70:.0f}px;top:{y - 55:.0f}px">'
                 f'{_sv("person" if me else "building", 44, "#0b0b0b" if me else "#fff", 2)}<b>{"VOUS" if me else "AGENCE"}</b></div>')
        tk = t0 + 0.25 + 0.12 * k
        ops += (pop_in(f"#{hid}k{k}", tk, d=0.24) + f'tl.to("#{hid}a{k}",{{strokeDashoffset:0,duration:0.35,ease:"power2.out"}},{tk + 0.15:.3f});'
                f'tl.to("#{hid}k{k}",{{x:{(cx - x) * 0.12:.0f},y:{(cy - y) * 0.12:.0f},duration:0.5,yoyo:true,repeat:{max(1, int((t1 - tk) / 0.5) - 1)},ease:"sine.inOut"}},{tk + 0.4:.3f});')
        c.sfx("pop", tk, -4)
    c.sfx("swoosh", t0, -2)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{hid}", t1, hard=hard_out))


def exclusive(c, layer, t0, t_lock, t1, cy=470, title="Contact propriétaire", sub="Demande de rappel", hard_out=True):
    """Contact EXCLUSIF : une fiche « propriétaire » ; à t_lock un cadenas vert s'y pose + « À VOUS SEUL » ; trois agences grisées, barrées."""
    eid = c.uid("ex")
    html = (f'<div class="wex" id="{eid}"><div class="wlc" id="{eid}c" style="left:{540 - 230}px;top:{cy - 150:.0f}px">'
            f'<span class="wlci">{_sv("key", 46, "#0b0b0b", 2.1)}</span><span class="wlct"><b>{title}</b><i>{sub}</i></span>'
            f'<span class="wexl" id="{eid}l">{_sv("lock", 30, "#fff", 2.4)}<em>À VOUS SEUL</em></span></div>')
    xs = [540 - 230, 540, 540 + 230]
    for k, x in enumerate(xs):
        html += (f'<div class="wexa" id="{eid}a{k}" style="left:{x - 80:.0f}px;top:{cy + 60:.0f}px">{_sv("building", 46, "#fff", 2)}<b>CONCURRENT</b>'
                 f'<span class="xx" id="{eid}x{k}">{_sv("x", 120, RED, 3)}</span></div>')
    html += "</div>"
    ops = f'tl.fromTo("#{eid}c",{{opacity:0,y:40,scale:0.86}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
    for k in range(3):
        ops += pop_in(f"#{eid}a{k}", t0 + 0.15 + 0.08 * k, d=0.22)
        ops += f'tl.fromTo("#{eid}x{k}",{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:0.14,ease:"power3.in"}},{t_lock + 0.1 + 0.08 * k:.3f});'
        c.sfx("slash", t_lock + 0.1 + 0.08 * k, -4 - k)
    ops += f'tl.fromTo("#{eid}l",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.18,ease:"power3.in"}},{t_lock:.3f});'
    c.sfx("swoosh", t0, -3); c.sfx("click", t_lock, -1); c.sfx("check", t_lock + 0.1, -2)
    _put(c, layer, html, ops + fade_out(f"#{eid}", t1, hard=hard_out))
