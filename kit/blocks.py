#!/usr/bin/env python3
"""Briques graphiques réutilisables (reprises des pubs de référence Signé) :
   logo client qui « pop », rangée d'icônes, liste à puces sur arc pointillé, bouton CTA + curseur + chevrons."""
import math, re, json
from compose import clean

ICONS = {
    "doc":   "M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z M14 3v5h5 M9 14.5l2 2 4-4",
    "house": "M3 11.5 12 4l9 7.5 M5.5 10v10h13V10 M10 20v-6h4v6",
    "lead":  "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2 M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M16 11l2 2 4-4",
    "wave":  "M2 7c2-2 4-2 6 0s4 2 6 0 4-2 6 0 M2 12.5c2-2 4-2 6 0s4 2 6 0 4-2 6 0 M2 18c2-2 4-2 6 0s4 2 6 0 4-2 6 0",
    "pin": "M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z M12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
    "calendar": "M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z M3 10h18 M8 3v4 M16 3v4 M9 15.5l2 2 4-4",
}

def svg(name, size, draw_id=None, color=None, sw=None):
    d = ICONS[name]
    extra = f' id="{draw_id}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"' if draw_id else ""
    st = (f"stroke:{color};" if color else "") + (f"stroke-width:{sw};" if sw else "")
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" style="{st}"><path d="{d}"{extra}/></svg>'

def pop_in(sel, t, d=0.28, s0=0.5):
    return (f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},filter:"blur(8px)"}},'
            f'{{opacity:1,scale:1,filter:"blur(0px)",duration:{d},ease:"back.out(2.2)"}},{t:.3f});')
def fade_out(sel, t, d=0.1, hard=False):
    return f'tl.set("{sel}",{{opacity:0}},{t:.3f});' if hard else f'tl.to("{sel}",{{opacity:0,filter:"blur(6px)",duration:{d}}},{t - d:.3f});'


def logo_pop(c, layer, src, t0, t1, y=1180, width=250, ratio=1.16, hard_out=False, sfx=("pop", 0), cx=540):
    """Logo client qui apparaît à la place du sous-titre (comme T&T dans la référence R1). ratio = hauteur/largeur."""
    lid = c.uid("lg")
    html = (f'<div class="logo" id="{lid}" style="left:{cx - width / 2:.0f}px;top:{y - width * ratio / 2:.0f}px;width:{width}px;'
            f'height:{width * ratio:.0f}px;background-image:url({src})"></div>')
    ops = (f'tl.fromTo("#{lid}",{{opacity:0,scale:0.55,rotation:-5,filter:"blur(10px)"}},'
           f'{{opacity:1,scale:1,rotation:0,filter:"blur(0px)",duration:0.3,ease:"back.out(2)"}},{t0:.3f});'
           + (f'tl.set("#{lid}",{{opacity:0}},{t1:.3f});' if hard_out else
              f'tl.to("#{lid}",{{opacity:0,scale:0.9,filter:"blur(6px)",duration:0.12}},{t1 - 0.12:.3f});'))
    layer.add(html, ops) if hasattr(layer, "extra_html") else c.add(html, ops)
    if sfx: c.sfx(sfx[0], t0, sfx[1]); c.sfx("sparkle", t0 + 0.08, 0)


def icon(c, layer, name, x, y, size, t0, t1, color=None, hard_out=False, draw=False, sfx=None, sw=None, chip=False):
    """Icône au trait centrée sur (x,y) : pop, ou tracé qui se dessine (draw=True).
       chip=True (Signé 19/11, bureau de jour aux murs blancs : l'icône blanche disparaissait sur le mur) : pastille ronde blanche
       ombrée (1,5 × la taille) qui « pop », l'icône foncée (ou `color`) se dessine dedans. Sans chip : inchangé."""
    iid = c.uid("ic")
    if chip:
        dd = size * 1.5; col = color or "#1C1C1E"
        html = (f'<div class="ico icochip" id="{iid}" style="left:{x - dd / 2:.0f}px;top:{y - dd / 2:.0f}px;width:{dd:.0f}px;height:{dd:.0f}px">'
                f'<div style="position:absolute;left:{(dd - size) / 2:.0f}px;top:{(dd - size) / 2:.0f}px">{svg(name, size, iid + "p" if draw else None, col, sw)}</div></div>')
        ops = pop_in(f"#{iid}", t0)
        if draw: ops += f'tl.to("#{iid}p",{{strokeDashoffset:0,duration:{min(0.7, t1 - t0 - 0.15):.2f},ease:"power2.inOut"}},{t0 + 0.08:.3f});'
        ops += fade_out(f"#{iid}", t1, hard=hard_out)
        layer.add(html, ops) if hasattr(layer, "extra_html") else c.add(html, ops)
        if sfx: c.sfx(sfx[0], t0, sfx[1])
        return
    html = f'<div class="ico" id="{iid}" style="left:{x - size / 2:.0f}px;top:{y - size / 2:.0f}px">{svg(name, size, iid + "p" if draw else None, color, sw)}</div>'
    if draw:
        ops = (f'tl.set("#{iid}",{{opacity:1}},{t0:.3f});'
               f'tl.to("#{iid}p",{{strokeDashoffset:0,duration:{min(0.8, t1 - t0 - 0.1):.2f},ease:"power2.inOut"}},{t0:.3f});')
    else: ops = pop_in(f"#{iid}", t0)
    ops += fade_out(f"#{iid}", t1, hard=hard_out)
    layer.add(html, ops) if hasattr(layer, "extra_html") else c.add(html, ops)
    if sfx: c.sfx(sfx[0], t0, sfx[1])


def icon_row(c, layer, name, n, y, size, t0, step, t1, gap=34, hard_out=False, sfx=("pop", -1)):
    """n icônes qui « pop » l'une après l'autre (comme les prospects de la référence R3)."""
    total = n * size + (n - 1) * gap; x0 = 540 - total / 2 + size / 2
    for k in range(n):
        icon(c, layer, name, x0 + k * (size + gap), y, size, t0 + k * step, t1, hard_out=hard_out,
             sfx=(sfx[0], sfx[1] - 0.5 * k) if sfx else None)


def bullet_list(c, card, items, header=None, cx=-430, cy=900, r=640, x_text=58):
    """Liste sur arc pointillé (référence R1). items = [(i0, i1, y, [coupure de ligne après le mot i]), ...]
       header = (i0, i1, y). Chaque mot apparaît à son timestamp ; la puce « pop » avec le 1er mot."""
    ws = c.words; lid = c.uid("ls"); t0 = card.t0
    ax = lambda y: cx + math.sqrt(max(r * r - (y - cy) ** 2, 0))
    y_a, y_b = 470, 1330
    html = (f'<div class="list" id="{lid}"><svg class="arc" id="{lid}arc" viewBox="0 0 1080 1920">'
            f'<path d="M {ax(y_a):.1f} {y_a} A {r} {r} 0 0 1 {ax(y_b):.1f} {y_b}"/></svg>')
    ops = (f'tl.fromTo("#{lid}arc",{{clipPath:"inset(0% 0% 100% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",'
           f'duration:{min(1.6, card.t1 - t0):.2f},ease:"power2.out",immediateRender:false}},{t0 + 0.05:.3f});')
    def words_html(i0, i1, brk, pid):
        out = ""
        for i in range(i0, i1 + 1):
            out += f'<span class="w" id="{pid}w{i}">{clean(ws[i]["w"])}</span>' + ("<br/>" if i in brk else "")
        return out
    def words_ops(i0, i1, pid):
        return "".join(f'tl.fromTo("#{pid}w{i}",{{opacity:0,x:-14,filter:"blur(8px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.2,'
                       f'ease:"power2.out"}},{max(ws[i]["s"], t0):.3f});' for i in range(i0, i1 + 1))
    if header:
        i0, i1, y = header; pid = c.uid("hd")
        html += f'<div class="hd" style="left:{ax(y) + x_text - 13:.0f}px;top:{y}px">{words_html(i0, i1, [], pid)}</div>'
        ops += words_ops(i0, i1, pid)
    for k, (i0, i1, y, brk) in enumerate(items):
        pid = c.uid("it"); x = ax(y); ta = max(ws[i0]["s"], t0)
        html += (f'<div class="dot" id="{pid}d" style="left:{x:.1f}px;top:{y}px"></div>'
                 f'<div class="it" style="left:{x + x_text:.0f}px;top:{y}px">{words_html(i0, i1, brk, pid)}</div>')
        ops += f'tl.fromTo("#{pid}d",{{scale:0}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{ta - 0.04:.3f});' + words_ops(i0, i1, pid)
        c.sfx("check", ta - 0.04, 0)
    card.add(html + "</div>", ops)


def cta_button(c, t0, t_click, t1, y=1180, label="EN SAVOIR PLUS", layer=None, out=True):
    """Bouton « En savoir plus » + curseur qui clique + chevrons qui rebondissent (fin des références).
       layer=<carte> : le bouton vit dans une carte plein écran (carton de fin en voix off) ; out=False : il reste jusqu'à la dernière image."""
    b = c.uid("cta"); cur = c.uid("cur")
    html = (f'<div class="cta" id="{b}" style="top:{y - 52}px"><span class="btn" id="{b}b">{label}</span></div>'
            f'<svg class="cursor" id="{cur}" viewBox="0 0 24 24" style="left:770px;top:{y + 40}px">'
            f'<path d="M5 2.5 19 12.2l-6.3 1.3 3.7 7.1-2.7 1.4-3.6-7.2L5 19.2z" fill="#fff" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/></svg>')
    ops = (f'tl.fromTo("#{b}",{{opacity:0,scale:0.8,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.fromTo("#{cur}",{{opacity:0,x:150,y:210}},{{opacity:1,x:0,y:0,duration:{t_click - t0 - 0.12:.3f},ease:"power2.out"}},{t0 + 0.1:.3f});'
           f'tl.to("#{cur}",{{scale:0.82,duration:0.07,yoyo:true,repeat:1}},{t_click:.3f});'
           f'tl.to("#{b}b",{{scale:0.93,backgroundColor:"rgba(255,255,255,0.42)",duration:0.08,yoyo:true,repeat:1}},{t_click:.3f});'
           + (f'tl.to(["#{b}","#{cur}"],{{opacity:0,filter:"blur(8px)",duration:0.12}},{t1 - 0.12:.3f});' if out else ""))
    for k in range(3):
        ch = c.uid("ch")
        html += f'<div class="chev" id="{ch}" style="top:{y + 215 + k * 44}px"><svg viewBox="0 0 150 52"><polyline points="8,8 75,44 142,8"/></svg></div>'
        ops += (f'tl.fromTo("#{ch}",{{opacity:0,y:-26}},{{opacity:{1 - 0.22 * (2 - k)},y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.12 + 0.07 * k:.3f});'
                f'tl.to("#{ch}",{{y:16,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.3))}}},{t0 + 0.36 + 0.07 * k:.3f});'
                + (f'tl.to("#{ch}",{{opacity:0,duration:0.12}},{t1 - 0.12:.3f});' if out else ""))
    _put(c, layer, html, ops)
    c.sfx("swoosh", t0 + 0.05, 0); c.sfx("pop", t0 + 0.02, 0); c.sfx("click", t_click, 0)


# ════════════════════════════ motion design v2 (plus d'illustration, plus de rythme) ════════════════════════════
ICONS.update({
    "bubble":    "M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H10l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z M7.5 10.5h.01 M12 10.5h.01 M16.5 10.5h.01",
    "person":    "M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8z M4.5 21v-1a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6v1",
    "clipboard": "M9 3.5h6v3H9z M7 5H5v16h14V5h-2 M8 11h8 M8 14.5h8 M8 18h5",
    "check":     "M5 12.5l4.5 4.5L19 7.5",
    "bell":      "M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z M10 20.5a2 2 0 0 0 4 0",
})
_rng_state = [12345]
def _rand():                                   # pseudo-aléatoire déterministe (rendu identique à chaque fois)
    _rng_state[0] = (_rng_state[0] * 1103515245 + 12345) % 2147483648; return _rng_state[0] / 2147483648


def _put(c, layer, html, ops):
    layer.add(html, ops) if hasattr(layer, "extra_html") else c.add(html, ops)


def photo_card(c, layer, src, t0, t1, cx, cy, w, h, rot=-3.0, sfx=True):
    """Photo réelle qui « pop » (bord blanc, ombre) + lent zoom dedans — comme les photos des pubs de référence."""
    pid = c.uid("ph")
    html = (f'<div class="photo" id="{pid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h}px">'
            f'<div class="ph" id="{pid}i" style="background-image:url({src})"></div></div>')
    ops = (f'tl.fromTo("#{pid}",{{opacity:0,scale:0.45,rotation:{rot - 9},filter:"blur(10px)"}},'
           f'{{opacity:1,scale:1,rotation:{rot},filter:"blur(0px)",duration:0.32,ease:"back.out(1.9)"}},{t0:.3f});'
           f'tl.fromTo("#{pid}i",{{scale:1.0}},{{scale:1.12,duration:{t1 - t0:.3f},ease:"none"}},{t0:.3f});'
           f'tl.to("#{pid}",{{opacity:0,scale:0.85,rotation:{rot + 4},filter:"blur(8px)",duration:0.14,ease:"power2.in"}},{t1 - 0.14:.3f});')
    _put(c, layer, html, ops)
    if sfx: c.sfx("swoosh", t0 + 0.06, 0); c.sfx("pop", t0 + 0.04, -2)


def word_of_mouth(c, layer, t0, t1, y=965):
    """Bouche à oreille : deux personnes, les bulles passent de l'une à l'autre."""
    gid = c.uid("wm"); s = 96
    html = (f'<div class="ico" id="{gid}a" style="left:{540 - 190 - s / 2:.0f}px;top:{y - s / 2:.0f}px">{svg("person", s)}</div>'
            f'<div class="ico" id="{gid}b" style="left:{540 + 190 - s / 2:.0f}px;top:{y - s / 2:.0f}px">{svg("person", s)}</div>'
            f'<div class="ico" id="{gid}c" style="left:{540 - 95 - 36:.0f}px;top:{y - 120:.0f}px">{svg("bubble", 72)}</div>'
            f'<div class="ico" id="{gid}d" style="left:{540 + 95 - 36:.0f}px;top:{y - 120:.0f}px">{svg("bubble", 72)}</div>')
    ops = pop_in(f"#{gid}a", t0) + pop_in(f"#{gid}b", t0 + 0.08)
    ops += pop_in(f"#{gid}c", t0 + 0.22) + pop_in(f"#{gid}d", t0 + 0.42)
    for k in "abcd": ops += fade_out(f"#{gid}{k}", t1, hard=True)
    _put(c, layer, html, ops)
    c.sfx("pop", t0, -1); c.sfx("pop", t0 + 0.08, -3); c.sfx("notif", t0 + 0.22, -3); c.sfx("notif", t0 + 0.42, -4)


def phone_notifs(c, card, t_phone, notifs, cx=540, top=560, w=640, h=960):
    """Téléphone qui se dessine, puis des notifications « Nouvelle demande de devis » qui tombent une à une."""
    pid = c.uid("pn"); t1 = card.t1
    html = (f'<div class="phone" id="{pid}" style="left:{cx - w / 2}px;top:{top}px;width:{w}px;height:{h}px">'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect id="{pid}r" x="4" y="4" width="{w - 8}" height="{h - 8}" rx="62" '
            f'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/><rect x="{w / 2 - 60}" y="26" width="120" height="30" rx="15" class="isl"/></svg>'
            f'<div class="clock" id="{pid}k"><div class="ck1">9:41</div><div class="ck2">Lundi</div></div>')
    ops = (f'tl.set("#{pid}",{{opacity:1}},{t_phone:.3f});'
           f'tl.to("#{pid}r",{{strokeDashoffset:0,duration:0.55,ease:"power2.inOut"}},{t_phone:.3f});'
           f'tl.fromTo("#{pid}",{{y:60}},{{y:0,duration:0.5,ease:"power3.out"}},{t_phone:.3f});'
           f'tl.fromTo("#{pid}k",{{opacity:0}},{{opacity:1,duration:0.3}},{t_phone + 0.35:.3f});')
    slot0, step = 300, 150
    for k, (t, title, sub) in enumerate(notifs):
        nid = f"{pid}n{k}"
        html += (f'<div class="notif" id="{nid}" style="left:24px;top:{slot0}px;width:{w - 48}px">'
                 f'<div class="nic">{svg("bell", 44, color="#0b0b0b", sw=2.4)}</div>'
                 f'<div class="ntx"><div class="nt1">{title}</div><div class="nt2">{sub}</div></div><div class="ntm">à l\'instant</div></div>')
        ops += (f'tl.fromTo("#{nid}",{{opacity:0,y:-90,scale:0.92}},{{opacity:1,y:0,scale:1,duration:0.34,ease:"back.out(1.6)"}},{t:.3f});')
        for j in range(k):                                     # les notifications précédentes descendent
            ops += f'tl.to("#{pid}n{j}",{{y:{(k - j) * step},duration:0.3,ease:"power3.out"}},{t:.3f});'
        c.sfx("notif", t, 0)
    html += "</div>"
    card.add(html, ops + fade_out(f"#{pid}", t1, hard=True))
    c.sfx("swoosh", t_phone + 0.1, -2)


def money_rain(c, layer, t0, t1, n=12, seed=7):
    """Billets qui tombent en tournant (comme la pluie de billets de la référence R3)."""
    _rng_state[0] = seed * 7919; html = ""; ops = ""
    for k in range(n):
        bid = c.uid("bl"); x = (-30 + _rand() * 250) if k % 2 == 0 else (760 + _rand() * 250); d = 1.1 + _rand() * 0.6; st = t0 + _rand() * 0.55
        r0 = -40 + _rand() * 80; r1 = r0 + (-160 + _rand() * 320); sc = 0.7 + _rand() * 0.6
        html += f'<div class="bill" id="{bid}" style="left:{x:.0f}px;top:-160px;transform:scale({sc:.2f})"><span>€</span></div>'
        # le billet n'est rendu visible (tl.set) qu'au moment où il part : jamais d'opacité dans l'état de départ d'un fromTo
        ops += (f'tl.set("#{bid}",{{opacity:1}},{st:.3f});'
                f'tl.fromTo("#{bid}",{{y:0,rotation:{r0:.0f},x:0}},{{y:{2150 + _rand() * 200:.0f},rotation:{r1:.0f},x:{(-1 if k % 2 == 0 else 1) * (20 + _rand() * 90):.0f},'
                f'duration:{d:.2f},ease:"power1.in"}},{st:.3f});tl.set("#{bid}",{{opacity:0}},{min(st + d, t1):.3f});')
    _put(c, layer, html, ops)


def location_pin(c, layer, t0, t1, x, y, label, sub=""):
    """Épingle de carte qui tombe + ondes + étiquette du lieu."""
    pid = c.uid("pin")
    html = (f'<div class="ring" id="{pid}r1" style="left:{x - 70}px;top:{y + 36}px"></div><div class="ring" id="{pid}r2" style="left:{x - 70}px;top:{y + 36}px"></div>'
            f'<div class="pin" id="{pid}" style="left:{x - 50}px;top:{y - 100}px"><svg viewBox="0 0 24 24" width="100" height="100">'
            f'<path d="{ICONS["pin"]}" /></svg></div>'
            f'<div class="lbl" id="{pid}l" style="top:{y + 70}px"><div class="l1">{label}</div>' + (f'<div class="l2">{sub}</div>' if sub else "") + '</div>')
    ops = (f'tl.fromTo("#{pid}",{{opacity:0,y:-260}},{{opacity:1,y:0,duration:0.42,ease:"bounce.out"}},{t0:.3f});'
           # immediateRender:false : sans lui GSAP affiche l'état de départ (petit rond visible) dès le début de la vidéo
           f'tl.fromTo("#{pid}r1",{{opacity:0.9,scale:0.2}},{{opacity:0,scale:2.2,duration:0.9,ease:"power2.out",immediateRender:false}},{t0 + 0.32:.3f});'
           f'tl.fromTo("#{pid}r2",{{opacity:0.9,scale:0.2}},{{opacity:0,scale:2.2,duration:0.9,ease:"power2.out",immediateRender:false}},{t0 + 0.62:.3f});'
           f'tl.fromTo("#{pid}l",{{opacity:0,y:20,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.26,ease:"power2.out"}},{t0 + 0.3:.3f});')
    for s in (f"#{pid}", f"#{pid}l"): ops += fade_out(s, t1, hard=True)
    _put(c, layer, html, ops)
    c.sfx("swoosh", t0 + 0.2, -3); c.sfx("ping", t0 + 0.34, 0)


def stamp(c, layer, t0, t1, text, cx=540, cy=760, rot=-8):
    """Tampon qui s'écrase (« CHANTIER SIGNÉ ✓ ») + tremblement."""
    sid = c.uid("st")
    html = (f'<div class="stamp" id="{sid}" style="left:0;width:1080px;top:{cy - 70}px"><span class="sb" style="transform:rotate({rot}deg)">'
            f'{svg("check", 70, sw=3.2)}<span>{text}</span></span></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,scale:2.3}},{{opacity:1,scale:1,duration:0.15,ease:"power4.in"}},{t0 - 0.15:.3f});'
           + fade_out(f"#{sid}", t1, hard=True))
    _put(c, layer, html, ops)
    shake(c, t0, 16); c.sfx("stamp", t0, 0); c.sfx("impact", t0, -5); c.sfx("check", t0 + 0.12, -3)


def house_row(c, card, n, y, t_pop, step, t_check, size=120, gap=38, name="house"):
    """Une rangée de maisons (ou d'une autre icône : name="building") qui apparaissent, puis chacune reçoit sa coche."""
    total = n * size + (n - 1) * gap; x0 = 540 - total / 2; html = ""; ops = ""
    for k in range(n):
        hid = c.uid("hs"); x = x0 + k * (size + gap); tp = t_pop + k * step; tc = t_check + k * 0.07
        html += (f'<div class="ico" id="{hid}" style="left:{x:.0f}px;top:{y - size / 2:.0f}px">{svg(name, size, sw=1.7)}</div>'
                 f'<div class="chk" id="{hid}c" style="left:{x + size - 30:.0f}px;top:{y - size / 2 - 14:.0f}px">{svg("check", 34, color="#0b0b0b", sw=3.6)}</div>')
        ops += pop_in(f"#{hid}", tp) + f'tl.fromTo("#{hid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(3)"}},{tc:.3f});'
        ops += fade_out(f"#{hid}", card.t1, hard=True) + fade_out(f"#{hid}c", card.t1, hard=True)
        c.sfx("pop", tp, -2 - k * 0.6)
    c.sfx("check", t_check, 0)
    card.add(html, ops)


def shake(c, t, amp=14, dur=0.3):
    """Tremblement de caméra sous un impact."""
    steps = max(4, int(dur / 0.033)); kf = []
    for k in range(steps):
        a = amp * (1 - k / steps); kf.append(f'{{x:{(-1) ** k * a:.1f},y:{(-1) ** (k // 2) * a * 0.6:.1f},duration:0.033}}')
    kf.append('{x:0,y:0,duration:0.033}')
    c.ops.append(f'tl.to("#shake",{{keyframes:[{",".join(kf)}],ease:"none"}},{t:.3f});')


# ════════════════════════════ motion design v3 (pub 02 et suivantes) ════════════════════════════
ICONS.update({
    "warning": "M12 3.5 22 20.5H2z M12 10v4.5 M12 17.6h.01",
    "pen":     "M15.5 4.5l4 4L8 20H4v-4z M13.5 6.5l4 4",
})


def blueprint_house(c, layer, t0, t1, cx=540, cy=930, w=440, dur=1.1, sfx=True):
    """Maison qui se dessine trait par trait, façon plan d'architecte (cotes en pointillés)."""
    hid = c.uid("bp"); h = w * 0.72
    paths = ["M20 250 H380", "M70 250 V140 H330 V250", "M50 150 L200 50 L350 150", "M280 95 V60 H310 V115",
             "M170 250 V190 H230 V250", "M95 165 H145 V205 H95 Z", "M255 165 H305 V205 H255 Z",
             "M70 275 H330", "M70 268 V282", "M330 268 V282", "M395 140 V250", "M388 140 H402", "M388 250 H402"]
    html = (f'<div class="bp" id="{hid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px">'
            f'<svg viewBox="0 0 400 290" width="{w}" height="{h:.0f}">' +
            "".join(f'<path id="{hid}p{k}" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"'
                    f'{" class=dim" if k >= 7 else ""}/>' for k, d in enumerate(paths)) + '</svg></div>')
    ops = f'tl.set("#{hid}",{{opacity:1}},{t0:.3f});tl.fromTo("#{hid}",{{scale:0.9}},{{scale:1,duration:{dur + 0.3:.2f},ease:"power2.out"}},{t0:.3f});'
    step = dur / len(paths)
    for k in range(len(paths)):
        ops += f'tl.to("#{hid}p{k}",{{strokeDashoffset:0,duration:{step * 2.2:.3f},ease:"power1.inOut"}},{t0 + k * step:.3f});'
    ops += fade_out(f"#{hid}", t1)
    _put(c, layer, html, ops)
    if sfx: c.sfx("write", t0 + 0.05, 0); c.sfx("pop", t0, -3)


def signature(c, layer, t0, t1, cx=540, cy=980, w=360):
    """Une signature manuscrite s'écrit sur une ligne (« signez-vous »)."""
    sid = c.uid("sg2"); h = w * 0.42
    d = ("M10 70 C 30 20, 55 18, 52 52 C 50 78, 30 82, 40 58 C 52 30, 80 30, 82 58 C 84 76, 98 72, 104 54 "
         "C 110 38, 118 42, 116 60 C 114 76, 130 74, 138 52 C 146 30, 160 36, 156 58 C 152 78, 172 76, 182 50 "
         "C 190 30, 204 40, 200 60 C 196 78, 220 74, 232 48 C 240 32, 252 40, 250 58 C 248 74, 268 70, 290 44")
    html = (f'<div class="sigw" id="{sid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px">'
            f'<svg viewBox="0 0 300 126" width="{w}" height="{h:.0f}"><path id="{sid}l" class="ln" d="M6 104 H294" pathLength="1" '
            f'stroke-dasharray="1" stroke-dashoffset="1"/><path id="{sid}s" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
            f'<div class="pn" id="{sid}p">{svg("pen", 64)}</div></div>')
    ops = (f'tl.set("#{sid}",{{opacity:1}},{t0:.3f});tl.to("#{sid}l",{{strokeDashoffset:0,duration:0.25}},{t0:.3f});'
           f'tl.to("#{sid}s",{{strokeDashoffset:0,duration:0.75,ease:"power1.inOut"}},{t0 + 0.12:.3f});'
           f'tl.fromTo("#{sid}p",{{x:0,y:0}},{{x:{w * 0.92:.0f},y:-20,duration:0.75,ease:"power1.inOut"}},{t0 + 0.12:.3f});'
           f'tl.to("#{sid}p",{{opacity:0,duration:0.15}},{t0 + 0.9:.3f});' + fade_out(f"#{sid}", t1, hard=True))
    _put(c, layer, html, ops)
    c.sfx("write", t0 + 0.1, 0)


def bar_chart(c, card, t0, t_line, labels, values, low=(), y_base=1420, h_max=520, bar_w=96, gap=46):
    """Barres mensuelles qui montent une à une (les creux en rouge), puis une courbe en zigzag qui les relie."""
    cid = c.uid("bc"); n = len(values); total = n * bar_w + (n - 1) * gap; x0 = 540 - total / 2
    html = f'<div class="chart" id="{cid}"><div class="axis" style="left:{x0 - 20:.0f}px;top:{y_base}px;width:{total + 40:.0f}px"></div>'
    ops = f'tl.set("#{cid}",{{opacity:1}},{t0:.3f});'
    pts = []
    for k, (lab, v) in enumerate(zip(labels, values)):
        bid = f"{cid}b{k}"; x = x0 + k * (bar_w + gap); hh = v * h_max; red = k in low
        html += (f'<div class="bar{" red" if red else ""}" id="{bid}" style="left:{x:.0f}px;top:{y_base - hh:.0f}px;width:{bar_w}px;height:{hh:.0f}px"></div>'
                 f'<div class="blab" style="left:{x - 20:.0f}px;top:{y_base + 18}px;width:{bar_w + 40}px">{lab}</div>')
        ops += f'tl.fromTo("#{bid}",{{scaleY:0}},{{scaleY:1,duration:0.35,ease:"back.out(1.6)"}},{t0 + 0.1 + k * 0.12:.3f});'
        pts.append((x + bar_w / 2, y_base - hh - 26))
        c.sfx("pop", t0 + 0.1 + k * 0.12, -4 - k * 0.4)
    poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    html += (f'<svg class="zig" viewBox="0 0 1080 1920"><polyline id="{cid}z" points="{poly}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
             + "".join(f'<div class="zdot" id="{cid}d{k}" style="left:{x - 11:.0f}px;top:{y - 11:.0f}px"></div>' for k, (x, y) in enumerate(pts)) + "</div>")
    ops += f'tl.to("#{cid}z",{{strokeDashoffset:0,duration:0.8,ease:"power1.inOut"}},{t_line:.3f});'
    for k in range(n): ops += f'tl.fromTo("#{cid}d{k}",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(3)"}},{t_line + k * 0.13:.3f});'
    card.add(html, ops + fade_out(f"#{cid}", card.t1, hard=True))
    c.sfx("swoosh", t_line + 0.1, -2)


def agenda(c, card, t0, chips, top=820, days=("LUN", "MAR", "MER", "JEU", "VEN"), rows=3, cell_w=176, cell_h=150, gap=12):
    """Agenda de la semaine qui se remplit de rendez-vous. chips = [(t, colonne, ligne, texte), ...]"""
    aid = c.uid("ag"); nc = len(days); total = nc * cell_w + (nc - 1) * gap; x0 = 540 - total / 2
    html = f'<div class="agenda" id="{aid}">'
    for k, d in enumerate(days):
        html += f'<div class="aday" style="left:{x0 + k * (cell_w + gap):.0f}px;top:{top - 56}px;width:{cell_w}px">{d}</div>'
        for r in range(rows):
            html += f'<div class="acell" style="left:{x0 + k * (cell_w + gap):.0f}px;top:{top + r * (cell_h + gap)}px;width:{cell_w}px;height:{cell_h}px"></div>'
    ops = f'tl.fromTo("#{aid}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{t0:.3f});'
    for j, (t, col, row, txt) in enumerate(chips):
        chid = f"{aid}c{j}"
        html += (f'<div class="achip" id="{chid}" style="left:{x0 + col * (cell_w + gap) + 8:.0f}px;top:{top + row * (cell_h + gap) + 10}px;'
                 f'width:{cell_w - 16}px;height:{cell_h - 20}px">{svg("house", 46, color="#0b0b0b", sw=2.2)}<span>{txt}</span></div>')
        ops += f'tl.fromTo("#{chid}",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.4)"}},{t:.3f});'
        c.sfx("notif" if j % 2 == 0 else "pop", t, -2)
    card.add(html + "</div>", ops + fade_out(f"#{aid}", card.t1, hard=True))


def big_counter(c, layer, t0, dur, value, y=900, size=170, prefix="+", suffix=" €", sub=None, sub_t=None, t1=None):
    """Grand chiffre qui défile jusqu'à la valeur (séparateur de milliers français), sous-titre optionnel."""
    bid = c.uid("bn"); t1 = t1 or layer.t1
    html = (f'<div class="bignum" id="{bid}" style="top:{y}px;font-size:{size}px"><span id="{bid}v">{prefix}0{suffix}</span>'
            + (f'<div class="bsub" id="{bid}s">{sub}</div>' if sub else "") + '</div>')
    ops = (f'tl.fromTo("#{bid}",{{opacity:0,scale:0.6,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'var _b{bid}={{v:0}};tl.fromTo(_b{bid},{{v:0}},{{v:{value},duration:{dur},ease:"power3.out",onUpdate:function(){{'
           f'var s=Math.round(this.targets()[0].v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"\\u202f");'
           f'document.getElementById("{bid}v").textContent="{prefix}"+s+"{suffix}"}}}},{t0:.3f});')
    if sub: ops += f'tl.fromTo("#{bid}s",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{(sub_t or t0 + 0.4):.3f});'
    ops += fade_out(f"#{bid}", t1, hard=True)
    _put(c, layer, html, ops)
    n = 10
    for k in range(n): c.sfx("tick", t0 + dur * 0.8 * (k / n) ** 1.7, -k * 0.5)


# ════════════════════════════ motion design v4 (pub 03 et suivantes) ════════════════════════════
ICONS.update({
    "helmet":    "M2 18h20 M4 18v-3a8 8 0 0 1 16 0v3 M9.5 7.4V4.5h5v2.9 M9.5 7.4v5.1 M14.5 7.4v5.1",
    "building":  "M4 21V5a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v16 M15 10h4a1 1 0 0 1 1 1v10 M2.5 21h19 M8 8h3 M8 12h3 M8 16h3",
    "megaphone": "M3 10v4a1 1 0 0 0 1 1h2l5 4V5L6 9H4a1 1 0 0 0-1 1z M15 9a4 4 0 0 1 0 6 M18 6a8 8 0 0 1 0 12",
    "arrow":     "M4 12h15 M13 6l6 6-6 6",
    "wrench":    "M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z",
})


def tag_pill(c, layer, t0, t1, text, sub=None, y=300, icon_name=None):
    """Étiquette en haut de l'écran (à qui s'adresse la pub) : glisse du haut, reste pendant l'accroche, repart."""
    pid = c.uid("tg")
    html = (f'<div class="tagp" id="{pid}" style="top:{y}px"><span class="tp1">' + (svg(icon_name, 46, sw=2.4) if icon_name else "")
            + f'<span>{text}</span></span>' + (f'<div class="tp2" id="{pid}s">{sub}</div>' if sub else "") + '</div>')
    ops = (f'tl.fromTo("#{pid}",{{opacity:0,y:-70,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.34,ease:"back.out(1.7)"}},{t0:.3f});'
           + (f'tl.fromTo("#{pid}s",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.24,ease:"power2.out"}},{t0 + 0.3:.3f});' if sub else "")
           + f'tl.to("#{pid}",{{opacity:0,y:-40,filter:"blur(8px)",duration:0.16,ease:"power2.in"}},{t1 - 0.16:.3f});')
    _put(c, layer, html, ops)
    c.sfx("swoosh", t0 + 0.05, -2); c.sfx("pop", t0 + 0.12, -3)


def cross_badge(c, layer, t0, t_cross, t1, label, cy=950, icon_name="megaphone"):
    """Pastille (icône + libellé) qui « pop », puis une croix rouge s'écrase dessus (« ça ne fonctionne pas »)."""
    bid = c.uid("xb")
    html = (f'<div class="xbadge" id="{bid}" style="top:{cy - 62}px"><span class="xb1" id="{bid}k">{svg(icon_name, 58, sw=2.2)}<span>{label}</span>'
            f'<i class="xl" id="{bid}a"></i><i class="xl" id="{bid}b"></i></span></div>')
    ops = (pop_in(f"#{bid}", t0)
           + f'tl.fromTo("#{bid}a",{{scaleX:0,rotation:17}},{{scaleX:1,rotation:17,duration:0.12,ease:"power3.out"}},{t_cross:.3f});'
             f'tl.fromTo("#{bid}b",{{scaleX:0,rotation:-17}},{{scaleX:1,rotation:-17,duration:0.12,ease:"power3.out"}},{t_cross + 0.09:.3f});'
             f'tl.to("#{bid}k",{{borderColor:"#FF3B3B",color:"rgba(255,255,255,0.6)",duration:0.15}},{t_cross + 0.1:.3f});'
           + fade_out(f"#{bid}", t1))
    _put(c, layer, html, ops)
    c.sfx("pop", t0, 0); c.sfx("slash", t_cross + 0.04, 0); c.sfx("hit", t_cross + 0.09, -2); shake(c, t_cross + 0.09, 10)


def dip_curve(c, layer, t0, t_dip, t1, cx=540, y=1080, w=820, h=360, label="CREUX", step=0.18):
    """Courbe d'activité qui se trace puis plonge : les creux passent en rouge avec leur étiquette."""
    cid = c.uid("dc"); x0 = cx - w / 2
    pts = [(0, .55), (.12, .28), (.24, .42), (.37, .94), (.50, .46), (.62, .20), (.74, .38), (.87, .97), (1, .58)]   # 0 = haut, 1 = bas
    P = [(x0 + a * w, y - h / 2 + b * h) for a, b in pts]; dips = [3, 7]
    html = (f'<div class="dipc" id="{cid}"><svg viewBox="0 0 1080 1920"><path class="ax" d="M{x0 - 24:.0f} {y - h / 2 - 34:.0f} V{y + h / 2 + 34:.0f} H{x0 + w + 24:.0f}"/>'
            f'<polyline id="{cid}l" points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in P)}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
    for k in dips:
        html += (f'<div class="dd" id="{cid}d{k}" style="left:{P[k][0] - 17:.0f}px;top:{P[k][1] - 17:.0f}px"></div>'
                 f'<div class="dl" id="{cid}t{k}" style="left:{P[k][0] - 110:.0f}px;top:{y + h / 2 + 52:.0f}px">{label}</div>')
    ops = (f'tl.set("#{cid}",{{opacity:1}},{t0:.3f});'
           f'tl.to("#{cid}l",{{strokeDashoffset:0,duration:{max(0.5, min(t1 - t0 - 0.2, 1.0)):.2f},ease:"power1.inOut"}},{t0 + 0.05:.3f});')
    for j, k in enumerate(dips):
        td = t_dip + j * step
        ops += (f'tl.fromTo("#{cid}d{k}",{{scale:0}},{{scale:1,duration:0.22,ease:"back.out(3)"}},{td:.3f});'
                f'tl.fromTo("#{cid}t{k}",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.2,ease:"power2.out"}},{td + 0.05:.3f});')
        c.sfx("hit" if j == 0 else "pop", td, -3 - j)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{cid}", t1, hard=True))
    c.sfx("write", t0 + 0.05, -2)


def flow(c, layer, t0, step, t1, labels, y=985, hard_out=True):
    """Le « système » en schéma : des pastilles reliées par des flèches, qui s'allument l'une après l'autre."""
    fid = c.uid("fw"); html = f'<div class="flow" id="{fid}" style="top:{y - 40}px">'; ops = ""
    for k, lab in enumerate(labels):
        if k:
            html += f'<span class="fa" id="{fid}a{k}">{svg("arrow", 44, sw=2.8)}</span>'
            ops += f'tl.fromTo("#{fid}a{k}",{{opacity:0,x:-16}},{{opacity:1,x:0,duration:0.14,ease:"power2.out"}},{t0 + (k - 0.45) * step:.3f});'
        html += f'<span class="fp" id="{fid}p{k}">{lab}</span>'
        ops += f'tl.fromTo("#{fid}p{k}",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(2.4)"}},{t0 + k * step:.3f});'
        c.sfx("pop", t0 + k * step, -1 - k * 0.5)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{fid}", t1, hard=hard_out))


def stat_rows(c, card, rows, header=None, footer=None, plus=None, x=90, w=900, row_h=200, tally=False):
    """Résultats chiffrés en grandes lignes vitrées : le chiffre défile, les mots dits apparaissent à leur timestamp.
       rows = [(i_chiffre, i0, i1, y, [retour à la ligne après le mot i], icône), ...]  header = (i0, i1, y)  footer = (i0, i1, y, icône)
       plus = (i, y) : un « + » rond entre deux lignes, qui apparaît sur le mot i (le « et » ou « en plus de » qui les relie)
       tally=True : à droite, au lieu d'une seule icône, autant de petites icônes que le chiffre, qui s'allument une à une"""
    ws = c.words; t0 = card.t0; html = '<div class="srows">'; ops = ""
    def wspan(i, pid): return f'<span class="w" id="{pid}w{i}">{clean(ws[i]["w"])}</span>'
    def wops(i0, i1, pid):
        return "".join(f'tl.fromTo("#{pid}w{i}",{{opacity:0,y:14,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.2,ease:"power2.out"}},'
                       f'{max(ws[i]["s"], t0):.3f});' for i in range(i0, i1 + 1))
    if header:
        i0, i1, y = header; pid = c.uid("sh")
        html += f'<div class="sh" style="top:{y - 28}px">' + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</div>'; ops += wops(i0, i1, pid)
    for k, (inum, i0, i1, y, brk, ic) in enumerate(rows):
        pid = c.uid("sw"); ta = max(ws[inum]["s"], t0) - 0.04; val = int(re.sub(r"\D", "", ws[inum]["w"]))
        if tally:
            right = '<div class="stal">' + "".join(f'<span id="{pid}t{j}">{svg(ic, 34, sw=2.4)}</span>' for j in range(val)) + '</div>'
            for j in range(val):
                tj = ta + 0.12 + j * min(0.11, 0.9 / val)
                ops += f'tl.fromTo("#{pid}t{j}",{{opacity:0.22,scale:0.6}},{{opacity:1,scale:1,duration:0.16,ease:"back.out(3)",immediateRender:false}},{tj:.3f});'
                if j % 2 == 0: c.sfx("tick", tj, -1)
        else: right = f'<div class="sic">{svg(ic, 64, color="#0b0b0b", sw=2.2)}</div>'
        html += (f'<div class="srow" id="{pid}" style="left:{x}px;top:{y - row_h / 2:.0f}px;width:{w}px;height:{row_h}px"><div class="sn" id="{pid}n">0</div>'
                 f'<div class="stx">' + "".join(wspan(i, pid) + ("<br/>" if i in brk else " ") for i in range(i0, i1 + 1)) + f'</div>{right}</div>')
        ops += (f'tl.fromTo("#{pid}",{{opacity:0,x:{-120 if k % 2 == 0 else 120},filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.5)"}},{ta:.3f});'
                f'var _s{pid}={{v:0}};tl.fromTo(_s{pid},{{v:0}},{{v:{val},duration:0.4,ease:"power2.out",onUpdate:function(){{'
                f'document.getElementById("{pid}n").textContent=Math.round(this.targets()[0].v)}}}},{ta:.3f});' + wops(i0, i1, pid))
        c.sfx("notif", ta, -2); c.sfx("swoosh", ta, -4)
        for j in range(4): c.sfx("tick", ta + 0.4 * (j / 4) ** 1.5, -j)
    if plus:
        pid = c.uid("sp")
        html += f'<div class="splus" id="{pid}" style="top:{plus[1] - 29}px">+</div>'
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{max(ws[plus[0]]["s"], t0):.3f});'
        c.sfx("pop", max(ws[plus[0]]["s"], t0), -2)
    if footer:
        i0, i1, y, ic = footer; pid = c.uid("sf"); ta = max(ws[i0]["s"], t0) - 0.04
        html += (f'<div class="sfoot" style="top:{y - 42}px"><span class="sfp" id="{pid}">{svg(ic, 46, sw=2.4)}<span>'
                 + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</span></span></div>')
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{ta:.3f});' + wops(i0, i1, pid)
        c.sfx("check", ta, 0)
    card.add(html + "</div>", ops)


def day_strip(c, layer, t0, t_end, t1, n=14, y=1010, size=54, gap=10, per_row=7):
    """Petit calendrier : n jours qui se remplissent l'un après l'autre (« en moins de deux semaines »)."""
    did = c.uid("ds"); rows = math.ceil(n / per_row); tw = per_row * size + (per_row - 1) * gap; x0 = 540 - tw / 2
    y0 = y - (rows * (size + gap) - gap) / 2; step = (t_end - t0 - 0.15) / n
    html = f'<div class="days" id="{did}">'; ops = f'tl.fromTo("#{did}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.2,ease:"power2.out"}},{t0:.3f});'
    for k in range(n):
        r, col = divmod(k, per_row); tk = t0 + 0.15 + k * step
        html += f'<div class="dy" id="{did}c{k}" style="left:{x0 + col * (size + gap):.0f}px;top:{y0 + r * (size + gap):.0f}px;width:{size}px;height:{size}px"></div>'
        ops += (f'tl.to("#{did}c{k}",{{backgroundColor:"#ffffff",scale:1.14,duration:0.08}},{tk:.3f});'
                f'tl.to("#{did}c{k}",{{scale:1,duration:0.1}},{tk + 0.08:.3f});')
        if k % 2 == 0: c.sfx("tick", tk, -2)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{did}", t1, hard=True))


# ════════════════════════════ motion design v5 (pubs 04 à 10) ════════════════════════════
ICONS.update({
    "clock":  "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 7v5l3.4 2",
    "lock":   "M6 11h12a1 1 0 0 1 1 1v8a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-8a1 1 0 0 1 1-1z M8 11V7.5a4 4 0 0 1 8 0V11",
    "phone":  "M8 3h8a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z M11 18h2",
    "chart":  "M4 20V10 M10 20V4 M16 20v-7 M22 20H2",
    "trend":  "M3 17l6-6 4 4 8-8 M15 7h6v6",
    "euro":   "M17.5 6.5A7 7 0 1 0 17.5 17.5 M4 10.2h9 M4 13.8h9",
    "thumb":  "M7 10v10H4a1 1 0 0 1-1-1v-8a1 1 0 0 1 1-1z M7 10l4-7a2.2 2.2 0 0 1 2.2 2.6L12.6 9H19a2 2 0 0 1 2 2.4l-1.3 6.8A2.2 2.2 0 0 1 17.5 20H7",
    "search": "M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14z M20.5 20.5l-4.4-4.4",
    "question": "M8.6 8.6a3.5 3.5 0 1 1 5.2 3.05c-1.2.7-1.8 1.4-1.8 2.85 M12 18.4h.01",
})


def seats(c, layer, t0, t1, n=3, y=985, size=150, gap=44, taken=(), last=None, icon_name="building", label="PLACE"):
    """Places limitées : n cases (une par entreprise accompagnée ce mois-ci) qui « pop » l'une après l'autre.
       taken = [(k, t)] : la case k devient blanche et affiche « PRISE » à t. last = (t, "LA VÔTRE ?") : la dernière case libre clignote."""
    # le libellé qui change (« PRISE », « LA VÔTRE ? ») est un 2e texte superposé qu'on fait apparaître : tl.call() casse le rendu final
    # (« tl.call is not a function » dans le moteur de rendu -> pub 09 v1 sortie sans aucune animation)
    sid = c.uid("se"); total = n * size + (n - 1) * gap; x0 = 540 - total / 2; html = f'<div class="seats" id="{sid}">'; ops = ""
    alt = {k: "PRISE" for k, _ in taken}
    if last: alt[[k for k in range(n) if k not in alt][-1]] = last[1]
    for k in range(n):
        kid = f"{sid}k{k}"; x = x0 + k * (size + gap)
        html += (f'<div class="seat" id="{kid}" style="left:{x:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px">{svg(icon_name, int(size * 0.5), sw=1.9)}</div>'
                 f'<div class="slab" id="{kid}l" style="left:{x - 30:.0f}px;top:{y + size / 2 + 12:.0f}px;width:{size + 60}px">'
                 f'<span id="{kid}l0">{label} {k + 1}</span>' + (f'<span class="sl1" id="{kid}l1">{alt[k]}</span>' if k in alt else "") + '</div>')
        ops += pop_in(f"#{kid}", t0 + k * 0.1) + f'tl.fromTo("#{kid}l",{{opacity:0,y:-10}},{{opacity:.85,y:0,duration:0.2,ease:"power2.out"}},{t0 + k * 0.1 + 0.12:.3f});'
        c.sfx("pop", t0 + k * 0.1, -1 - k * 0.5)
    for k, t in taken:
        kid = f"{sid}k{k}"
        ops += (f'tl.to("#{kid}",{{backgroundColor:"#ffffff",duration:0.1}},{t:.3f});'
                f'tl.to("#{kid}",{{keyframes:[{{scale:1.1,duration:0.1}},{{scale:1,duration:0.14}}],ease:"power2.out"}},{t:.3f});'
                f'tl.to("#{kid} svg",{{stroke:"#0b0b0b",duration:0.1}},{t:.3f});'
                f'tl.to("#{kid}l0",{{opacity:0,duration:0.05}},{t:.3f});tl.to("#{kid}l1",{{opacity:1,duration:0.1}},{t + 0.05:.3f});tl.to("#{kid}l",{{opacity:1,duration:0.1}},{t:.3f});')
        c.sfx("stamp", t, -6); c.sfx("check", t + 0.06, -3)
    if last:
        tl_, txt = last; free = [k for k in range(n) if k not in [q for q, _ in taken]]; kid = f"{sid}k{free[-1]}"
        ops += (f'tl.to("#{kid}l0",{{opacity:0,duration:0.05}},{tl_:.3f});tl.to("#{kid}l1",{{opacity:1,duration:0.1}},{tl_ + 0.05:.3f});'
                f'tl.to("#{kid}l",{{opacity:1,scale:1.12,duration:0.16,ease:"back.out(3)"}},{tl_:.3f});'
                f'tl.to("#{kid}",{{boxShadow:"0 0 46px rgba(255,255,255,.95)",scale:1.08,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((t1 - tl_) / 0.3) - 1)}}},{tl_:.3f});')
        c.sfx("ping", tl_, -2)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{sid}", t1, hard=True))


def pipeline(c, layer, t0, step, t1, n=5, y=985, size=92, gap=58, icon_name="house", hard_out=True):
    """Flux régulier : une ligne se trace de gauche à droite et n icônes arrivent dessus à intervalles égaux, chacune cochée."""
    pid = c.uid("pp"); total = n * size + (n - 1) * gap; x0 = 540 - total / 2
    html = (f'<div class="pipe" id="{pid}"><div class="pl" id="{pid}l" style="left:{x0 - 20:.0f}px;top:{y + size / 2 + 14:.0f}px;width:{total + 40:.0f}px"></div>')
    ops = f'tl.fromTo("#{pid}l",{{scaleX:0}},{{scaleX:1,duration:{n * step:.2f},ease:"none"}},{t0:.3f});'
    for k in range(n):
        kid = f"{pid}k{k}"; x = x0 + k * (size + gap); tk = t0 + k * step
        html += (f'<div class="ico" id="{kid}" style="left:{x:.0f}px;top:{y - size / 2:.0f}px">{svg(icon_name, size, sw=1.9)}</div>'
                 f'<div class="chk" id="{kid}c" style="left:{x + size - 26:.0f}px;top:{y - size / 2 - 16:.0f}px;width:46px;height:46px">{svg("check", 28, color="#0b0b0b", sw=3.6)}</div>')
        ops += pop_in(f"#{kid}", tk) + f'tl.fromTo("#{kid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{tk + 0.12:.3f});'
        ops += fade_out(f"#{kid}", t1, hard=hard_out) + fade_out(f"#{kid}c", t1, hard=hard_out)
        c.sfx("pop", tk, -1 - k * 0.4); c.sfx("tick", tk + 0.12, 0)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{pid}", t1, hard=hard_out))


def progress(c, layer, t0, dur, t1, y=985, w=640, label="INSTALLATION DU SYSTÈME", hard_out=True):
    """Barre de progression qui se remplit (0 → 100 %) avec son libellé, puis une coche : « on installe le système »."""
    pid = c.uid("pg")
    html = (f'<div class="prog" id="{pid}" style="left:{540 - w / 2:.0f}px;top:{y - 62}px;width:{w}px"><div class="pgl"><span>{label}</span><b id="{pid}n">0 %</b></div>'
            f'<div class="pgt"><div class="pgf" id="{pid}f"></div></div></div>')
    ops = (f'tl.fromTo("#{pid}",{{opacity:0,y:18,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.22,ease:"power2.out"}},{t0:.3f});'
           f'tl.fromTo("#{pid}f",{{scaleX:0}},{{scaleX:1,duration:{dur},ease:"power1.inOut"}},{t0 + 0.08:.3f});'
           f'var _g{pid}={{v:0}};tl.fromTo(_g{pid},{{v:0}},{{v:100,duration:{dur},ease:"power1.inOut",onUpdate:function(){{'
           f'document.getElementById("{pid}n").textContent=Math.round(this.targets()[0].v)+" %"}}}},{t0 + 0.08:.3f});'
           f'tl.to("#{pid}",{{scale:1.05,duration:0.1,yoyo:true,repeat:1,ease:"power2.out"}},{t0 + 0.08 + dur:.3f});' + fade_out(f"#{pid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("swoosh", t0, -3)
    for k in range(6): c.sfx("tick", t0 + 0.08 + dur * k / 6, -1)
    c.sfx("check", t0 + 0.08 + dur, 0)


def red_slash(c, layer, t, t1, cx=540, cy=985, w=420, rot=-14, hard_out=True):
    """Trait rouge qui barre ce qui est dessous (« si vous NE dépendiez PAS de… »)."""
    rid = c.uid("rs")
    html = f'<div class="rslash" id="{rid}" style="left:{cx - w / 2:.0f}px;top:{cy - 7:.0f}px;width:{w}px"></div>'
    ops = (f'tl.fromTo("#{rid}",{{scaleX:0,rotation:{rot}}},{{scaleX:1,rotation:{rot},duration:0.16,ease:"power3.out"}},{t:.3f});'
           + fade_out(f"#{rid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("slash", t + 0.05, 0); c.sfx("hit", t + 0.1, -4)


def comment_bubble(c, layer, t0, t1, text, y=985, who="Ce qu'on me dit souvent", t_down=None, hard_out=False, wrap=False):
    """Bulle de commentaire (avatar + citation), puis un pouce vers le bas rouge qui s'y colle : « certains me disent que… »."""
    bid = c.uid("cb")
    html = (f'<div class="cbub{" wrap" if wrap else ""}" id="{bid}" style="top:{y - 90}px"><div class="cav">{svg("person", 44, color="#fff", sw=2.2)}</div>'
            f'<div class="cbt"><div class="cnm">{who}</div><div class="ctx">« {text} »</div></div>'
            f'<div class="cdn" id="{bid}d">{svg("thumb", 44, color="#fff", sw=2.3)}</div></div>')
    ops = (f'tl.fromTo("#{bid}",{{opacity:0,scale:0.6,y:30,filter:"blur(8px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           + (f'tl.fromTo("#{bid}d",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(3)"}},{t_down:.3f});' if t_down else "")
           + fade_out(f"#{bid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("pop", t0, 0); c.sfx("notif", t0 + 0.05, -3)
    if t_down: c.sfx("hit", t_down, -3)


def stat_tiles(c, card, tiles, header=None, footer=None, pre=None, title=None, y=830, size=420, gap=40):
    """Tableau de bord : deux tuiles côte à côte (icône, grand chiffre qui défile, mots dits à leur timestamp).
       tiles = [(i_chiffre, i0, i1, [retour à la ligne après le mot i], icône), ...]  header = (i0, i1, y)  pre = (i0, i1, y) petite ligne
       footer = (i0, i1, y, icône) pastille ; title = libellé fixe en haut (ex. « Campagne Meta Ads »)."""
    ws = c.words; t0 = card.t0; html = '<div class="stiles">'; ops = ""
    def wspan(i, pid): return f'<span class="w" id="{pid}w{i}">{clean(ws[i]["w"])}</span>'
    def wops(i0, i1, pid):
        return "".join(f'tl.fromTo("#{pid}w{i}",{{opacity:0,y:12,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.2,ease:"power2.out"}},'
                       f'{max(ws[i]["s"], t0):.3f});' for i in range(i0, i1 + 1))
    if title:
        tid = c.uid("tt")
        html += f'<div class="sttl" style="top:{title[1] - 30}px"><span id="{tid}">{svg(title[2], 40, sw=2.3)}<span>{title[0]}</span></span></div>'
        ops += f'tl.fromTo("#{tid}",{{opacity:0,y:-16}},{{opacity:1,y:0,duration:0.24,ease:"power2.out"}},{t0 + 0.12:.3f});'
    for name, spec in (("sh", header), ("spre", pre)):
        if spec:
            i0, i1, yy = spec; pid = c.uid(name)
            html += f'<div class="{name}" style="top:{yy - 28}px">' + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</div>'; ops += wops(i0, i1, pid)
    n = len(tiles); total = n * size + (n - 1) * gap; x0 = 540 - total / 2
    for k, (inum, i0, i1, brk, ic) in enumerate(tiles):
        pid = c.uid("tl"); ta = max(ws[inum]["s"], t0) - 0.04; val = int(re.sub(r"\D", "", ws[inum]["w"]))
        html += (f'<div class="stile" id="{pid}" style="left:{x0 + k * (size + gap):.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px">'
                 f'<div class="tic">{svg(ic, 50, color="#0b0b0b", sw=2.2)}</div><div class="tn" id="{pid}n">0</div>'
                 f'<div class="ttx">' + "".join(wspan(i, pid) + ("<br/>" if i in brk else " ") for i in range(i0, i1 + 1)) + '</div></div>')
        ops += (f'tl.fromTo("#{pid}",{{opacity:0,scale:0.6,y:40,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.32,ease:"back.out(1.7)"}},{ta:.3f});'
                f'var _t{pid}={{v:0}};tl.fromTo(_t{pid},{{v:0}},{{v:{val},duration:0.4,ease:"power2.out",onUpdate:function(){{'
                f'document.getElementById("{pid}n").textContent=Math.round(this.targets()[0].v)}}}},{ta:.3f});' + wops(i0, i1, pid))
        c.sfx("notif", ta, -2); c.sfx("pop", ta, -1)
        for j in range(4): c.sfx("tick", ta + 0.4 * (j / 4) ** 1.5, -j)
    if footer:
        i0, i1, yy, ic = footer; pid = c.uid("sf"); ta = max(ws[i0]["s"], t0) - 0.04
        html += (f'<div class="sfoot" style="top:{yy - 42}px"><span class="sfp" id="{pid}">{svg(ic, 46, sw=2.4)}<span>'
                 + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</span></span></div>')
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{ta:.3f});' + wops(i0, i1, pid)
        c.sfx("check", ta, 0)
    card.add(html + "</div>", ops)


def doc_stack(c, card, t0, t1, n=7, cx=540, y=1010, w=250, h=320, step=None):
    """Pile de devis qui monte : n feuilles s'empilent l'une sur l'autre (à associer à un big_counter)."""
    did = c.uid("dk"); step = step or 0.9 / n; html = f'<div class="dstack" id="{did}">'; ops = ""
    for k in range(n):
        kid = f"{did}s{k}"; rot = ((k * 37) % 13) - 6; dx = ((k * 53) % 31) - 15
        html += (f'<div class="dsh" id="{kid}" style="left:{cx - w / 2 + dx:.0f}px;top:{y - h / 2 - k * 22:.0f}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
                 f'{svg("doc", 120, color="#0b0b0b", sw=1.6)}</div>')
        ops += f'tl.fromTo("#{kid}",{{opacity:0,y:-260,rotation:{rot - 12}}},{{opacity:1,y:0,rotation:{rot},duration:0.3,ease:"power3.out"}},{t0 + k * step:.3f});'
        c.sfx("pop" if k % 2 else "textpop", t0 + k * step + 0.2, -2)
    card.add(html + "</div>", ops + fade_out(f"#{did}", t1, hard=True))


# ════════════════════════════ motion design v6 (pub 07 : sur le chantier, façon vlog) ════════════════════════════
ICONS.update({
    "gear": "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z",
})
# contour simplifié de la métropole (longitude, latitude), sens horaire depuis Dunkerque, + Corse
FRANCE = [(2.4, 51.05), (3.2, 50.75), (4.2, 49.95), (4.85, 50.15), (5.8, 49.55), (6.7, 49.2), (8.2, 48.97), (7.8, 48.5), (7.6, 47.58), (6.85, 47.0),
          (6.1, 46.25), (6.8, 46.4), (7.0, 45.9), (7.1, 45.3), (6.65, 45.1), (7.0, 44.7), (6.9, 44.35), (7.7, 44.15), (7.5, 43.78), (7.0, 43.55),
          (6.65, 43.2), (5.95, 43.08), (5.35, 43.3), (4.6, 43.4), (3.9, 43.5), (3.3, 43.25), (3.05, 43.0), (3.05, 42.55), (3.17, 42.43), (2.0, 42.4),
          (1.45, 42.6), (0.7, 42.7), (-0.3, 42.8), (-1.3, 43.05), (-1.78, 43.37), (-1.5, 43.5), (-1.3, 44.6), (-1.15, 45.55), (-1.2, 46.15), (-1.8, 46.5),
          (-2.2, 47.25), (-3.1, 47.5), (-4.35, 47.8), (-4.75, 48.05), (-4.75, 48.4), (-4.0, 48.72), (-3.0, 48.85), (-2.7, 48.55), (-2.0, 48.65),
          (-1.5, 48.63), (-1.6, 48.85), (-1.8, 49.4), (-1.95, 49.72), (-1.25, 49.7), (-1.1, 49.35), (-0.3, 49.3), (0.1, 49.5), (0.2, 49.7),
          (1.08, 49.93), (1.55, 50.2), (1.58, 50.75), (1.85, 50.95)]
CORSE = [(9.4, 43.0), (9.55, 42.1), (9.2, 41.4), (8.6, 41.9), (8.6, 42.4), (9.3, 42.7)]


def live_badge(c, layer, t0, t1, text="SUR LE CHANTIER", y=236):
    """Pastille « on y est en ce moment » : point rouge qui clignote + texte (ouverture façon vlog)."""
    bid = c.uid("lv")
    html = f'<div class="liveb" id="{bid}" style="top:{y - 34}px"><span class="lvp"><i id="{bid}d"></i><span>{text}</span></span></div>'
    ops = (f'tl.fromTo("#{bid}",{{opacity:0,y:-50,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.7)"}},{t0:.3f});'
           f'tl.to("#{bid}d",{{opacity:0.2,duration:0.32,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.32))}}},{t0 + 0.3:.3f});'
           f'tl.to("#{bid}",{{opacity:0,y:-30,filter:"blur(8px)",duration:0.16,ease:"power2.in"}},{t1 - 0.16:.3f});')
    _put(c, layer, html, ops); c.sfx("pop", t0 + 0.08, -3)


def france_map(c, layer, t0, t1, cx=540, top=150, size=290, lon=7.0, lat=43.62, label="Côte d'Azur", sub=None, t_sub=None, t_pin=None):
    """Mini-carte : le contour de la France se trace, une épingle rouge tombe sur le lieu, étiquette dessous (sub = précision qui arrive à t_sub).
       À poser sur un plan large (au-dessus de la tête) ou dans une carte."""
    mid = c.uid("fm"); pad = 24; k = (size - 2 * pad) / 10.04; t_pin = t0 + 0.36 if t_pin is None else t_pin
    P = lambda lo, la: ((lo + 5.0) * 0.69 * k + pad, (51.2 - la) * k + pad)
    path = lambda pts: "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (P(*q) for q in pts)) + "Z"
    px, py = P(lon, lat)
    html = (f'<div class="fmap" id="{mid}" style="left:{cx - size / 2:.0f}px;top:{top}px;width:{size}px;height:{size}px">'
            f'<svg viewBox="0 0 {size} {size}" width="{size}" height="{size}"><path class="ff" id="{mid}f" d="{path(FRANCE)}"/><path class="ff" id="{mid}g" d="{path(CORSE)}"/>'
            f'<path class="fo" id="{mid}o" d="{path(FRANCE)}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<path class="fo" id="{mid}c" d="{path(CORSE)}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
            f'<div class="fring" id="{mid}r" style="left:{px - 30:.0f}px;top:{py - 30:.0f}px"></div>'
            f'<div class="fpin" id="{mid}p" style="left:{px - 29:.0f}px;top:{py - 53:.0f}px">{svg("pin", 58, sw=2.4)}</div></div>'
            f'<div class="fml" id="{mid}l" style="top:{top + size + 14}px"><span class="f1">{label}</span>' + (f'<div class="f2" id="{mid}s">{sub}</div>' if sub else "") + '</div>')
    ops = (f'tl.fromTo("#{mid}",{{opacity:0,scale:0.6,y:-40,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.28,ease:"back.out(1.7)"}},{t0:.3f});'
           f'tl.to(["#{mid}o","#{mid}c"],{{strokeDashoffset:0,duration:0.5,ease:"power2.inOut"}},{t0 + 0.08:.3f});'
           f'tl.fromTo(["#{mid}f","#{mid}g"],{{opacity:0}},{{opacity:1,duration:0.3}},{t0 + 0.4:.3f});'
           f'tl.fromTo("#{mid}p",{{opacity:0,y:-150}},{{opacity:1,y:0,duration:0.38,ease:"bounce.out"}},{t_pin:.3f});'
           # immediateRender:false : sinon l'onde serait visible dès le début de la vidéo
           f'tl.fromTo("#{mid}r",{{opacity:0.95,scale:0.2}},{{opacity:0,scale:2.4,duration:0.8,ease:"power2.out",immediateRender:false}},{t_pin + 0.3:.3f});'
           f'tl.fromTo("#{mid}l",{{opacity:0,y:-16,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.24,ease:"power2.out"}},{t_pin + 0.18:.3f});')
    if sub: ops += f'tl.fromTo("#{mid}s",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{(t_pin + 0.6 if t_sub is None else t_sub):.3f});'
    for sel in (f"#{mid}", f"#{mid}l"): ops += fade_out(sel, t1, hard=True)
    _put(c, layer, html, ops)
    c.sfx("swoosh", t0 + 0.03, -3); c.sfx("write", t0 + 0.1, -2); c.sfx("ping", t_pin + 0.3, 0)
    if sub: c.sfx("pop", (t_pin + 0.6 if t_sub is None else t_sub), -3)


def dimension(c, layer, t0, t1, y=800, w=760, hard_out=True):
    """Cote d'architecte : un trait de mesure (flèches et butées aux deux bouts) s'étire du centre vers les bords — « 100 m² »."""
    did = c.uid("dm")
    html = (f'<div class="dimw" id="{did}" style="left:{540 - w / 2:.0f}px;top:{y - 30}px;width:{w}px"><svg viewBox="0 0 {w} 60" width="{w}" height="60">'
            f'<path d="M5 6v48 M{w - 5} 6v48 M12 30h{w - 24} M34 14 12 30l22 16 M{w - 34} 14l22 16-22 16"/></svg></div>')
    ops = f'tl.fromTo("#{did}",{{opacity:0,scaleX:0.05}},{{opacity:1,scaleX:1,duration:0.42,ease:"power3.out"}},{t0:.3f});' + fade_out(f"#{did}", t1, hard=hard_out)
    _put(c, layer, html, ops); c.sfx("write", t0, -1)


def gear_install(c, layer, t0, t_in, t1, y=985, s=1.0, hard_out=True):
    """« Un système que j'installe dans votre entreprise » : deux engrenages qui tournent ; à t_in une flèche les relie à un immeuble, qui reçoit une coche.
       s = échelle de l'ensemble. Au-dessus de la tête (y≈250, s≈0.85) il se lit mieux que sur le t-shirt, où il croise le micro."""
    gid = c.uid("gi"); T = max(t1 - t0, 0.5)
    html = (f'<div class="gins" id="{gid}" style="transform:scale({s});transform-origin:540px {y}px">'
            f'<div class="gg" id="{gid}a" style="left:240px;top:{y - 70}px">{svg("gear", 140, sw=1.7)}</div>'
            f'<div class="gg" id="{gid}b" style="left:356px;top:{y - 118}px">{svg("gear", 92, sw=2.1)}</div>'
            f'<div class="ga" style="left:486px;top:{y - 30}px"><svg viewBox="0 0 170 60" width="170" height="60">'
            f'<path id="{gid}r" d="M6 30h152 M132 10l26 20-26 20" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>'
            f'<div class="gt" id="{gid}t" style="left:686px;top:{y - 75}px">{svg("building", 86, sw=1.9)}</div>'
            f'<div class="gc" id="{gid}c" style="left:806px;top:{y - 97}px">{svg("check", 32, sw=3.6)}</div></div>')
    ops = (pop_in(f"#{gid}a", t0) + pop_in(f"#{gid}b", t0 + 0.08)
           + f'tl.to("#{gid}a svg",{{rotation:{90 * T:.0f},duration:{T:.2f},ease:"none"}},{t0:.3f});'
           + f'tl.to("#{gid}b svg",{{rotation:{-137 * T:.0f},duration:{T:.2f},ease:"none"}},{t0:.3f});'
           + f'tl.to("#{gid}r",{{strokeDashoffset:0,duration:0.26,ease:"power2.out"}},{t_in:.3f});'
           + pop_in(f"#{gid}t", t_in + 0.14)
           + f'tl.fromTo("#{gid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{t_in + 0.48:.3f});'
           + f'tl.to("#{gid}t",{{keyframes:[{{scale:1.1,duration:0.1}},{{scale:1,duration:0.14}}],ease:"power2.out"}},{t_in + 0.48:.3f});'
           + fade_out(f"#{gid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("pop", t0, -1); c.sfx("tick", t0 + 0.12, 0); c.sfx("tick", t0 + 0.3, -1); c.sfx("swoosh", t_in, -3); c.sfx("pop", t_in + 0.14, -1); c.sfx("check", t_in + 0.48, 0)


def focus_frame(c, layer, t0, t1, x=110, y=250, w=860, h=1000, label=None, icon_name="check", hard_out=True):
    """Viseur d'appareil photo : quatre coins qui se resserrent sur le chantier, étiquette en haut du cadre."""
    fid = c.uid("fc"); L = 96
    cs = [(x, y, f"M0 {L}V0H{L}"), (x + w - L, y, f"M0 0H{L}V{L}"), (x, y + h - L, f"M0 0V{L}H{L}"), (x + w - L, y + h - L, f"M0 {L}H{L}V0")]
    html = f'<div class="foc" id="{fid}" style="transform-origin:{x + w / 2:.0f}px {y + h / 2:.0f}px">' + "".join(
        f'<svg style="left:{cx - 8}px;top:{cy - 8}px" viewBox="-8 -8 {L + 16} {L + 16}" width="{L + 16}" height="{L + 16}"><path d="{d}"/></svg>' for cx, cy, d in cs)
    if label: html += f'<div class="fol" id="{fid}l" style="top:{y + 30}px"><span>{svg(icon_name, 40, color="#0b0b0b", sw=3.2)}<span>{label}</span></span></div>'
    ops = (f'tl.fromTo("#{fid}",{{opacity:0,scale:1.28}},{{opacity:1,scale:1,duration:0.24,ease:"power3.out"}},{t0:.3f});'
           + (f'tl.fromTo("#{fid}l",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.24:.3f});' if label else "")
           + f'tl.to("#{fid}",{{scale:1.025,duration:0.5,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((t1 - t0 - 0.4) / 0.5))}}},{t0 + 0.3:.3f});' + fade_out(f"#{fid}", t1, hard=hard_out))
    _put(c, layer, html + "</div>", ops)
    c.sfx("shutter", t0 + 0.18, 0)
    if label: c.sfx("check", t0 + 0.26, -2)


def inbox_badge(c, card, t0, t_first, t_last, n=6, y=1000, size=300, icon_name="doc", footer=None):
    """Notifications : une grande tuile blanche (icône de devis) dont la pastille rouge compte 1 → n entre t_first et t_last.
       footer = (i0, i1, y, icône) : pastille de mots (ex. « chaque mois ») qui arrive au mot i0."""
    ws = c.words; bid = c.uid("ib"); D = t_last - t_first
    html = (f'<div class="ibox" id="{bid}" style="left:{540 - size / 2:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px">'
            f'{svg(icon_name, int(size * .58), color="#0b0b0b", sw=1.7)}<div class="ibn" id="{bid}n">1</div></div>')
    ops = (f'tl.fromTo("#{bid}",{{opacity:0,scale:0.5,y:50,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.fromTo("#{bid}n",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.14,ease:"back.out(3)"}},{t_first:.3f});'
           f'var _b{bid}={{v:1}};tl.fromTo(_b{bid},{{v:1}},{{v:{n}.01,duration:{D:.3f},ease:"none",onUpdate:function(){{'
           f'document.getElementById("{bid}n").textContent=Math.floor(this.targets()[0].v)}}}},{t_first:.3f});')
    c.sfx("pop", t0, -1); c.sfx("notif", t_first, -1)
    for k in range(1, n):
        tk = t_first + D * k / (n - 1)
        ops += (f'tl.to("#{bid}n",{{keyframes:[{{scale:1.3,duration:0.05}},{{scale:1,duration:0.08}}],ease:"power2.out"}},{tk:.3f});'
                f'tl.to("#{bid}",{{keyframes:[{{rotation:{3 if k % 2 else -3},duration:0.05}},{{rotation:0,duration:0.08}}],ease:"power2.out"}},{tk:.3f});')
        c.sfx("notif" if k % 2 == 0 else "tick", tk, -3 if k % 2 == 0 else 0)
    if footer:
        i0, i1, yy, ic = footer; pid = c.uid("if"); ta = max(ws[i0]["s"], card.t0) - 0.04
        html += (f'<div class="ibf" style="top:{yy - 44}px"><span id="{pid}">{svg(ic, 48, sw=2.4)}<span>'
                 + " ".join(clean(ws[i]["w"]) for i in range(i0, i1 + 1)) + '</span></span></div>')
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{ta:.3f});'
        c.sfx("check", ta, -1)
    card.add(html, ops)


def choice_tiles(c, layer, t1, tiles, y=1190, w=450, h=290, gap=36, mid="OU", t_mid=None, hard_out=True):
    """Deux tuiles vitrées côte à côte (icône + libellé sur deux lignes) séparées par une pastille « OU » : tiennent lieu de sous-titre.
       tiles = [(t, icône, "LIGNE 1", "LIGNE 2"), (t, icône, "LIGNE 1", "LIGNE 2")]"""
    cid = c.uid("ct"); total = 2 * w + gap; x0 = 540 - total / 2; html = f'<div class="chz" id="{cid}">'; ops = ""
    for k, (tk, ic, l1, l2) in enumerate(tiles):
        kid = f"{cid}k{k}"
        html += (f'<div class="cht" id="{kid}" style="left:{x0 + k * (w + gap):.0f}px;top:{y - h / 2:.0f}px;width:{w}px;height:{h}px">'
                 f'<div class="chi">{svg(ic, 74, color="#0b0b0b", sw=2.1)}</div><div class="chl">{l1}<br/>{l2}</div></div>')
        ops += f'tl.fromTo("#{kid}",{{opacity:0,scale:0.6,y:40,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{tk:.3f});'
        c.sfx("pop", tk, -1); c.sfx("swoosh", tk + 0.03, -3)
    if mid:
        tm = t_mid if t_mid is not None else tiles[1][0] - 0.3
        html += f'<div class="chm" id="{cid}m" style="left:{540 - 44}px;top:{y - 44:.0f}px">{mid}</div>'
        ops += f'tl.fromTo("#{cid}m",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{tm:.3f});'
        c.sfx("tick", tm, 0)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{cid}", t1, hard=hard_out))


# ════════════════════════════ motion design v7 (pub 06 : le chiffre d'abord) ════════════════════════════
def receipt(c, card, rows, logo=None, title="Campagne Meta Ads", total=None, footer=None, x=160, top=262, w=760):
    """Ticket de caisse : une bande de papier (bord en dents de scie) s'imprime par à-coups ; chaque ligne = grande quantité + libellé dit mot à mot.
       rows = [(i_quantité, i0, i1, [retour à la ligne après le mot i]), …]   total = ("TOTAL", "13 DEMANDES", t)   footer = (i0, i1, icône) bandeau noir.
       Le ticket se déroule : en-tête + 1re ligne à l'arrivée de la carte, puis chaque ligne juste avant son chiffre, puis total + bandeau."""
    ws = c.words; rid = c.uid("rc"); t0 = card.t0
    H_HD, H_ROW, H_TOT, H_FT, PAD = 226, 186, 112, 104, 54
    def wspan(i): return f'<span class="w" id="{rid}w{i}">{clean(ws[i]["w"])}</span>'
    def wop(i): return (f'tl.fromTo("#{rid}w{i}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.18,ease:"power2.out"}},{max(ws[i]["s"], t0 + 0.2):.3f});')
    inner = (f'<div class="rhd">' + (f'<div class="rlg" style="background-image:url({logo})"></div>' if logo else "") + f'<div class="rti">{title}</div></div>')
    ops = ""; steps = []; h = H_HD
    for k, (iq, i0, i1, brk) in enumerate(rows):
        tq = max(ws[iq]["s"], t0 + 0.2); val = int(re.sub(r"\D", "", ws[iq]["w"])); h += H_ROW
        steps.append((t0 + 0.04 if k == 0 else ws[iq]["s"] - 0.14, h))
        inner += (f'<div class="rrow"><div class="rq" id="{rid}q{k}">0</div><div class="rl">'
                  + "".join(wspan(i) + ("<br/>" if i in brk else " ") for i in range(i0, i1 + 1)) + '</div></div>')
        ops += (f'var _r{rid}{k}={{v:0}};tl.fromTo(_r{rid}{k},{{v:0}},{{v:{val},duration:0.3,ease:"power2.out",onUpdate:function(){{'
                f'document.getElementById("{rid}q{k}").textContent=Math.round(this.targets()[0].v)}}}},{tq:.3f});'
                f'tl.fromTo("#{rid}q{k}",{{scale:1.5}},{{scale:1,duration:0.28,ease:"back.out(2.4)",immediateRender:false}},{tq:.3f});'
                + "".join(wop(i) for i in range(i0, i1 + 1)))
        c.sfx("pop", tq, -1); c.sfx("tick", tq + 0.1, 0); c.sfx("tick", tq + 0.2, -1)
    if total:
        lab, val, tt = total; h += H_TOT
        inner += f'<div class="rtot"><span id="{rid}ta">{lab}</span><b id="{rid}tb">{val}</b></div>'
        ops += (f'tl.fromTo("#{rid}ta",{{opacity:0}},{{opacity:1,duration:0.16}},{tt:.3f});'
                f'tl.fromTo("#{rid}tb",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(2.2)"}},{tt + 0.06:.3f});')
        c.sfx("check", tt + 0.08, 0); c.sfx("bass", tt + 0.06, -5)
    if footer:
        i0, i1, ic = footer; h += H_FT
        inner += (f'<div class="rft" id="{rid}f">{svg(ic, 46, sw=2.4)}<span>' + " ".join(wspan(i) for i in range(i0, i1 + 1)) + '</span></div>')
        ops += (f'tl.fromTo("#{rid}f",{{opacity:0,scale:0.9}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(2)"}},{max(ws[i0]["s"], t0 + 0.2) - 0.04:.3f});'
                + "".join(wop(i) for i in range(i0, i1 + 1)))
    if total or footer: steps.append(((total[2] if total else ws[footer[0]]["s"]) - 0.16, h + PAD))
    else: steps[-1] = (steps[-1][0], h + PAD)
    html = (f'<div class="rcpw" id="{rid}" style="left:{x}px;top:{top}px;width:{w}px"><div class="rcp" id="{rid}p" style="height:0px">'
            f'<div class="rcpi" style="height:{h + PAD}px">{inner}</div></div></div>')
    ops += f'tl.fromTo("#{rid}",{{y:-70}},{{y:0,duration:0.34,ease:"power3.out"}},{t0 + 0.02:.3f});'
    for k, (ts, hh) in enumerate(steps):                        # le papier avance d'un cran à chaque ligne
        ops += f'tl.to("#{rid}p",{{height:{hh},duration:{0.3 if k == 0 else 0.22},ease:"power2.out"}},{ts:.3f});'
        c.sfx("write", ts, -1 if k else -3)
    card.add(html, ops)


def toggle_switch(c, layer, t0, t_on, t1, y=250, w=640, label="Système", off="non installé", on="installé chez vous", icon_name="gear", hard_out=True):
    """Interrupteur : une pastille vitrée (icône + libellé) dont le bouton glisse sur ON à t_on — la piste passe au vert, le sous-titre change."""
    tid = c.uid("tg")
    html = (f'<div class="tgl" id="{tid}" style="left:{540 - w / 2:.0f}px;top:{y - 62}px;width:{w}px"><div class="tgi">{svg(icon_name, 62, sw=1.8)}</div>'
            f'<div class="tgt"><div class="tg1">{label}</div><div class="tg2"><span id="{tid}a">{off}</span><span class="tgon" id="{tid}b">{on}</span></div></div>'
            f'<div class="tgs" id="{tid}s"><i id="{tid}k"></i></div></div>')
    ops = (f'tl.fromTo("#{tid}",{{opacity:0,scale:0.6,y:-40,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.7)"}},{t0:.3f});'
           f'tl.to("#{tid}k",{{x:76,duration:0.2,ease:"back.out(1.6)"}},{t_on:.3f});'
           f'tl.to("#{tid}s",{{backgroundColor:"#34C759",boxShadow:"0 0 26px rgba(52,199,89,.85)",duration:0.2}},{t_on:.3f});'
           f'tl.to("#{tid}a",{{opacity:0,duration:0.1}},{t_on:.3f});'
           f'tl.fromTo("#{tid}b",{{opacity:0,y:8}},{{opacity:1,y:0,duration:0.18,ease:"power2.out"}},{t_on + 0.08:.3f});'
           f'tl.to("#{tid} .tgi svg",{{rotation:{120 * max(t1 - t_on, 0.3):.0f},duration:{max(t1 - t_on, 0.3):.2f},ease:"none"}},{t_on:.3f});'
           f'tl.to("#{tid}",{{keyframes:[{{scale:1.06,duration:0.09}},{{scale:1,duration:0.14}}],ease:"power2.out"}},{t_on + 0.04:.3f});'
           + fade_out(f"#{tid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("pop", t0 + 0.02, -1); c.sfx("swoosh", t0, -3); c.sfx("click", t_on, 0); c.sfx("check", t_on + 0.12, 0)


def recap_tiles(c, card, t0, tiles, y=470, w=430, h=290, gap=36, title=None):
    """Rappel de la preuve (carton de fin) : tuiles vitrées « grand chiffre + libellé », ex. [("13", "demandes"), ("400 €", "de budget pub")] ;
       title = petite pastille au-dessus."""
    rid = c.uid("rt"); n = len(tiles); total = n * w + (n - 1) * gap; x0 = 540 - total / 2; html = f'<div class="rct" id="{rid}">'; ops = ""
    if title:
        html += f'<div class="rctt" style="top:{y - h / 2 - 86:.0f}px"><span id="{rid}t">{title}</span></div>'
        ops += f'tl.fromTo("#{rid}t",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.24,ease:"power2.out"}},{t0:.3f});'
    for k, (num, lab) in enumerate(tiles):
        kid = f"{rid}k{k}"; tk = t0 + 0.08 + 0.12 * k
        html += (f'<div class="rctl" id="{kid}" style="left:{x0 + k * (w + gap):.0f}px;top:{y - h / 2:.0f}px;width:{w}px;height:{h}px">'
                 f'<div class="rcn">{num}</div><div class="rcx">{lab}</div></div>')
        ops += f'tl.fromTo("#{kid}",{{opacity:0,scale:0.6,y:40,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{tk:.3f});'
        c.sfx("pop", tk, -2)
    card.add(html + "</div>", ops)


# ════════════════════════════ motion design v8 (pub 05 : « vous recherchez plus de chantiers ») ════════════════════════════
ICONS.update({
    "puzzle": "M10 3.6a2 2 0 0 1 4 0V5h3.5a1.5 1.5 0 0 1 1.5 1.5V10h-1.4a2 2 0 0 0 0 4H19v3.5a1.5 1.5 0 0 1-1.5 1.5H14v-1.4a2 2 0 0 0-4 0V19H6.5A1.5 1.5 0 0 1 5 17.5V14h1.4a2 2 0 0 0 0-4H5V6.5A1.5 1.5 0 0 1 6.5 5H10z",
})


def search_bar(c, layer, t0, t_type, dur, t1, text, y=260, w=780, t_found=None, found="trouvé", hard_out=True):
    """Barre de recherche : elle « pop », le texte se tape lettre à lettre (curseur qui clignote) ; t_found = une pastille verte « trouvé » s'y colle."""
    sid = c.uid("sb"); n = len(text)
    html = (f'<div class="sbar" id="{sid}" style="left:{540 - w / 2:.0f}px;top:{y - 56}px;width:{w}px">{svg("search", 54, sw=2.6)}'
            f'<span class="sbt"><span id="{sid}t"></span><i id="{sid}c"></i></span>'
            + (f'<span class="sbf" id="{sid}f">{svg("check", 30, color="#0b0b0b", sw=3.6)}<span>{found}</span></span>' if t_found else "") + '</div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,scale:0.7,y:-30,filter:"blur(10px)"}},{{opacity:1,scale:1,y:0,filter:"blur(0px)",duration:0.28,ease:"back.out(1.7)"}},{t0:.3f});'
           f'var _s{sid}={{v:0}};tl.fromTo(_s{sid},{{v:0}},{{v:{n},duration:{dur:.2f},ease:"none",onUpdate:function(){{'
           f'document.getElementById("{sid}t").textContent={json.dumps(text)}.slice(0,Math.round(this.targets()[0].v))}}}},{t_type:.3f});'
           f'tl.to("#{sid}c",{{opacity:0,duration:0.22,ease:"steps(1)",yoyo:true,repeat:{max(1, int((t1 - t0) / 0.22))}}},{t0 + 0.2:.3f});')
    if t_found:
        ops += (f'tl.fromTo("#{sid}f",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(2.6)"}},{t_found:.3f});'
                f'tl.to("#{sid}",{{keyframes:[{{scale:1.05,duration:0.08}},{{scale:1,duration:0.14}}],ease:"power2.out"}},{t_found:.3f});')
        c.sfx("check", t_found, 0); c.sfx("pop", t_found, -3)
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))
    c.sfx("pop", t0 + 0.02, -2)
    for k in range(max(2, int(dur / 0.09))): c.sfx("tick", t_type + k * 0.09, -4 - (k % 3))


def plug_in(c, layer, t0, t_base, t_snap, t1, y=262, piece="Système", base="Votre entreprise", hard_out=True):
    """« Un système que j'implémente dans votre entreprise » : la pièce de puzzle « SYSTÈME » arrive, la case « VOTRE ENTREPRISE » apparaît,
       la pièce s'y emboîte à t_snap (choc + coche)."""
    pid = c.uid("pg"); wb, wp = 470, 360; x0 = 540 - (wb + wp) / 2
    html = (f'<div class="plg" id="{pid}">'
            f'<div class="plb" id="{pid}b" style="left:{x0:.0f}px;top:{y - 62}px;width:{wb}px">{svg("building", 58, sw=1.9)}<span>{base}</span></div>'
            f'<div class="plp" id="{pid}p" style="left:{x0 + wb:.0f}px;top:{y - 62}px;width:{wp}px">{svg("puzzle", 58, color="#0b0b0b", sw=1.9)}<span>{piece}</span></div>'
            f'<div class="plc" id="{pid}c" style="left:{x0 + wb - 30:.0f}px;top:{y - 98}px">{svg("check", 34, color="#0b0b0b", sw=3.6)}</div></div>')
    off = 540 - (x0 + wb + wp / 2)                               # la pièce arrive seule, au centre
    ops = (f'tl.fromTo("#{pid}p",{{opacity:0,x:{off:.0f},scale:0.5,filter:"blur(10px)"}},{{opacity:1,x:{off:.0f},scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.to("#{pid}p",{{x:70,duration:0.34,ease:"power2.inOut"}},{t_base - 0.05:.3f});'
           f'tl.fromTo("#{pid}b",{{opacity:0,x:-60,filter:"blur(10px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.3,ease:"power3.out"}},{t_base:.3f});'
           f'tl.to("#{pid}p",{{x:0,duration:0.14,ease:"power3.in"}},{t_snap - 0.14:.3f});'
           f'tl.to(["#{pid}b","#{pid}p"],{{keyframes:[{{scale:1.06,duration:0.08}},{{scale:1,duration:0.16}}],ease:"power2.out"}},{t_snap:.3f});'
           f'tl.to("#{pid}b",{{borderColor:"#34C759",boxShadow:"0 0 30px rgba(52,199,89,.75)",duration:0.16}},{t_snap:.3f});'
           f'tl.fromTo("#{pid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{t_snap + 0.1:.3f});'
           + fade_out(f"#{pid}", t1, hard=hard_out))
    _put(c, layer, html, ops)
    c.sfx("pop", t0, -1); c.sfx("swoosh", t_base - 0.05, -3); c.sfx("pop", t_base, -3); c.sfx("hit", t_snap, -2); c.sfx("check", t_snap + 0.12, 0)


def week_timeline(c, card, t_a, t_b, counts=(2, 1, 2, 2), labels=("Sem. 1", "Sem. 2", "Sem. 3", "Sem. 4"), y=1010, col_w=180, gap=34, col_h=470, month=None):
    """Un mois en 4 semaines : 4 colonnes vitrées ; des fiches « devis » tombent dans les colonnes, de la semaine 1 à la 4, entre t_a et t_b.
       month = (t, "1 MOIS") : accolade au-dessus des colonnes."""
    wid = c.uid("wk"); n = len(counts); total = n * col_w + (n - 1) * gap; x0 = 540 - total / 2; html = f'<div class="wkt" id="{wid}">'; ops = ""
    N = sum(counts); k = 0; ch_h, ch_g = 86, 14
    for j, (cnt, lab) in enumerate(zip(counts, labels)):
        x = x0 + j * (col_w + gap)
        html += (f'<div class="wkc" id="{wid}c{j}" style="left:{x:.0f}px;top:{y - col_h / 2:.0f}px;width:{col_w}px;height:{col_h}px"></div>'
                 f'<div class="wkl" id="{wid}l{j}" style="left:{x - 20:.0f}px;top:{y + col_h / 2 + 16:.0f}px;width:{col_w + 40}px">{lab}</div>')
        ops += (f'tl.fromTo("#{wid}c{j}",{{opacity:0,scaleY:0.2}},{{opacity:1,scaleY:1,duration:0.26,ease:"power3.out"}},{card.t0 + 0.08 + 0.05 * j:.3f});'
                f'tl.fromTo("#{wid}l{j}",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:0.2,ease:"power2.out"}},{card.t0 + 0.14 + 0.05 * j:.3f});')
        for q in range(cnt):
            tk = t_a + (t_b - t_a) * (k / max(N - 1, 1)); top = y + col_h / 2 - 16 - (q + 1) * ch_h - q * ch_g
            html += (f'<div class="wkd" id="{wid}d{k}" style="left:{x + 14:.0f}px;top:{top:.0f}px;width:{col_w - 28}px;height:{ch_h}px">'
                     f'{svg("doc", 46, color="#0b0b0b", sw=2.0)}<span>DEVIS</span></div>')
            ops += f'tl.fromTo("#{wid}d{k}",{{opacity:0,y:-300}},{{opacity:1,y:0,duration:0.26,ease:"bounce.out"}},{tk:.3f});'
            c.sfx("notif" if k % 2 == 0 else "pop", tk + 0.1, -3 if k % 2 == 0 else -1); k += 1
    if month:
        tm, txt = month
        html += (f'<div class="wkm" id="{wid}m" style="left:{x0:.0f}px;top:{y - col_h / 2 - 96:.0f}px;width:{total:.0f}px">'
                 f'<svg viewBox="0 0 {total:.0f} 40" width="{total:.0f}" height="40" preserveAspectRatio="none"><path d="M3 37 Q3 20 30 20 H{total / 2 - 26:.0f} Q{total / 2:.0f} 20 {total / 2:.0f} 3 Q{total / 2:.0f} 20 {total / 2 + 26:.0f} 20 H{total - 30:.0f} Q{total - 3:.0f} 20 {total - 3:.0f} 37"/></svg>'
                 f'<span>{txt}</span></div>')
        ops += f'tl.fromTo("#{wid}m",{{opacity:0,y:16,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.26,ease:"back.out(1.8)"}},{tm:.3f});'
        c.sfx("swoosh", tm, -2); c.sfx("check", tm + 0.08, -2)
    card.add(html + "</div>", ops)


def ad_post(c, card, t0, photo, logo, name="T&T Construction", sub="Sponsorisé", strip="Construction · Rénovation", cta="En savoir plus",
            cx=540, top=150, w=740, img_h=340):
    """Publicité Facebook / Instagram stylisée (en-tête avec logo, photo, bandeau « En savoir plus ») : « c'est une campagne Meta Ads »."""
    aid = c.uid("ap")
    html = (f'<div class="apost" id="{aid}" style="left:{cx - w / 2:.0f}px;top:{top}px;width:{w}px">'
            f'<div class="aph"><div class="apl" style="background-image:url({logo})"></div><div><div class="apn">{name}</div>'
            f'<div class="aps">{sub} · {svg("megaphone", 22, color="#65676b", sw=2.4)}</div></div><div class="apd">•••</div></div>'
            f'<div class="api" style="height:{img_h}px"><div class="apim" id="{aid}i" style="background-image:url({photo})"></div></div>'
            f'<div class="apf"><div class="apt">{strip}</div><div class="apb" id="{aid}b">{cta}</div></div></div>')
    ops = (f'tl.fromTo("#{aid}",{{opacity:0,y:120,rotation:-4,scale:0.85}},{{opacity:1,y:0,rotation:-2,scale:1,duration:0.36,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{aid}i",{{scale:1}},{{scale:1.12,duration:{max(card.t1 - t0, 0.5):.2f},ease:"none"}},{t0:.3f});'
           f'tl.to("#{aid}b",{{keyframes:[{{scale:1.08,duration:0.12}},{{scale:1,duration:0.18}}],repeat:2,repeatDelay:0.5}},{t0 + 0.6:.3f});')
    card.add(html, ops)
    c.sfx("swoosh", t0 + 0.04, -1); c.sfx("pop", t0 + 0.1, -2)


# ════════════════════════════ motion design v7 (pubs 11 à 14, tournage du 21/10 : terrasse, polo noir) ════════════════════════════
ICONS.update({
    "question": "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3 M12 17h.01",
    "clock":    "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20z M12 6v6l4 2",
    "trend":    "M3 17l6-6 4 4 8-8 M15 7h6v6",
})


def _fr(v):
    """500000 -> « 500 000 » (espace fine insécable, comme big_counter)"""
    return f"{v:,}".replace(",", " ")


def ca_gauge(c, layer, t0, t_fill, dur, t1, value, y=1130, r=150, top="MINIMUM", suffix=" €", sub=None, sub_t=None, hard_out=True, cx=540):
    """Jauge circulaire qui se remplit pendant que le chiffre défile au centre (« 500 000 € de chiffre d'affaires ») :
       tient lieu de sous-titre pour le chiffre ; sub = légende sous la jauge, qui arrive à sub_t."""
    gid = c.uid("ga"); S = 2 * r + 40
    html = (f'<div class="gauge" id="{gid}" style="left:{cx - S / 2:.0f}px;top:{y - S / 2:.0f}px;width:{S}px;height:{S}px">'
            f'<svg viewBox="0 0 {S} {S}" width="{S}" height="{S}"><circle class="gt" cx="{S / 2}" cy="{S / 2}" r="{r}"/>'
            f'<circle class="gf" id="{gid}f" cx="{S / 2}" cy="{S / 2}" r="{r}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" '
            f'transform="rotate(-90 {S / 2} {S / 2})"/></svg>'
            f'<div class="gin"><div class="gtop">{top}</div><div class="gnum" id="{gid}n">0{suffix}</div></div></div>'
            + (f'<div class="gsub" id="{gid}s" style="top:{y + S / 2 + 6:.0f}px;left:{cx - 540:.0f}px">{sub}</div>' if sub else ""))
    ops = (f'tl.fromTo("#{gid}",{{opacity:0,scale:0.55,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.to("#{gid}f",{{strokeDashoffset:0,duration:{dur:.2f},ease:"power2.inOut"}},{t_fill:.3f});'
           f'var _g{gid}={{v:0}};tl.fromTo(_g{gid},{{v:0}},{{v:{value},duration:{dur:.2f},ease:"power2.inOut",onUpdate:function(){{'
           f'var s=Math.round(this.targets()[0].v/{1000 if value >= 10000 else 1})*{1000 if value >= 10000 else 1};s=s.toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"\\u202f");'
           f'document.getElementById("{gid}n").textContent=s+"{suffix}"}}}},{t_fill:.3f});'
           f'tl.to("#{gid}",{{keyframes:[{{scale:1.07,duration:0.08}},{{scale:1,duration:0.14}}],ease:"power2.out"}},{t_fill + dur:.3f});')
    if sub: ops += f'tl.fromTo("#{gid}s",{{opacity:0,y:18}},{{opacity:1,y:0,duration:0.24,ease:"power2.out"}},{(sub_t or t_fill + dur):.3f});' + fade_out(f"#{gid}s", t1, hard=hard_out)
    _put(c, layer, html, ops + fade_out(f"#{gid}", t1, hard=hard_out))
    c.sfx("pop", t0, -1)
    for k in range(9): c.sfx("tick", t_fill + dur * (k / 9) ** 1.3, -k * 0.4)
    c.sfx("hit", t_fill + dur, -3)


def funnel(c, card, t0, step, n, t1, y=930, label=None, t_label=None):
    """Entonnoir : des demandes (icônes de devis) tombent dedans à intervalles RÉGULIERS, un chantier coché sort à chaque fois
       et vient s'aligner dessous (« un flux de demandes régulier »)."""
    fid = c.uid("fn"); W_, H_ = 520, 330; x0 = 540 - W_ / 2; top = y - H_ / 2
    html = (f'<div class="fnl" id="{fid}"><svg class="fsv" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<path id="{fid}p" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M{x0:.0f} {top:.0f} H{x0 + W_:.0f} L{540 + 50} {top + H_ - 70:.0f} V{top + H_:.0f} '
            f'H{540 - 50} V{top + H_ - 70:.0f} Z"/></svg>')
    ops = f'tl.set("#{fid}",{{opacity:1}},{t0:.3f});tl.to("#{fid}p",{{strokeDashoffset:0,duration:0.45,ease:"power2.inOut"}},{t0:.3f});'
    gap = 26; sz = 96; tot = n * sz + (n - 1) * gap; xr = 540 - tot / 2; yr = top + H_ + 150
    for k in range(n):
        tk = t0 + 0.35 + k * step; did = f"{fid}d{k}"; hid = f"{fid}h{k}"; dx = (-90, 70, -30, 110, -120, 20)[k % 6]
        html += (f'<div class="fdoc" id="{did}" style="left:{540 + dx - 45:.0f}px;top:{top - 210:.0f}px">{svg("doc", 90, color="#0b0b0b", sw=1.8)}</div>'
                 f'<div class="ico" id="{hid}" style="left:{xr + k * (sz + gap):.0f}px;top:{yr - sz / 2:.0f}px">{svg("house", sz, sw=1.9)}</div>'
                 f'<div class="chk" id="{hid}c" style="left:{xr + k * (sz + gap) + sz - 28:.0f}px;top:{yr - sz / 2 - 16:.0f}px;width:46px;height:46px">{svg("check", 28, color="#0b0b0b", sw=3.6)}</div>')
        # la feuille tombe dans l'entonnoir (visible seulement pendant sa chute), le chantier coché apparaît dessous
        ops += (f'tl.set("#{did}",{{opacity:1}},{tk:.3f});'
                f'tl.fromTo("#{did}",{{y:0,x:0,scale:1,rotation:{(-14, 10, -6, 16, -10, 6)[k % 6]}}},{{y:{H_ + 120:.0f},x:{-dx:.0f},scale:0.45,rotation:0,duration:0.42,ease:"power2.in"}},{tk:.3f});'
                f'tl.set("#{did}",{{opacity:0}},{tk + 0.42:.3f});'
                + pop_in(f"#{hid}", tk + 0.4) +
                f'tl.fromTo("#{hid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{tk + 0.52:.3f});'
                f'tl.to("#{fid}p",{{keyframes:[{{scale:1.03,duration:0.06}},{{scale:1,duration:0.1}}],transformOrigin:"50% 50%"}},{tk + 0.36:.3f});')
        ops += fade_out(f"#{hid}", t1, hard=True) + fade_out(f"#{hid}c", t1, hard=True)
        c.sfx("swoosh", tk, -6); c.sfx("pop", tk + 0.4, -2 - k * 0.3); c.sfx("tick", tk + 0.52, -1)
    if label:
        lid = c.uid("fl")
        html += f'<div class="sfoot" style="top:{yr + 110:.0f}px"><span class="sfp" id="{lid}">{svg("check", 44, sw=2.6)}<span>{label}</span></span></div>'
        ops += f'tl.fromTo("#{lid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{t_label:.3f});'
        c.sfx("check", t_label, -1)
    card.add(html + "</div>", ops + fade_out(f"#{fid}", t1, hard=True))
    c.sfx("write", t0, -4)


def gap_bars(c, layer, t0, t_dip, t1, y=1000, h=230, label="CREUX", hard_out=True):
    """Deux gros chantiers (barres hautes, immeuble dessus) et, entre eux, des mois vides qui tombent en rouge : « subir les creux
       entre deux gros chantiers ». y = ligne de base."""
    gid = c.uid("gb"); hs = (1.0, 0.22, 0.12, 0.18, 0.95); bw, gap = 104, 30; tot = len(hs) * bw + (len(hs) - 1) * gap; x0 = 540 - tot / 2
    html = f'<div class="gbars" id="{gid}"><div class="gax" style="left:{x0 - 30:.0f}px;top:{y:.0f}px;width:{tot + 60:.0f}px"></div>'
    ops = f'tl.set("#{gid}",{{opacity:1}},{t0:.3f});'
    for k, f in enumerate(hs):
        bid = f"{gid}b{k}"; x = x0 + k * (bw + gap); hh = h * f; low = f < 0.5; tb = t0 + 0.06 * k
        html += f'<div class="gbar{" glow" if not low else ""}" id="{bid}" style="left:{x:.0f}px;top:{y - hh:.0f}px;width:{bw}px;height:{hh:.0f}px"></div>'
        ops += f'tl.fromTo("#{bid}",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"back.out(1.6)"}},{tb:.3f});'
        if low: ops += f'tl.to("#{bid}",{{backgroundColor:"#FF3B3B",boxShadow:"0 0 22px rgba(255,59,59,.7)",duration:0.12}},{t_dip + 0.04 * k:.3f});'
        else:
            iid = f"{gid}i{k}"
            html += f'<div class="ico" id="{iid}" style="left:{x + bw / 2 - 40:.0f}px;top:{y - hh - 96:.0f}px">{svg("building", 80, sw=1.9)}</div>'
            ops += pop_in(f"#{iid}", tb + 0.22) + fade_out(f"#{iid}", t1, hard=hard_out)
    html += f'<div class="glab" id="{gid}l" style="top:{y - h * 0.22 - 92:.0f}px">{label}</div>'
    ops += f'tl.fromTo("#{gid}l",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.16,ease:"power3.in"}},{t_dip:.3f});'
    _put(c, layer, html + "</div>", ops + fade_out(f"#{gid}", t1, hard=hard_out) + fade_out(f"#{gid}l", t1, hard=hard_out))
    c.sfx("swoosh", t0, -3); c.sfx("pop", t0 + 0.22, -2); c.sfx("hit", t_dip, -2)


def before_after(c, card, t0, t_after, t1, y=1000, w=430, h=560, gap=40,
                 left=("AVANT", "bubble", "Bouche-à-oreille"), right=("APRÈS", "gear", "Système Signé")):
    """Comparaison avant / après : à gauche, mini-barres irrégulières grises ; à droite (arrive à t_after), barres régulières
       qui montent, coche. La tuile de gauche s'éteint quand celle de droite s'allume."""
    bid = c.uid("ba"); x0 = 540 - w - gap / 2; html = f'<div class="ba" id="{bid}">'; ops = ""
    for side, (head, ic, cap) in enumerate((left, right)):
        pid = f"{bid}{'lr'[side]}"; x = x0 + side * (w + gap); vals = (0.9, 0.15, 0.55, 0.05, 0.7, 0.2) if side == 0 else (0.62, 0.68, 0.74, 0.8, 0.86, 0.92)
        html += (f'<div class="bat{" on" if side else ""}" id="{pid}" style="left:{x:.0f}px;top:{y - h / 2:.0f}px;width:{w}px;height:{h}px">'
                 f'<div class="bah">{head}</div><div class="bai">{svg(ic, 92, sw=1.9)}</div><div class="babs">')
        for j, v in enumerate(vals):
            html += f'<div class="bab" id="{pid}b{j}" style="height:{v * 170:.0f}px"></div>'
        html += f'</div><div class="bac">{cap}</div>' + (f'<div class="chk" id="{pid}c" style="right:-18px;top:-18px;left:auto">{svg("check", 34, color="#0b0b0b", sw=3.6)}</div>' if side else "") + '</div>'
        ta = t0 if side == 0 else t_after
        ops += (f'tl.fromTo("#{pid}",{{opacity:0,y:40,scale:0.8,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.7)"}},{ta:.3f});'
                f'tl.fromTo("#{pid} .bab",{{scaleY:0}},{{scaleY:1,duration:0.26,stagger:0.05,ease:"back.out(1.5)"}},{ta + 0.12:.3f});')
        if side: ops += f'tl.fromTo("#{pid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{ta + 0.3:.3f});'
        c.sfx("pop", ta, -1)
    ops += f'tl.to("#{bid}l",{{opacity:0.42,scale:0.94,filter:"grayscale(1)",duration:0.25}},{t_after:.3f});'
    c.sfx("swoosh", t_after, -2); c.sfx("check", t_after + 0.3, 0)
    card.add(html + "</div>", ops + fade_out(f"#{bid}", t1, hard=True))


def tally_grid(c, card, rows, header=None, total=None, footer=None, logo=None, x_num=150, x_ic=270, size=86, gap=14):
    """Les demandes comptées une à une : chaque ligne = grand chiffre qui défile + n icônes qui « pop » + les mots dits dessous.
       rows = [(i_chiffre, icône, y, i0, i1)]   header = (i0, i1, y)   total = (i, « 13 demandes », y)   footer = (i0, i1, y, icône)
       logo = (src, y, largeur, ratio). Les mots arrivent à leur temps (c.words)."""
    ws = c.words; t0 = card.t0; tid = c.uid("ty"); html = f'<div class="tally" id="{tid}">'; ops = ""
    def wspan(i, pid): return f'<span class="w" id="{pid}w{i}">{clean(ws[i]["w"])}</span>'
    def wops(i0, i1, pid):
        return "".join(f'tl.fromTo("#{pid}w{i}",{{opacity:0,y:12,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.2,ease:"power2.out"}},'
                       f'{max(ws[i]["s"], t0):.3f});' for i in range(i0, i1 + 1))
    if logo:
        src, ly, lw, lr = logo; lid = c.uid("tyl")
        html += f'<div class="logo" id="{lid}" style="left:{540 - lw / 2:.0f}px;top:{ly - lw * lr / 2:.0f}px;width:{lw}px;height:{lw * lr:.0f}px;background-image:url({src})"></div>'
        ops += pop_in(f"#{lid}", t0 + 0.08); c.sfx("sparkle", t0 + 0.1, -2)
    if header:
        i0, i1, yy = header; pid = c.uid("tyh")
        html += f'<div class="tyh" style="top:{yy - 26}px">' + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</div>'; ops += wops(i0, i1, pid)
    for inum, ic, yy, i0, i1 in rows:
        rid = c.uid("tyr"); ta = max(ws[inum]["s"], t0) - 0.04; val = int(re.sub(r"\D", "", ws[inum]["w"]))
        html += f'<div class="tyn" id="{rid}n" style="left:{x_num - 110}px;top:{yy - 95:.0f}px">0</div>'
        ops += (f'tl.fromTo("#{rid}n",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(2)"}},{ta:.3f});'
                f'var _y{rid}={{v:0}};tl.fromTo(_y{rid},{{v:0}},{{v:{val},duration:{0.06 * val + 0.1:.2f},ease:"none",onUpdate:function(){{'
                f'document.getElementById("{rid}n").textContent=Math.round(this.targets()[0].v)}}}},{ta:.3f});')
        per = max(1, min(val, int((1040 - x_ic) // (size + gap))))
        for k in range(val):
            kid = f"{rid}i{k}"; xk = x_ic + (k % per) * (size + gap); yk = yy - size / 2 - 22 + (k // per) * (size + gap); tk = ta + 0.06 * k
            html += f'<div class="tyc" id="{kid}" style="left:{xk:.0f}px;top:{yk:.0f}px;width:{size}px;height:{size}px">{svg(ic, int(size * .62), color="#0b0b0b", sw=2)}</div>'
            ops += pop_in(f"#{kid}", tk, 0.22, 0.3)
            c.sfx("pop" if k % 2 == 0 else "tick", tk, -3 - 0.3 * k)
        html += f'<div class="tyt" style="left:{x_ic}px;top:{yy + size / 2 - 4:.0f}px">' + " ".join(wspan(i, rid) for i in range(i0, i1 + 1)) + '</div>'
        ops += wops(i0, i1, rid); c.sfx("notif", ta, -3)
    if total:
        i, txt, yy = total; pid = c.uid("tyo"); ta = max(ws[i]["s"], t0)
        html += f'<div class="tyo" style="top:{yy - 60:.0f}px"><div class="tyr" id="{pid}r"></div><span id="{pid}">{txt}</span></div>'
        ops += (f'tl.fromTo("#{pid}r",{{scaleX:0}},{{scaleX:1,duration:0.25,ease:"power2.out"}},{ta - 0.1:.3f});'
                f'tl.fromTo("#{pid}",{{opacity:0,scale:1.5,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.22,ease:"power3.out"}},{ta:.3f});')
        c.sfx("bass", ta, -4); c.sfx("swoosh", ta, -3)
    if footer:
        i0, i1, yy, ic = footer; pid = c.uid("tyf"); ta = max(ws[i0]["s"], t0) - 0.04
        html += (f'<div class="sfoot" style="top:{yy - 42}px"><span class="sfp" id="{pid}">{svg(ic, 46, sw=2.4)}<span>'
                 + " ".join(wspan(i, pid) for i in range(i0, i1 + 1)) + '</span></span></div>')
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{ta:.3f});' + wops(i0, i1, pid)
        c.sfx("check", ta, 0)
    card.add(html + "</div>", ops)


def lead_feed(c, card, t0, t1, n=30, y_num=430, top=700, h=560, w=780, rows=12, label="demandes de devis", t_label=None):
    """Boîte de réception qui se remplit : un grand compteur 0 → n en haut, et des « Nouvelle demande de devis » qui défilent
       en continu dans une fenêtre (le flux), avec un petit son par arrivée."""
    fid = c.uid("fd"); D = t1 - t0; rh = 112; x = 540 - w / 2
    html = (f'<div class="bignum" id="{fid}n" style="top:{y_num}px;font-size:210px"><span id="{fid}v">0</span>'
            f'<div class="bsub" id="{fid}s">{label}</div></div>'
            f'<div class="feedw" id="{fid}" style="left:{x:.0f}px;top:{top}px;width:{w}px;height:{h}px"><div class="feedc" id="{fid}c">')
    kinds = ("Rénovation complète", "Salle de bain", "Extension", "Rénovation complète", "Cuisine", "Toiture", "Rénovation appartement",
             "Façade", "Rénovation complète", "Aménagement combles", "Salle de bain", "Extension")
    for k in range(rows):
        html += (f'<div class="frow"><div class="fri">{svg("doc", 46, color="#0b0b0b", sw=2)}</div><div class="frt"><b>Nouvelle demande de devis</b>'
                 f'<span>{kinds[k % len(kinds)]}</span></div><div class="frb">{"NOUVEAU" if k % 3 == 0 else "À l’instant" if k % 3 == 1 else "il y a 2 min"}</div></div>')
    html += '</div></div>'
    dist = rows * rh - h + 40
    ops = (f'tl.fromTo("#{fid}n",{{opacity:0,scale:0.6,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.fromTo("#{fid}s",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{(t_label or t0 + 0.3):.3f});'
           f'var _f{fid}={{v:0}};tl.fromTo(_f{fid},{{v:0}},{{v:{n},duration:{min(1.1, D - 0.3):.2f},ease:"power2.out",onUpdate:function(){{'
           f'document.getElementById("{fid}v").textContent=Math.round(this.targets()[0].v)}}}},{t0:.3f});'
           f'tl.fromTo("#{fid}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{t0 + 0.1:.3f});'
           f'tl.fromTo("#{fid}c",{{y:{h:.0f}}},{{y:{-dist:.0f},duration:{D - 0.15:.2f},ease:"power1.out"}},{t0 + 0.1:.3f});')
    card.add(html, ops + fade_out(f"#{fid}n", t1, hard=True) + fade_out(f"#{fid}", t1, hard=True))
    for k in range(10): c.sfx("notif" if k % 3 == 0 else "tick", t0 + 0.15 + min(1.1, D - 0.3) * (k / 10) ** 1.4, -2 - k * 0.4)


def rocket_chart(c, layer, t0, dur, t1, value, y=1000, w=640, h=300, prefix="+", suffix=" €", hard_out=True):
    """Courbe qui s'envole (projets générés) : le tracé monte de gauche à droite, le point de tête porte le chiffre qui défile."""
    rid = c.uid("rk"); x0 = 540 - w / 2; yb = y + h / 2
    pts = [(0, 0.02), (0.18, 0.06), (0.34, 0.1), (0.5, 0.2), (0.64, 0.36), (0.78, 0.58), (0.9, 0.8), (1.0, 1.0)]
    P = [(x0 + a * w, yb - b * h) for a, b in pts]
    html = (f'<div class="rkt" id="{rid}"><div class="rka" style="left:{x0 - 20:.0f}px;top:{yb:.0f}px;width:{w + 40}px"></div>'
            f'<svg class="rks" viewBox="0 0 1080 1920" width="1080" height="1920"><polyline id="{rid}l" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" '
            f'points="{" ".join(f"{px:.0f},{py:.0f}" for px, py in P)}"/></svg>'
            f'<div class="rkd" id="{rid}d" style="left:{P[-1][0] - 17:.0f}px;top:{P[-1][1] - 17:.0f}px"></div>'
            f'<div class="rkn" id="{rid}n" style="top:{P[-1][1] - 118:.0f}px">{prefix}0{suffix}</div></div>')
    ops = (f'tl.set("#{rid}",{{opacity:1}},{t0:.3f});'
           f'tl.to("#{rid}l",{{strokeDashoffset:0,duration:{dur:.2f},ease:"power2.in"}},{t0:.3f});'
           f'tl.fromTo("#{rid}d",{{scale:0}},{{scale:1,duration:0.2,ease:"back.out(3)"}},{t0 + dur - 0.05:.3f});'
           f'tl.fromTo("#{rid}n",{{opacity:0,scale:0.6,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"back.out(2)"}},{t0 + 0.15:.3f});'
           f'var _r{rid}={{v:0}};tl.fromTo(_r{rid},{{v:0}},{{v:{value},duration:{dur:.2f},ease:"power2.in",onUpdate:function(){{'
           f'var s=Math.round(this.targets()[0].v/1000)*1000;s=s.toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"\\u202f");'
           f'document.getElementById("{rid}n").textContent="{prefix}"+s+"{suffix}"}}}},{t0:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{rid}", t1, hard=hard_out))
    c.sfx("riser_short", t0, -4); c.sfx("write", t0, -3)
    for k in range(8): c.sfx("tick", t0 + dur * (k / 8) ** 0.8, -k * 0.4)
    c.sfx("hit", t0 + dur, -2)


def ceiling_bars(c, layer, t0, t_hit, t1, y_base=1330, y_ceil=820, label="PLAFOND"):
    """La croissance qui bute : des barres montent de plus en plus haut puis s'écrasent toutes sur une ligne rouge en pointillés
       (« le bouche-à-oreille a un plafond »). La ligne et son étiquette tombent à t_hit."""
    cid = c.uid("cb"); hs = (0.32, 0.55, 0.78, 1.0, 1.0, 1.0); bw, gap = 96, 30; tot = len(hs) * bw + (len(hs) - 1) * gap; x0 = 540 - tot / 2
    H = y_base - y_ceil; html = f'<div class="cbar" id="{cid}"><div class="cax" style="left:{x0 - 30:.0f}px;top:{y_base:.0f}px;width:{tot + 60:.0f}px"></div>'
    ops = f'tl.set("#{cid}",{{opacity:1}},{t0:.3f});'
    for k, f in enumerate(hs):
        bid = f"{cid}b{k}"; x = x0 + k * (bw + gap); tb = t0 + 0.08 * k
        html += f'<div class="cbb" id="{bid}" style="left:{x:.0f}px;top:{y_base - H * f:.0f}px;width:{bw}px;height:{H * f:.0f}px"></div>'
        if f < 1: ops += f'tl.fromTo("#{bid}",{{scaleY:0}},{{scaleY:1,duration:0.32,ease:"back.out(1.5)"}},{tb:.3f});'
        else:     # les dernières barres montent jusqu'au plafond… et s'y écrasent
            ops += (f'tl.fromTo("#{bid}",{{scaleY:0}},{{scaleY:1.12,duration:0.3,ease:"power2.out"}},{min(tb, t_hit - 0.3):.3f});'
                    f'tl.to("#{bid}",{{scaleY:1,duration:0.18,ease:"bounce.out"}},{t_hit:.3f});'
                    f'tl.to("#{bid}",{{backgroundColor:"#FF3B3B",boxShadow:"0 0 24px rgba(255,59,59,.7)",duration:0.1}},{t_hit:.3f});')
    html += (f'<div class="cline" id="{cid}l" style="left:{x0 - 50:.0f}px;top:{y_ceil - 4:.0f}px;width:{tot + 100:.0f}px"></div>'
             f'<div class="clab" id="{cid}t" style="top:{y_ceil - 92:.0f}px"><span>{svg("lock", 44, color="#fff", sw=2.6)}<span>{label}</span></span></div>')
    ops += (f'tl.fromTo("#{cid}l",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power3.out"}},{t_hit - 0.12:.3f});'
            f'tl.fromTo("#{cid}t",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.16,ease:"power3.in"}},{t_hit:.3f});')
    _put(c, layer, html + "</div>", ops + fade_out(f"#{cid}", t1, hard=True) + fade_out(f"#{cid}t", t1, hard=True))
    shake(c, t_hit, 12); c.sfx("swoosh", t0, -3)
    for k in range(3): c.sfx("pop", t0 + 0.08 * k, -2 - k)
    c.sfx("hit", t_hit, 0); c.sfx("bass", t_hit, -4)


def level_steps(c, layer, t0, t_lock, t1, y=1110, w=150, h=78, label="NIVEAU SUPÉRIEUR", hard_out=True):
    """Trois marches : un pion (maison) monte les deux premières, la troisième (« niveau supérieur ») est verrouillée ;
       le pion bute dessus à t_lock (cadenas rouge, secousse). y = sol."""
    sid = c.uid("lv"); x0 = 540 - 1.5 * w; html = f'<div class="lvl" id="{sid}">'; ops = f'tl.set("#{sid}",{{opacity:1}},{t0:.3f});'
    for k in range(3):
        kid = f"{sid}s{k}"; html += f'<div class="lvs{" top" if k == 2 else ""}" id="{kid}" style="left:{x0 + k * w:.0f}px;top:{y - (k + 1) * h:.0f}px;width:{w - 8}px;height:{(k + 1) * h:.0f}px"></div>'
        ops += f'tl.fromTo("#{kid}",{{scaleY:0}},{{scaleY:1,duration:0.26,ease:"back.out(1.6)"}},{t0 + 0.07 * k:.3f});'
    tok = f"{sid}p"; ts = 64; cx = lambda k: x0 + k * w + (w - 8) / 2 - ts / 2; cy = lambda k: y - (k + 1) * h - ts - 4
    html += (f'<div class="lvp" id="{tok}" style="left:{cx(0):.0f}px;top:{cy(0):.0f}px;width:{ts}px;height:{ts}px">{svg("house", 40, color="#0b0b0b", sw=2.2)}</div>'
             f'<div class="lvk" id="{sid}k" style="left:{cx(2) - 6:.0f}px;top:{cy(2) - 4:.0f}px">{svg("lock", 58, color="#fff", sw=2.4)}</div>'
             f'<div class="lvl2" id="{sid}t" style="left:{x0 + 2 * w - 160:.0f}px;top:{cy(2) - 70:.0f}px">{label}</div>')
    dy = cy(1) - cy(0); dx = cx(1) - cx(0)
    ops += (pop_in(f"#{tok}", t0 + 0.25) +
            f'tl.to("#{tok}",{{keyframes:[{{x:{dx / 2:.0f},y:{dy - 60:.0f},duration:0.16,ease:"power2.out"}},{{x:{dx:.0f},y:{dy:.0f},duration:0.14,ease:"power2.in"}}]}},{t0 + 0.55:.3f});'
            f'tl.fromTo("#{sid}t",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.3:.3f});'
            f'tl.to("#{tok}",{{keyframes:[{{x:{dx * 1.5:.0f},y:{2 * dy - 70:.0f},duration:0.15,ease:"power2.out"}},{{x:{dx:.0f},y:{dy:.0f},duration:0.2,ease:"bounce.out"}}]}},{t_lock - 0.15:.3f});'
            f'tl.fromTo("#{sid}k",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.14,ease:"power3.in"}},{t_lock - 0.02:.3f});'
            f'tl.to("#{sid}s2",{{backgroundColor:"rgba(255,59,59,.85)",boxShadow:"0 0 26px rgba(255,59,59,.7)",duration:0.12}},{t_lock:.3f});'
            f'tl.to("#{sid}t",{{color:"#FF3B3B",duration:0.12}},{t_lock:.3f});')
    _put(c, layer, html + "</div>", ops + fade_out(f"#{sid}", t1, hard=hard_out))
    c.sfx("pop", t0, -2); c.sfx("pop", t0 + 0.25, -1); c.sfx("swoosh", t0 + 0.55, -4); c.sfx("tick", t0 + 0.85, -1)
    shake(c, t_lock, 10); c.sfx("hit", t_lock, -1); c.sfx("slash", t_lock + 0.02, -4)


def month_grid(c, card, t0, days, t1, month="NOVEMBRE", y=930, cell=100, gap=14):
    """Un mois de calendrier (7 × 5 cases) : à chaque instant de `days` = [(t, case 0-34)], la case devient blanche avec une
       demande de devis (« chaque mois des demandes »). En-tête : le mois et les jours."""
    gid = c.uid("mg"); W_ = 7 * cell + 6 * gap; x0 = 540 - W_ / 2; top = y - (5 * cell + 4 * gap) / 2
    html = (f'<div class="mgrid" id="{gid}"><div class="mgm" style="top:{top - 150:.0f}px">{svg("calendar", 46, sw=2.4)}<span>{month}</span></div>'
            + "".join(f'<div class="mgd" style="left:{x0 + k * (cell + gap):.0f}px;top:{top - 56:.0f}px;width:{cell}px">{d}</div>' for k, d in enumerate("LMMJVSD")))
    for k in range(35):
        html += f'<div class="mgc" style="left:{x0 + (k % 7) * (cell + gap):.0f}px;top:{top + (k // 7) * (cell + gap):.0f}px;width:{cell}px;height:{cell}px"><i>{k + 1 if k < 30 else ""}</i></div>'
    ops = f'tl.fromTo("#{gid}",{{opacity:0,y:40,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"power2.out"}},{t0:.3f});'
    for j, (tk, k) in enumerate(days):
        did = f"{gid}x{j}"
        html += f'<div class="mgx" id="{did}" style="left:{x0 + (k % 7) * (cell + gap):.0f}px;top:{top + (k // 7) * (cell + gap):.0f}px;width:{cell}px;height:{cell}px">{svg("doc", int(cell * .56), color="#0b0b0b", sw=2)}</div>'
        ops += pop_in(f"#{did}", tk, 0.22, 0.3); c.sfx("notif" if j % 3 == 0 else "pop", tk, -3 - 0.2 * j)
    card.add(html + "</div>", ops + fade_out(f"#{gid}", t1, hard=True))


def pointer_label(c, layer, t0, t1, tip, lab, text, icon_name="pin", hard_out=True):
    """Étiquette reliée par une flèche courbe en pointillés à un point de l'image (« regardez où on est » : le chantier derrière)."""
    pid = c.uid("pt"); (xt, yt), (xl, yl) = tip, lab; mx, my = (xt + xl) / 2 + 90, min(yt, yl) - 60
    html = (f'<div class="ptr" id="{pid}"><svg class="pts" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<path id="{pid}a" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M{xl:.0f} {yl + 40:.0f} Q{mx:.0f} {my:.0f} {xt:.0f} {yt - 26:.0f}"/></svg>'
            f'<div class="ptd" id="{pid}d" style="left:{xt - 18:.0f}px;top:{yt - 18:.0f}px"></div>'
            f'<div class="ptl" id="{pid}l" style="left:{xl - 230:.0f}px;top:{yl - 40:.0f}px"><span>{svg(icon_name, 40, color="#0b0b0b", sw=2.6)}<span>{text}</span></span></div></div>')
    ops = (f'tl.set("#{pid}",{{opacity:1}},{t0:.3f});'
           f'tl.fromTo("#{pid}l",{{opacity:0,scale:0.6,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.26,ease:"back.out(2)"}},{t0:.3f});'
           f'tl.to("#{pid}a",{{strokeDashoffset:0,duration:0.38,ease:"power2.inOut"}},{t0 + 0.12:.3f});'
           f'tl.fromTo("#{pid}d",{{scale:0}},{{scale:1,duration:0.22,ease:"back.out(3)"}},{t0 + 0.45:.3f});'
           f'tl.to("#{pid}d",{{scale:1.35,duration:0.4,yoyo:true,repeat:{max(1, int((t1 - t0 - 0.7) / 0.4))},ease:"sine.inOut"}},{t0 + 0.67:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{pid}", t1, hard=hard_out))
    c.sfx("pop", t0, -1); c.sfx("write", t0 + 0.12, -3); c.sfx("ping", t0 + 0.45, -2)


def kanban(c, card, cols, top=600, w=430, gap=40, card_h=62, footer=None):
    """Tableau de suivi des demandes (façon logiciel de gestion) : une colonne par type, chaque demande y tombe à son tour et
       le compteur de la colonne avance. cols = [(titre, icône, n, t_premier, pas)]  footer = (i0, i1, y, icône)."""
    ws = c.words; kid = c.uid("kb"); x0 = 540 - w - gap / 2; html = f'<div class="kanb" id="{kid}">'; ops = ""
    for j, (title, ic, n, tf, step) in enumerate(cols):
        x = x0 + j * (w + gap); cid = f"{kid}c{j}"
        html += (f'<div class="kbc" id="{cid}" style="left:{x:.0f}px;top:{top:.0f}px;width:{w}px">'
                 f'<div class="kbh">{svg(ic, 40, sw=2.4)}<span>{title}</span><b id="{cid}n">0</b></div>')
        for k in range(n):
            html += (f'<div class="kbk" id="{cid}k{k}" style="height:{card_h}px">{svg("doc", 34, color="#0b0b0b", sw=2)}'
                     f'<span>Demande n°{k + 1}</span><i>Nouveau</i></div>')
        html += '</div>'
        ops += (f'tl.fromTo("#{cid}",{{opacity:0,y:50,filter:"blur(10px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.3,ease:"power2.out"}},{tf - 0.3:.3f});')
        for k in range(n):
            tk = tf + k * step
            ops += f'tl.fromTo("#{cid}k{k}",{{opacity:0,y:-90,scale:0.85}},{{opacity:1,y:0,scale:1,duration:0.24,ease:"back.out(1.8)"}},{tk:.3f});'
            c.sfx("notif" if k % 2 == 0 else "pop", tk, -3 - 0.3 * k)
        # compteur de la colonne : 1 à l'arrivée de la 1re demande (+0,1 s), n à la dernière (pas de tl.call / tl.set de texte)
        ops += (f'var _k{cid}={{v:0}};tl.fromTo(_k{cid},{{v:0}},{{v:{n},duration:{n * step:.3f},ease:"none",onUpdate:function(){{'
                f'document.getElementById("{cid}n").textContent=Math.min({n},Math.floor(this.targets()[0].v+0.001))}}}},{tf + 0.1 - step:.3f});')
    if footer:
        i0, i1, yy, ic = footer; pid = c.uid("kf"); ta = max(ws[i0]["s"], card.t0) - 0.04
        html += (f'<div class="sfoot" style="top:{yy - 42}px"><span class="sfp" id="{pid}">{svg(ic, 46, sw=2.4)}<span>'
                 + " ".join(clean(ws[i]["w"]) for i in range(i0, i1 + 1)) + '</span></span></div>')
        ops += f'tl.fromTo("#{pid}",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{ta:.3f});'
        c.sfx("check", ta, 0)
    card.add(html + "</div>", ops)


def devis_grid(c, card, t0, dur, n=30, per_row=6, y=1010, size=104, gap=18, y_num=420, label="demandes de devis", t_label=None):
    """Les devis qui s'accumulent : un grand compteur 0 → n en haut et une grille de n feuilles qui « pop » à la suite."""
    gid = c.uid("dg"); rows = -(-n // per_row); W_ = per_row * size + (per_row - 1) * gap; x0 = 540 - W_ / 2; top = y - (rows * size + (rows - 1) * gap) / 2
    html = (f'<div class="bignum" id="{gid}n" style="top:{y_num}px;font-size:210px"><span id="{gid}v">0</span>'
            f'<div class="bsub" id="{gid}s">{label}</div></div><div class="dgrid" id="{gid}">')
    ops = (f'tl.fromTo("#{gid}n",{{opacity:0,scale:0.6,filter:"blur(12px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.8)"}},{t0:.3f});'
           f'tl.fromTo("#{gid}s",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{(t_label or t0 + 0.3):.3f});'
           f'var _d{gid}={{v:0}};tl.fromTo(_d{gid},{{v:0}},{{v:{n},duration:{dur:.2f},ease:"none",onUpdate:function(){{'
           f'document.getElementById("{gid}v").textContent=Math.round(this.targets()[0].v)}}}},{t0:.3f});')
    for k in range(n):
        did = f"{gid}k{k}"; tk = t0 + dur * k / n
        html += f'<div class="dgk" id="{did}" style="left:{x0 + (k % per_row) * (size + gap):.0f}px;top:{top + (k // per_row) * (size + gap):.0f}px;width:{size}px;height:{size}px">{svg("doc", int(size * .55), color="#0b0b0b", sw=2)}</div>'
        ops += pop_in(f"#{did}", tk, 0.2, 0.3)
        if k % 3 == 0: c.sfx("tick" if k % 2 else "pop", tk, -3)
    card.add(html + "</div>", ops + fade_out(f"#{gid}n", card.t1, hard=True) + fade_out(f"#{gid}", card.t1, hard=True))
    c.sfx("notif", t0, -2); c.sfx("hit", t0 + dur, -3)


def contract_sign(c, layer, t0, t_sign, t1, cx=540, cy=1000, w=300, hard_out=True):
    """Un contrat (feuille blanche, lignes grises) : à t_sign la signature s'écrit en bas, puis une pastille verte « signé »."""
    sid = c.uid("ct"); h = w * 1.25
    d = ("M10 70 C 30 20, 55 18, 52 52 C 50 78, 30 82, 40 58 C 52 30, 80 30, 82 58 C 84 76, 98 72, 104 54 "
         "C 110 38, 118 42, 116 60 C 114 76, 130 74, 138 52 C 146 30, 160 36, 156 58 C 152 78, 172 76, 182 50 C 190 30, 204 40, 200 60")
    html = (f'<div class="ctr" id="{sid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px">'
            f'<div class="ctt">CONTRAT</div>' + "".join(f'<div class="ctl" style="width:{v}%"></div>' for v in (86, 92, 70, 88, 60))
            + f'<svg class="cts" viewBox="0 0 210 100" width="{w * 0.62:.0f}" height="{w * 0.3:.0f}"><path id="{sid}s" d="{d}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
            f'<div class="ctb"></div><div class="ctc" id="{sid}c">{svg("check", 40, color="#fff", sw=3.6)}</div></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,y:60,rotation:-8,scale:0.7,filter:"blur(10px)"}},{{opacity:1,y:0,rotation:-3,scale:1,filter:"blur(0px)",duration:0.32,ease:"back.out(1.7)"}},{t0:.3f});'
           f'tl.to("#{sid}s",{{strokeDashoffset:0,duration:0.6,ease:"power1.inOut"}},{t_sign:.3f});'
           f'tl.fromTo("#{sid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.24,ease:"back.out(3)"}},{t_sign + 0.6:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -3); c.sfx("write", t_sign, 0); c.sfx("check", t_sign + 0.6, 0)


ICONS.update({
    "gem":  "M6 3h12l4 6-10 12L2 9z M2 9h20 M9.5 3 7.5 9 12 21 16.5 9 14.5 3",
    "dice": "M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z M8 8h.01 M16 8h.01 M12 12h.01 M8 16h.01 M16 16h.01",
})


def threshold_meter(c, layer, t0, t_fill, t1, y=1020, w=760, mark=0.5, label="500 000 € / an", top="MINIMUM", ends=("0", "1 M€"), hard_out=True):
    """Règle graduée de chiffre d'affaires : un repère « MINIMUM » posé à `mark`, la jauge se remplit et le dépasse (coche) —
       « les entreprises à 500 000 € de chiffre d'affaires minimum »."""
    mid = c.uid("tm"); x0 = 540 - w / 2; xm = x0 + w * mark
    html = (f'<div class="thm" id="{mid}"><div class="tmt" style="left:{x0:.0f}px;top:{y - 18:.0f}px;width:{w}px"><div class="tmf" id="{mid}f"></div></div>'
            f'<div class="tme" style="left:{x0 - 60:.0f}px;top:{y + 34:.0f}px">{ends[0]}</div><div class="tme" style="left:{x0 + w - 60:.0f}px;top:{y + 34:.0f}px">{ends[1]}</div>'
            f'<div class="tmm" id="{mid}m" style="left:{xm - 3:.0f}px;top:{y - 58:.0f}px"></div>'
            f'<div class="tml" id="{mid}l" style="left:{xm - 200:.0f}px;top:{y - 150:.0f}px"><span class="t1">{top}</span><span class="t2">{label}</span></div>'
            f'<div class="chk" id="{mid}c" style="left:{x0 + w * 0.78 - 29:.0f}px;top:{y - 29:.0f}px">{svg("check", 34, color="#0b0b0b", sw=3.6)}</div></div>')
    ops = (f'tl.fromTo("#{mid}",{{opacity:0,y:30,filter:"blur(8px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:0.26,ease:"power2.out"}},{t0:.3f});'
           f'tl.fromTo("#{mid}m",{{scaleY:0}},{{scaleY:1,duration:0.2,ease:"back.out(2)"}},{t0 + 0.15:.3f});'
           f'tl.fromTo("#{mid}l",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.2:.3f});'
           f'tl.fromTo("#{mid}f",{{scaleX:0}},{{scaleX:0.78,duration:0.7,ease:"power2.inOut"}},{t_fill:.3f});'
           f'tl.to("#{mid}l",{{scale:1.08,duration:0.1,yoyo:true,repeat:1}},{t_fill + 0.7 * 0.62:.3f});'
           f'tl.fromTo("#{mid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{t_fill + 0.72:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{mid}", t1, hard=hard_out))
    c.sfx("pop", t0, -2); c.sfx("swoosh", t_fill, -3)
    for k in range(6): c.sfx("tick", t_fill + 0.7 * k / 6, -1)
    c.sfx("check", t_fill + 0.72, 0)


def trend_flip(c, layer, t0, t_flip, t1, y=1010, w=600, h=220, hard_out=True):
    """Le changement radical : une courbe rouge en dents de scie qui plonge (bouche-à-oreille), puis à t_flip une courbe blanche
       régulière qui monte en flèche la remplace."""
    fid = c.uid("tf"); x0 = 540 - w / 2; yb = y + h / 2
    red = [(0, .55), (.15, .25), (.3, .6), (.45, .15), (.6, .5), (.75, .1), (.9, .35), (1, .05)]
    up = [(0, .1), (.2, .22), (.4, .36), (.6, .52), (.8, .72), (1, .98)]
    pts = lambda P: " ".join(f"{x0 + a * w:.0f},{yb - b * h:.0f}" for a, b in P)
    tx, ty = x0 + w, yb - 0.98 * h
    html = (f'<div class="tfl" id="{fid}"><div class="tfa" style="left:{x0 - 20:.0f}px;top:{yb:.0f}px;width:{w + 40}px"></div>'
            f'<svg class="tfs" viewBox="0 0 1080 1920" width="1080" height="1920">'
            f'<polyline class="r" id="{fid}r" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" points="{pts(red)}"/>'
            f'<polyline class="u" id="{fid}u" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" points="{pts(up)}"/></svg>'
            f'<div class="tfh" id="{fid}h" style="left:{tx - 40:.0f}px;top:{ty - 40:.0f}px">{svg("arrow", 60, sw=3)}</div></div>')
    ops = (f'tl.set("#{fid}",{{opacity:1}},{t0:.3f});'
           f'tl.to("#{fid}r",{{strokeDashoffset:0,duration:{min(0.7, t_flip - t0 - 0.1):.2f},ease:"none"}},{t0:.3f});'
           f'tl.to("#{fid}r",{{opacity:0.18,duration:0.18}},{t_flip:.3f});'
           f'tl.to("#{fid}u",{{strokeDashoffset:0,duration:0.45,ease:"power2.out"}},{t_flip:.3f});'
           f'tl.fromTo("#{fid}h",{{opacity:0,scale:0,rotation:-60}},{{opacity:1,scale:1,rotation:-40,duration:0.22,ease:"back.out(2.5)"}},{t_flip + 0.4:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{fid}", t1, hard=hard_out))
    c.sfx("write", t0, -4); c.sfx("swoosh", t_flip, -1); c.sfx("hit", t_flip + 0.4, -3)


def chips(c, layer, items, t1, y=1260, gap=22, hard_out=True):
    """Pastilles blanches (icône + mot) qui « pop » l'une après l'autre sur une ligne : items = [(t, icône, « texte »)]."""
    cid = c.uid("cp"); html = f'<div class="chips" id="{cid}" style="top:{y - 40:.0f}px">'; ops = ""
    for k, (tk, ic, txt) in enumerate(items):
        html += f'<span class="chp" id="{cid}k{k}">{svg(ic, 40, color="#0b0b0b", sw=2.4)}<span>{txt}</span></span>'
        ops += pop_in(f"#{cid}k{k}", tk); c.sfx("pop", tk, -2 - k * 0.5)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{cid}", t1, hard=hard_out))


def seal_badge(c, layer, t0, t1, text="SIGNÉ", sub="1er chantier", cx=540, cy=990, size=250, hard_out=True, fs=None):
    """Sceau rond (pas un tampon rectangulaire) : couronne en pointillés qui tourne, coche au centre, « SIGNÉ » — il tombe et rebondit."""
    sid = c.uid("sl")
    html = (f'<div class="seal" id="{sid}" style="left:{cx - size / 2:.0f}px;top:{cy - size / 2:.0f}px;width:{size}px;height:{size}px">'
            f'<div class="slr" id="{sid}r"></div><div class="sli">{svg("check", int(size * .3), color="#0b0b0b", sw=3.4)}'
            f'<b{f' style="font-size:{fs}px"' if fs else ""}>{text}</b><i>{sub}</i></div></div>')   # fs : mot long (« STANDARD », pub 15)
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,scale:2.2,rotation:-25}},{{opacity:1,scale:1,rotation:-8,duration:0.2,ease:"power4.in"}},{t0 - 0.2:.3f});'
           f'tl.fromTo("#{sid}r",{{rotation:0}},{{rotation:200,duration:{max(0.5, t1 - t0):.2f},ease:"none"}},{t0:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))
    shake(c, t0, 12); c.sfx("stamp", t0, -1); c.sfx("check", t0 + 0.12, -3)


def repeat_row(c, card, t0, step, t1, n=4, y=1080, size=150, gap=40):
    """La même méthode, entreprise après entreprise : n immeubles s'allument l'un après l'autre et reçoivent chacun le même
       engrenage (la méthode) qui vient s'y poser, puis une coche."""
    rid = c.uid("rr"); tot = n * size + (n - 1) * gap; x0 = 540 - tot / 2; html = f'<div class="rrow" id="{rid}">'; ops = ""
    for k in range(n):
        kid = f"{rid}k{k}"; x = x0 + k * (size + gap); tk = t0 + k * step
        html += (f'<div class="rrb" id="{kid}" style="left:{x:.0f}px;top:{y - size / 2:.0f}px;width:{size}px;height:{size}px">{svg("building", int(size * .58), sw=1.8)}</div>'
                 f'<div class="rrg" id="{kid}g" style="left:{x + size / 2 - 34:.0f}px;top:{y - size / 2 - 92:.0f}px">{svg("gear", 68, color="#0b0b0b", sw=2)}</div>'
                 f'<div class="chk" id="{kid}c" style="left:{x + size - 30:.0f}px;top:{y + size / 2 - 34:.0f}px;width:50px;height:50px">{svg("check", 30, color="#0b0b0b", sw=3.6)}</div>')
        ops += (pop_in(f"#{kid}", tk) +
                f'tl.fromTo("#{kid}g",{{opacity:0,y:-60,rotation:-120}},{{opacity:1,y:0,rotation:0,duration:0.3,ease:"back.out(2)"}},{tk + 0.12:.3f});'
                f'tl.fromTo("#{kid}c",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{tk + 0.38:.3f});')
        c.sfx("pop", tk, -2 - 0.4 * k); c.sfx("tick", tk + 0.38, -1)
    card.add(html + "</div>", ops + fade_out(f"#{rid}", t1, hard=True))
    c.sfx("check", t0 + (n - 1) * step + 0.38, 0)


# ════════════════════════════ motion design v8 (pub 14 : vlog « chantier de Benjamin ») ════════════════════════════
ICONS.update({
    "eyeoff": "M3 3l18 18 M10.6 6.1A10 10 0 0 1 12 6c5.5 0 9 6 9 6a17 17 0 0 1-3.2 3.9 M6.6 6.6A17 17 0 0 0 3 12s3.5 6 9 6a9 9 0 0 0 4.4-1.1 M9.9 9.9a3 3 0 0 0 4.2 4.2",
    "mail":   "M4 6h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z M3.5 7l8.5 6 8.5-6",
    "tag":    "M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z M7.5 7.5h.01",
    "rocket": "M5 15c-1.5 1.5-2 5-2 5s3.5-.5 5-2 M14 4c3-1 6-1 6-1s0 3-1 6l-7 7-5-5z M9 11l-4 1 2-4h4 M13 15l-1 4 4-2v-4",
})


def chat_thread(c, layer, msgs, t1, y=930, w=720, hard_out=True):
    """Ce que disent les sceptiques, façon messagerie : des bulles grises arrivent l'une sous l'autre (« La pub, ça marche pas »),
       chacune barrée d'une croix rouge à son instant. msgs = [(t_arrivée, « texte », t_croix ou None)]"""
    tid = c.uid("ch"); x = 540 - w / 2; html = f'<div class="chat" id="{tid}" style="left:{x:.0f}px;top:{y:.0f}px;width:{w}px">'; ops = ""
    for k, (ta, txt, tx) in enumerate(msgs):
        mid = f"{tid}m{k}"
        html += (f'<div class="chm" id="{mid}"><div class="cha">{svg("person", 34, color="#fff", sw=2.2)}</div><div class="chb"><i>Entrepreneur du bâtiment</i>{txt}</div>'
                 + (f'<div class="chx" id="{mid}x">{svg("arrow", 10)}</div>' if tx else "") + '</div>')
        ops += f'tl.fromTo("#{mid}",{{opacity:0,y:30,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.24,ease:"back.out(1.8)"}},{ta:.3f});'
        c.sfx("notif", ta, -2)
        if tx:
            ops += (f'tl.fromTo("#{mid}x",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:0.14,ease:"power3.in"}},{tx:.3f});'
                    f'tl.to("#{mid} .chb",{{opacity:0.55,duration:0.15}},{tx + 0.05:.3f});')
            c.sfx("slash", tx, -2)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{tid}", t1, hard=hard_out))


def snapshot_frame(c, layer, t0, t1, label="Ce genre de chantier", hard_out=True):
    """Déclencheur photo : un cadre blanc arrondi se resserre sur toute l'image (flash + obturateur), étiquette en haut à gauche."""
    sid = c.uid("sn")
    html = (f'<div class="snap" id="{sid}"><div class="snb"></div>'
            f'<div class="snl" id="{sid}l"><span>{svg("check", 34, color="#0b0b0b", sw=3.2)}<span>{label}</span></span></div></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:0.2,ease:"power3.out"}},{t0:.3f});'
           f'tl.fromTo("#{sid}l",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.22,ease:"power2.out"}},{t0 + 0.15:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))
    c.flash(t0, 0.4, 0.22); c.sfx("shutter", t0, 0); c.sfx("pop", t0 + 0.15, -2)


def lower_third(c, layer, t0, t1, title, sub, icon_name="helmet", y=1420, hard_out=True, sub_t=None):
    """Bandeau d'émission en bas de l'image (« CHANTIER DE BENJAMIN — l'un de nos partenaires ») : la barre glisse, le texte suit."""
    lid = c.uid("lt")
    html = (f'<div class="lth" id="{lid}" style="top:{y:.0f}px"><div class="ltb" id="{lid}b"><span class="lti">{svg(icon_name, 46, color="#0b0b0b", sw=2.4)}</span>'
            f'<span class="ltt"><b>{title}</b><i id="{lid}s">{sub}</i></span></div></div>')
    ops = (f'tl.fromTo("#{lid}b",{{opacity:0,x:-420}},{{opacity:1,x:0,duration:0.32,ease:"power3.out"}},{t0:.3f});'
           f'tl.fromTo("#{lid}s",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{(sub_t or t0 + 0.3):.3f});')
    _put(c, layer, html, ops + (fade_out(f"#{lid}", t1, hard=True) if hard_out else f'tl.to("#{lid}b",{{opacity:0,x:-300,duration:0.2,ease:"power2.in"}},{t1 - 0.2:.3f});'))
    c.sfx("swoosh", t0, -1); c.sfx("pop", (sub_t or t0 + 0.3), -3)


def anon_card(c, layer, t0, t_blur, t1, name="Benjamin", line="Préfère rester discret", cx=540, cy=990, hard_out=True):
    """Fiche client anonyme : avatar silhouette qui se floute à t_blur, œil barré, nom et « préfère rester discret »."""
    aid = c.uid("an")
    html = (f'<div class="anon" id="{aid}" style="left:{cx - 300:.0f}px;top:{cy - 100:.0f}px"><div class="ana" id="{aid}a">{svg("person", 92, color="#0b0b0b", sw=1.8)}</div>'
            f'<div class="ant"><b>{name}</b><i>{line}</i></div><div class="ane" id="{aid}e">{svg("eyeoff", 40, color="#fff", sw=2.4)}</div></div>')
    ops = (f'tl.fromTo("#{aid}",{{opacity:0,y:40,scale:0.85,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.7)"}},{t0:.3f});'
           f'tl.to("#{aid}a",{{filter:"blur(9px)",duration:0.3}},{t_blur:.3f});'
           f'tl.fromTo("#{aid}e",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(3)"}},{t_blur:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{aid}", t1, hard=hard_out))
    c.sfx("pop", t0, -1); c.sfx("swoosh", t_blur, -3); c.sfx("tick", t_blur + 0.1, -1)


def invitation(c, layer, t0, t_open, t1, text="Invitation", sub="visite du chantier", cx=540, cy=990, hard_out=True):
    """Une enveloppe arrive, s'ouvre à t_open et laisse sortir le carton « Invitation — visite du chantier »."""
    iid = c.uid("iv")
    html = (f'<div class="invi" id="{iid}" style="left:{cx - 170:.0f}px;top:{cy - 90:.0f}px">'
            f'<div class="ivc" id="{iid}c"><b>{text}</b><i>{sub}</i></div><div class="ive">{svg("mail", 150, color="#0b0b0b", sw=1.4)}</div></div>')
    ops = (f'tl.fromTo("#{iid}",{{opacity:0,y:80,rotation:-10}},{{opacity:1,y:0,rotation:-3,duration:0.32,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{iid}c",{{y:60,opacity:0}},{{y:-140,opacity:1,duration:0.34,ease:"back.out(1.6)"}},{t_open:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{iid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -2); c.sfx("pop", t_open, -1); c.sfx("sparkle", t_open + 0.2, -3)


def price_tag(c, layer, t0, dur, t1, value, sub="1er rendez-vous", suffix=" €", cx=540, cy=980, hard_out=True):
    """Étiquette de prix qui tombe et se balance au bout de sa ficelle ; le prix défile jusqu'à la valeur (le coût d'un rendez-vous)."""
    pid = c.uid("pr")
    html = (f'<div class="ptag" id="{pid}" style="left:{cx - 170:.0f}px;top:{cy - 190:.0f}px"><div class="ptf"></div>'
            f'<div class="ptc"><i class="pth"></i><b id="{pid}v">0{suffix}</b><span>{sub}</span></div></div>')
    ops = (f'tl.fromTo("#{pid}",{{opacity:0,y:-260,rotation:18}},{{opacity:1,y:0,rotation:-6,duration:0.45,ease:"bounce.out"}},{t0:.3f});'
           f'tl.to("#{pid}",{{rotation:4,duration:0.5,yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.5))},ease:"sine.inOut"}},{t0 + 0.45:.3f});'
           f'var _p{pid}={{v:0}};tl.fromTo(_p{pid},{{v:0}},{{v:{value},duration:{dur:.2f},ease:"power2.out",onUpdate:function(){{'
           f'document.getElementById("{pid}v").textContent=Math.round(this.targets()[0].v)+"{suffix}"}}}},{t0 + 0.1:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{pid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -2); c.sfx("hit", t0 + 0.3, -2)
    for k in range(6): c.sfx("tick", t0 + 0.1 + dur * (k / 6) ** 1.4, -k * 0.5)


def redacted_doc(c, layer, t0, t1, title="NOTRE SYSTÈME", cx=540, cy=990, w=330, reveal=None, hard_out=True):
    """Dossier confidentiel : une fiche dont les lignes sont caviardées (barres noires) et un cadenas ; reveal = t : les barres
       glissent et laissent voir un grand « ? » (« découvrir quel système… »)."""
    did = c.uid("rd"); h = w * 1.38
    html = (f'<div class="redo" id="{did}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px">'
            f'<div class="rdt">{title}</div><div class="rdq" id="{did}q">?</div>'
            + "".join(f'<div class="rdl" id="{did}l{k}" style="width:{v}%"></div>' for k, v in enumerate((88, 72, 94, 64, 80)))
            + f'<div class="rdk" id="{did}k">{svg("lock", 44, color="#fff", sw=2.6)}</div><div class="rds">CONFIDENTIEL</div></div>')
    ops = (f'tl.fromTo("#{did}",{{opacity:0,y:60,rotation:6,filter:"blur(10px)"}},{{opacity:1,y:0,rotation:2,filter:"blur(0px)",duration:0.32,ease:"back.out(1.6)"}},{t0:.3f});'
           + "".join(f'tl.fromTo("#{did}l{k}",{{scaleX:0}},{{scaleX:1,duration:0.18,ease:"power2.out"}},{t0 + 0.2 + 0.07 * k:.3f});' for k in range(5)))
    c.sfx("swoosh", t0, -2); c.sfx("write", t0 + 0.2, -3)
    if reveal:
        ops += ("".join(f'tl.to("#{did}l{k}",{{x:{(-1) ** k * 420},opacity:0,duration:0.25,ease:"power2.in"}},{reveal + 0.04 * k:.3f});' for k in range(5))
                + f'tl.to("#{did}k",{{opacity:0,scale:0,duration:0.15}},{reveal:.3f});'
                + f'tl.fromTo("#{did}q",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.5)"}},{reveal + 0.25:.3f});')
        c.sfx("whoosh", reveal, -3); c.sfx("sparkle", reveal + 0.25, -1)
    _put(c, layer, html, ops + fade_out(f"#{did}", t1, hard=hard_out))


def day_timeline(c, card, t0, t_run, t_end, t1, days=7, y=930, w=860, start_label="Lancement", end_label="1re visite"):
    """Chronologie jour par jour : J0 « lancement des campagnes » (fusée) -> un repère avance case après case -> à t_end, épingle
       « 1re visite sur le terrain » avant J7 ; une accolade « moins d'une semaine » couvre l'intervalle."""
    tid = c.uid("dt"); x0 = 540 - w / 2; step = w / days; html = f'<div class="dtl" id="{tid}"><div class="dtx" style="left:{x0:.0f}px;top:{y:.0f}px;width:{w}px"></div>'; ops = ""
    for k in range(days + 1):
        html += f'<div class="dtk" style="left:{x0 + k * step - 2:.0f}px;top:{y - 14:.0f}px"></div><div class="dtn" style="left:{x0 + k * step - 40:.0f}px;top:{y + 26:.0f}px">J{k}</div>'
    xe = x0 + step * (days - 2.4)
    html += (f'<div class="dts" id="{tid}s" style="left:{x0 - 60:.0f}px;top:{y - 190:.0f}px">{svg("rocket", 64, color="#0b0b0b", sw=2)}<span>{start_label}</span></div>'
             f'<div class="dtm" id="{tid}m" style="left:{x0 - 16:.0f}px;top:{y - 16:.0f}px"></div>'
             f'<div class="dte" id="{tid}e" style="left:{xe - 120:.0f}px;top:{y - 220:.0f}px">{svg("pin", 54, color="#0b0b0b", sw=2.2)}<span>{end_label}</span></div>'
             f'<div class="dtb" id="{tid}b" style="left:{x0:.0f}px;top:{y + 86:.0f}px;width:{xe - x0:.0f}px"><span>moins d’une semaine</span></div>')
    ops = (f'tl.fromTo("#{tid}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.28,ease:"power2.out"}},{t0:.3f});'
           f'tl.fromTo("#{tid}s",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{t0 + 0.1:.3f});'
           f'tl.fromTo("#{tid}m",{{x:0}},{{x:{xe - x0:.0f},duration:{max(0.4, t_end - t_run - 0.1):.2f},ease:"power1.inOut"}},{t_run:.3f});'
           f'tl.fromTo("#{tid}b",{{opacity:0,scaleX:0}},{{opacity:1,scaleX:1,duration:0.3,ease:"power2.out"}},{t_end - 0.6:.3f});'
           f'tl.fromTo("#{tid}e",{{opacity:0,y:-80}},{{opacity:1,y:0,duration:0.4,ease:"bounce.out"}},{t_end:.3f});')
    card.add(html + "</div>", ops + fade_out(f"#{tid}", t1, hard=True))
    c.sfx("swoosh", t0 + 0.1, -2)
    for k in range(days): c.sfx("tick", t_run + (t_end - t_run) * k / days, -2)
    c.sfx("ping", t_end + 0.2, 0); c.sfx("check", t_end + 0.35, -2)


def multiplier(c, layer, t0, step, t1, n=4, label="plusieurs fois par mois", cx=540, cy=1000, size=150, hard_out=True, count=None):
    """Le chantier qui se répète : une tuile maison, puis ses copies qui se déploient en éventail, compteur « ×n », pastille."""
    mid = c.uid("mu"); html = f'<div class="mult" id="{mid}">'; ops = ""
    for k in range(n):
        kid = f"{mid}k{k}"; dx = (k - (n - 1) / 2) * (size * 0.72); rot = (k - (n - 1) / 2) * 7
        html += f'<div class="mut" id="{kid}" style="left:{cx - size / 2:.0f}px;top:{cy - size / 2:.0f}px;width:{size}px;height:{size}px">{svg("house", int(size * .55), color="#0b0b0b", sw=1.8)}</div>'
        tk = t0 + k * step
        ops += (f'tl.fromTo("#{kid}",{{opacity:0,x:0,rotation:0,scale:0.6}},{{opacity:1,x:{dx:.0f},rotation:{rot:.0f},scale:1,duration:0.3,ease:"back.out(1.8)"}},{tk:.3f});')
        c.sfx("pop", tk, -2 - 0.4 * k)
    # count = texte du compteur (ex. « ×4 ») : seulement si le chiffre a été DIT — sinon rien (pas de nombre inventé)
    html += ((f'<div class="mun" id="{mid}n" style="left:{cx + n * size * 0.36 + 10:.0f}px;top:{cy - size / 2 - 50:.0f}px">{count}</div>' if count else "")
             + f'<div class="sfoot" style="top:{cy + size / 2 + 24:.0f}px"><span class="sfp" id="{mid}p">{svg("calendar", 44, sw=2.4)}<span>{label}</span></span></div>')
    te = t0 + n * step
    ops += ((f'tl.fromTo("#{mid}n",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.2,ease:"power3.in"}},{te:.3f});' if count else "") +
            f'tl.fromTo("#{mid}p",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},{te + 0.1:.3f});')
    _put(c, layer, html + "</div>", ops + fade_out(f"#{mid}", t1, hard=hard_out))
    c.sfx("hit", te, -2); c.sfx("check", te + 0.1, -2)


def lead_form(c, t0, t_type, t_send, t1, y=1030, w=600, fields=(("Nom", "Votre nom"), ("Téléphone", "06 •• •• •• ••"), ("Entreprise", "Votre entreprise")),
              button="ENVOYER", out=None):
    """Fin « Remplissez le formulaire ci-dessous » : un formulaire de pub (blanc) arrive, les champs se remplissent l'un après
       l'autre, le curseur clique sur « Envoyer », des chevrons pointent vers le bas. Reste jusqu'à la dernière image, sauf si
       `out` est donné (06/11, pubs 15+ : il s'efface alors à `out` pour laisser la place à l'appel entrant)."""
    if out: t1 = out
    fid = c.uid("lf"); cur = c.uid("cu"); x = 540 - w / 2
    html = f'<div class="lfrm" id="{fid}" style="left:{x:.0f}px;top:{y - 230:.0f}px;width:{w}px"><div class="lfh">{svg("doc", 34, color="#0b0b0b", sw=2.2)}<span>Formulaire</span></div>'
    for k, (lab, val) in enumerate(fields):
        html += f'<div class="lff"><i>{lab}</i><div class="lfv"><span id="{fid}v{k}">{val}</span></div></div>'
    html += (f'<div class="lfb" id="{fid}b">{button}</div></div>'
             f'<svg class="cursor" id="{cur}" viewBox="0 0 24 24" style="left:{x + w - 150:.0f}px;top:{y + 190:.0f}px">'
             f'<path d="M5 2.5 19 12.2l-6.3 1.3 3.7 7.1-2.7 1.4-3.6-7.2L5 19.2z" fill="#fff" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/></svg>')
    ops = f'tl.fromTo("#{fid}",{{opacity:0,y:60,scale:0.9,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.6)"}},{t0:.3f});'
    D = (t_send - 0.3 - t_type) / len(fields)
    for k in range(len(fields)):
        tk = t_type + k * D
        ops += f'tl.fromTo("#{fid}v{k}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{max(0.2, D - 0.08):.2f},ease:"steps(12)"}},{tk:.3f});'
        for j in range(4): c.sfx("tick", tk + j * D / 5, -6)
    ops += (f'tl.fromTo("#{cur}",{{opacity:0,x:160,y:200}},{{opacity:1,x:0,y:0,duration:0.32,ease:"power2.out"}},{t_send - 0.34:.3f});'
            f'tl.to("#{cur}",{{scale:0.82,duration:0.07,yoyo:true,repeat:1}},{t_send:.3f});'
            f'tl.to("#{fid}b",{{scale:0.93,duration:0.08,yoyo:true,repeat:1}},{t_send:.3f});'
            f'tl.to("#{fid}b",{{backgroundColor:"#34C759",duration:0.12}},{t_send + 0.08:.3f});')
    for k in range(3):
        ch = c.uid("ch")
        html += f'<div class="chev" id="{ch}" style="top:{y + 300 + k * 44}px"><svg viewBox="0 0 150 52"><polyline points="8,8 75,44 142,8"/></svg></div>'
        ops += (f'tl.fromTo("#{ch}",{{opacity:0,y:-26}},{{opacity:{1 - 0.22 * (2 - k)},y:0,duration:0.22,ease:"power2.out"}},{t0 + 0.2 + 0.07 * k:.3f});'
                f'tl.to("#{ch}",{{y:16,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.3))}}},{t0 + 0.44 + 0.07 * k:.3f});')
        if out: ops += fade_out(f"#{ch}", out)
    if out: ops += fade_out(f"#{fid}", out, d=0.16) + fade_out(f"#{cur}", out)
    c.add(html, ops)
    c.sfx("swoosh", t0, 0); c.sfx("pop", t0 + 0.02, 0); c.sfx("click", t_send, 0); c.sfx("check", t_send + 0.1, -2)


# ───────────────────────── motion design v9 (pubs 15 à 17, tournage du 06/11 au bureau) ─────────────────────────
ICONS.update({
    "shield":    "M12 3 4.5 6v5.5c0 4.8 3.2 8.2 7.5 9.5 4.3-1.3 7.5-4.7 7.5-9.5V6z M8.6 12.2l2.4 2.4 4.5-4.6",
    "moon":      "M20 14.6A8.2 8.2 0 1 1 9.4 4a6.6 6.6 0 0 0 10.6 10.6z",
    "phoneup":   "M5 4h3.2l1.6 4-2 1.3a10.5 10.5 0 0 0 6.9 6.9l1.3-2 4 1.6V19a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 3 6.2 2 2 0 0 1 5 4z",
    "target":    "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18z M12 16.5a4.5 4.5 0 1 0 0-9 4.5 4.5 0 0 0 0 9z M12 12.6a.6.6 0 1 0 0-1.2.6.6 0 0 0 0 1.2z",
    "sign":      "M4 9h16v10H4z M8 9l4-5 4 5",
    "users":     "M9 11a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7z M2.5 20v-1a5 5 0 0 1 5-5h3a5 5 0 0 1 5 5v1 M16 4.3a3.5 3.5 0 0 1 0 6.4 M18 14.2a5 5 0 0 1 3.5 4.8v1",
})


def rolling_number(c, layer, t0, dur, t1, text="342 000 €", y=980, size=150, sub=None, sub_t=None, hard_out=True):
    """Compteur à rouleaux : chaque chiffre défile dans sa fenêtre (0 → 9 → son chiffre), en cascade de gauche à droite ; impact à
       l'arrivée du dernier. `sub` = petite ligne dessous (ex. « de projets apportés »)."""
    rid = c.uid("rn"); lh = size * 1.12
    html = f'<div class="roll" id="{rid}" style="top:{y - lh / 2:.0f}px;font-size:{size}px">'
    ops = f'tl.fromTo("#{rid}",{{opacity:0,scale:0.82,filter:"blur(8px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.22,ease:"back.out(2)"}},{t0:.3f});'
    nd = sum(ch.isdigit() for ch in text); k = 0
    for j, ch in enumerate(text):
        if ch.isdigit():
            turns = 10 + int(ch); dd = dur * (0.55 + 0.45 * k / max(1, nd - 1)); k += 1
            html += f'<span class="rd"><span class="rds" id="{rid}d{j}">' + "".join(f"<span>{n % 10}</span>" for n in range(turns + 1)) + "</span></span>"
            ops += f'tl.fromTo("#{rid}d{j}",{{y:0}},{{y:{-turns * lh:.1f},duration:{dd:.2f},ease:"power3.out"}},{t0:.3f});'
        elif ch == " ": html += '<span class="rsp"></span>'
        else: html += f'<span class="rch">{ch}</span>'
    html += "</div>"
    if sub:
        html += f'<div class="rsub" id="{rid}s" style="top:{y + lh / 2 + 6:.0f}px">{sub}</div>'
        ops += f'tl.fromTo("#{rid}s",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{(sub_t or t0 + dur):.3f});' + fade_out(f"#{rid}s", t1, hard=hard_out)
    _put(c, layer, html, ops + fade_out(f"#{rid}", t1, hard=hard_out))
    for q in range(9): c.sfx("tick", t0 + dur * (q / 9) ** 1.3, -q * 0.5)
    c.sfx("impact", t0 + dur, -3); c.sfx("money", t0 + dur + 0.02, -4)


def open_sign(c, layer, t0, t_flip, t1, cx=540, cy=930, w=440, h=190, front="FERMÉ", back="OUVERT", hard_out=True):
    """Pancarte de porte suspendue à sa ficelle : elle tombe en se balançant, puis se retourne de FERMÉ (rouge) à OUVERT (vert)."""
    sid = c.uid("os"); reps = max(1, int((t1 - t_flip - 0.3) / 0.45))
    html = (f'<div class="osign" id="{sid}" style="left:{cx - w / 2:.0f}px;top:{cy - h / 2 - 120:.0f}px;width:{w}px;height:{h + 120}px">'
            f'<svg class="osv" viewBox="0 0 {w} 120"><polyline points="{w * .2:.0f},120 {w / 2:.0f},12 {w * .8:.0f},120"/>'
            f'<circle cx="{w / 2:.0f}" cy="12" r="9"/></svg>'
            f'<div class="osc" id="{sid}c" style="height:{h}px"><div class="osf"><i></i>{front}</div><div class="osb"><i></i>{back}</div></div></div>')
    ops = (f'tl.fromTo("#{sid}",{{opacity:0,y:-320,rotation:16}},{{opacity:1,y:0,rotation:0,duration:0.55,ease:"bounce.out"}},{t0:.3f});'
           f'tl.fromTo("#{sid}c",{{rotationY:0}},{{rotationY:180,duration:0.5,ease:"back.inOut(1.5)"}},{t_flip - 0.22:.3f});'
           f'tl.to("#{sid}",{{rotation:3,duration:0.45,yoyo:true,repeat:{reps},ease:"sine.inOut"}},{t_flip + 0.3:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{sid}", t1, hard=hard_out))
    c.sfx("swoosh", t0, -2); c.sfx("hit", t0 + 0.42, -3); c.sfx("whoosh", t_flip - 0.2, -3); c.sfx("check", t_flip + 0.2, -1)


def criteria(c, layer, rows, t1, title="CONDITIONS", t_title=None, x=95, y=560, w=890, row_h=165, hard_out=True):
    """Liste de critères (carte blanche) : chaque ligne glisse à son temps, sa case se coche en vert ensuite.
       rows = [(t_ligne, t_coche, « texte », icône)]."""
    cid = c.uid("cr"); t_title = t_title if t_title is not None else rows[0][0] - 0.1
    html = (f'<div class="crit" id="{cid}" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<div class="crh" id="{cid}h">{svg("warning", 40, color="#0b0b0b", sw=2.4)}<span>{title}</span></div>')
    ops = f'tl.fromTo("#{cid}h",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.25,ease:"back.out(2)"}},{t_title:.3f});'
    for k, (tr, tc, txt, ic) in enumerate(rows):
        rid = f"{cid}r{k}"
        html += (f'<div class="crr" id="{rid}" style="height:{row_h - 22}px"><span class="crb" id="{rid}b">'
                 f'<svg viewBox="0 0 24 24" width="64" height="64"><path id="{rid}p" d="M5 12.5l4.5 4.5L19 7.5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></span>'
                 f'<span class="cri">{svg(ic, 46, color="#0b0b0b", sw=2.2)}</span><span class="crt">{txt}</span></div>')
        ops += (f'tl.fromTo("#{rid}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:0.3,ease:"power3.out"}},{tr:.3f});'
                f'tl.to("#{rid}b",{{backgroundColor:"#34C759",borderColor:"#34C759",duration:0.12}},{tc:.3f});'
                f'tl.to("#{rid}p",{{strokeDashoffset:0,duration:0.25,ease:"power2.out"}},{tc:.3f});')
        c.sfx("swoosh", tr, -4); c.sfx("check", tc, -1)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{cid}", t1, hard=hard_out))


def incoming_call(c, t0, t1, name="Rayan", sub="Signé BTP", status="appel entrant…", y=300, w=920, logo="assets/signe-white.png"):
    """« Je vous appellerai personnellement » : bandeau d'appel entrant (sombre, façon téléphone) qui descend du haut de l'image —
       logo Signé dans un rond entouré d'ondes qui pulsent, « Rayan · Signé BTP », « appel entrant… » qui clignote doucement,
       boutons refuser / accepter (le vert pulse). Compact (≈150 px) : le visage reste visible. Reste jusqu'à t1."""
    qid = c.uid("ca"); n_p = max(1, int((t1 - t0 - 0.4) / 0.9))
    html = (f'<div class="call" id="{qid}" style="left:{540 - w / 2:.0f}px;top:{y:.0f}px;width:{w}px">'
            f'<div class="cav"><i id="{qid}w1"></i><i id="{qid}w2"></i><span style="background-image:url({logo})"></span></div>'
            f'<div class="ctx"><b>{name} <em>· {sub}</em></b><small id="{qid}s">{status}</small></div>'
            f'<div class="cbt"><span class="cno">{svg("phoneup", 32, color="#fff", sw=2.2)}</span>'
            f'<span class="cyes" id="{qid}y">{svg("phoneup", 32, color="#fff", sw=2.2)}</span></div></div>')
    ops = (f'tl.fromTo("#{qid}",{{opacity:0,y:-90,scale:0.94}},{{opacity:1,y:0,scale:1,duration:0.35,ease:"back.out(1.6)"}},{t0:.3f});'
           f'tl.fromTo("#{qid}w1",{{scale:1,opacity:0.7}},{{scale:1.7,opacity:0,duration:0.9,repeat:{n_p},ease:"power1.out",immediateRender:false}},{t0 + 0.3:.3f});'
           f'tl.fromTo("#{qid}w2",{{scale:1,opacity:0.7}},{{scale:1.7,opacity:0,duration:0.9,repeat:{max(1, n_p - 1)},ease:"power1.out",immediateRender:false}},{t0 + 0.75:.3f});'
           f'tl.to("#{qid}y",{{scale:1.12,duration:0.3,yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.3))},ease:"sine.inOut"}},{t0 + 0.4:.3f});'
           f'tl.fromTo("#{qid}s",{{opacity:0.35}},{{opacity:1,duration:0.45,yoyo:true,repeat:{max(1, int((t1 - t0 - 0.5) / 0.45))},ease:"sine.inOut",immediateRender:false}},{t0 + 0.35:.3f});')
    c.add(html, ops)
    c.sfx("swoosh", t0, -2); c.sfx("ping", t0 + 0.1, -2); c.sfx("notif", t0 + 1.0, -4)


def client_card(c, layer, t0, t1, name, role, place=None, t_place=None, letter=None, cx=540, cy=930, hard_out=True):
    """Fiche client : avatar rond (initiale), nom, métier ; l'étiquette du lieu (épingle) arrive ensuite."""
    cid = c.uid("cc"); letter = letter or name[0]
    html = (f'<div class="ccard" id="{cid}" style="left:{cx - 320:.0f}px;top:{cy - 105:.0f}px"><div class="cca">{letter}</div>'
            f'<div class="cct"><b>{name}</b><i>{role}</i></div></div>')
    ops = f'tl.fromTo("#{cid}",{{opacity:0,y:40,scale:0.86,filter:"blur(10px)"}},{{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:0.3,ease:"back.out(1.7)"}},{t0:.3f});'
    if place:
        html += f'<div class="ccp" id="{cid}p" style="left:{cx - 320:.0f}px;top:{cy + 120:.0f}px;width:640px"><span>{svg("pin", 38, color="#0b0b0b", sw=2.4)}{place}</span></div>'
        ops += pop_in(f"#{cid}p", t_place or t0 + 0.6) + fade_out(f"#{cid}p", t1, hard=hard_out)
        c.sfx("ping", t_place or t0 + 0.6, -3)
    _put(c, layer, html, ops + fade_out(f"#{cid}", t1, hard=hard_out))
    c.sfx("pop", t0, -1); c.sfx("swoosh", t0 + 0.05, -4)


def quote_tag(c, layer, t0, t1, author, sub=None, y=330, hard_out=True):
    """Témoignage en citation : grand guillemet qui tombe + étiquette de l'auteur (« BENJAMIN · CLIENT ») au-dessus de la tête."""
    qid = c.uid("qt")
    html = (f'<div class="qtag" id="{qid}" style="top:{y - 60:.0f}px"><span class="qgl" id="{qid}g">“</span>'
            f'<span class="qau" id="{qid}a"><b>{author}</b>{f"<i>{sub}</i>" if sub else ""}</span></div>')
    ops = (f'tl.fromTo("#{qid}",{{opacity:0}},{{opacity:1,duration:0.01}},{t0:.3f});'
           f'tl.fromTo("#{qid}g",{{opacity:0,y:-90,scale:1.8}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"power4.in"}},{t0:.3f});'
           f'tl.fromTo("#{qid}a",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:0.28,ease:"power3.out"}},{t0 + 0.22:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{qid}", t1, hard=hard_out))
    c.sfx("hit", t0 + 0.28, -3); c.sfx("swoosh", t0 + 0.22, -4)


def meters_down(c, layer, items, t1, y=880, w=560, hard_out=True):
    """Jauges qui se vident : chaque ligne (étiquette + barre rouge pleine) arrive à son temps puis la barre tombe à 18 % (verte)
       avec une flèche vers le bas. items = [(t, « ANXIÉTÉ »)]."""
    mid = c.uid("md"); html = f'<div class="mdown" id="{mid}" style="left:{540 - w / 2:.0f}px;top:{y:.0f}px;width:{w}px">'; ops = ""
    for k, (tk, lab) in enumerate(items):
        rid = f"{mid}r{k}"
        html += (f'<div class="mdr" id="{rid}"><span class="mdl">{lab}</span><span class="mdt"><span class="mdf" id="{rid}f"></span></span>'
                 f'<span class="mda" id="{rid}a">{svg("arrow", 38, color="#34C759", sw=3)}</span></div>')
        ops += (f'tl.fromTo("#{rid}",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.22,ease:"back.out(2)"}},{tk - 0.12:.3f});'
                f'tl.fromTo("#{rid}f",{{scaleX:1,backgroundColor:"#FF3B3B"}},{{scaleX:0.18,backgroundColor:"#34C759",duration:0.6,ease:"power3.inOut",immediateRender:false}},{tk + 0.12:.3f});'
                f'tl.fromTo("#{rid}a",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.2,ease:"back.out(2)"}},{tk + 0.5:.3f});')
        c.sfx("pop", tk - 0.12, -2); c.sfx("whoosh", tk + 0.15, -6)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{mid}", t1, hard=hard_out))


def iceberg(c, card, t0, t_dive, t1, tip="Des prospects", deep=(), y_water=1010, dive=330):
    """« Le service était bien plus profond » : la pointe d'un iceberg (ce qu'on croit vendre) dépasse de l'eau, puis la caméra
       plonge et révèle la masse immergée, avec ce qu'on apporte vraiment. deep = [(t, « MOINS DE STRESS »)]."""
    iid = c.uid("ib"); W = 1080
    body = (f'<svg class="ibs" viewBox="0 0 {W} 1500" style="top:{y_water - 160:.0f}px;height:1500px">'
            f'<polygon class="ibt" points="470,160 520,40 560,95 600,20 650,160"/>'
            f'<polygon class="ibb" id="{iid}b" points="470,160 650,160 760,330 820,560 770,820 600,1000 420,960 300,760 260,520 330,300"/>'
            f'<rect class="ibw" x="0" y="160" width="{W}" height="1340"/><line class="ibl" x1="0" y1="160" x2="{W}" y2="160"/></svg>')
    html = (f'<div class="iceb" id="{iid}">{body}<div class="ibtip" id="{iid}t" style="top:{y_water - 250:.0f}px"><span>{tip}</span></div>')
    ops = (f'tl.fromTo("#{iid}",{{opacity:0,y:120}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},{t0:.3f});'
           f'tl.fromTo("#{iid}t",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.25,ease:"back.out(2)"}},{t0 + 0.25:.3f});'
           f'tl.to("#{iid}",{{y:{-dive},duration:0.7,ease:"power3.inOut"}},{t_dive:.3f});')
    for k, (tk, lab) in enumerate(deep):
        yk = y_water + 120 + k * 150
        html += f'<div class="ibd" id="{iid}d{k}" style="top:{yk:.0f}px"><span>{svg("check", 36, color="#0b0b0b", sw=3)}{lab}</span></div>'
        ops += pop_in(f"#{iid}d{k}", tk); c.sfx("pop", tk, -2 - 0.5 * k)
    card.add(html + "</div>", ops)
    c.sfx("whoosh", t_dive, -2); c.sfx("bass", t_dive + 0.1, -5)


def target_hit(c, layer, t0, t_hit, t1, label="Vos objectifs", cx=540, cy=900, r=150, hard_out=True):
    """Cible (anneaux blancs et rouges) qui apparaît, puis une flèche part de la droite et se plante au centre à t_hit ; étiquette dessous."""
    gid = c.uid("tg")
    rings = "".join(f'<circle cx="{r}" cy="{r}" r="{r * f:.0f}" class="{cl}"/>' for f, cl in ((1, "tgw"), (.72, "tgr"), (.46, "tgw"), (.2, "tgr")))
    html = (f'<div class="targ" id="{gid}" style="left:{cx - r:.0f}px;top:{cy - r:.0f}px;width:{2 * r}px;height:{2 * r}px">'
            f'<svg viewBox="0 0 {2 * r} {2 * r}">{rings}</svg>'
            f'<svg class="tga" id="{gid}a" viewBox="0 0 300 40" style="left:{r - 6:.0f}px;top:{r - 20:.0f}px"><line x1="6" y1="20" x2="270" y2="20"/>'
            f'<polygon points="0,20 26,8 26,32"/><polyline points="250,6 290,20 250,34" class="tgf"/></svg></div>'
            f'<div class="tglab" id="{gid}l" style="top:{cy + r + 18:.0f}px"><span>{label}</span></div>')
    ops = (pop_in(f"#{gid}", t0) +
           f'tl.fromTo("#{gid}a",{{opacity:0,x:520,y:-260,rotation:-28}},{{opacity:1,x:0,y:0,rotation:0,duration:0.32,ease:"power3.in"}},{t_hit - 0.32:.3f});'
           f'tl.to("#{gid}",{{scale:0.94,duration:0.06,yoyo:true,repeat:1}},{t_hit:.3f});'
           + pop_in(f"#{gid}l", t_hit + 0.05) + fade_out(f"#{gid}l", t1, hard=hard_out))
    _put(c, layer, html, ops + fade_out(f"#{gid}", t1, hard=hard_out))
    c.sfx("pop", t0, -2); c.sfx("whoosh", t_hit - 0.3, -3); c.sfx("hit", t_hit, -1); c.sfx("check", t_hit + 0.12, -3)


def journey(c, card, steps, t1, x=150, y0=640, gap=230, t_rail=None):
    """Parcours vertical en étapes (rail qui se remplit) : chaque étape s'allume à son temps — la dernière en vert.
       steps = [(t, icône, « LIBELLÉ », « sous-libellé »)]."""
    jid = c.uid("jn"); n = len(steps); y1 = y0 + (n - 1) * gap
    html = (f'<div class="jrny" id="{jid}"><div class="jrl" style="left:{x + 47:.0f}px;top:{y0:.0f}px;height:{y1 - y0:.0f}px"></div>'
            f'<div class="jrf" id="{jid}f" style="left:{x + 47:.0f}px;top:{y0:.0f}px;height:{y1 - y0:.0f}px"></div>')
    ops = f'tl.fromTo("#{jid}",{{opacity:0}},{{opacity:1,duration:0.2}},{(t_rail or steps[0][0] - 0.15):.3f});'
    for k, (tk, ic, lab, sub) in enumerate(steps):
        sid = f"{jid}s{k}"; yk = y0 + k * gap; last = k == n - 1
        html += (f'<div class="jrs{" jrz" if last else ""}" id="{sid}" style="left:{x:.0f}px;top:{yk - 50:.0f}px">'
                 f'<span class="jri">{svg(ic, 52, color="#0b0b0b", sw=2.2)}</span><span class="jrt"><b>{lab}</b>{f"<i>{sub}</i>" if sub else ""}</span></div>')
        ops += (f'tl.fromTo("#{sid}",{{opacity:0,x:-50}},{{opacity:1,x:0,duration:0.3,ease:"back.out(1.8)"}},{tk:.3f});')
        if k: ops += f'tl.to("#{jid}f",{{scaleY:{k / (n - 1):.3f},duration:0.35,ease:"power2.inOut"}},{tk - 0.3:.3f});'
        c.sfx("check" if last else "pop", tk, -1 if last else -2)
    card.add(html + "</div>", ops)


def contact_grid(c, layer, t0, t_kill, t1, n=50, cols=10, cx=540, cy=900, cell=74, label="RIEN", hard_out=True):
    """« 50 contacts qui ne rapporteront rien » : n petites silhouettes apparaissent en vague, puis à t_kill elles grisent et une
       grande croix rouge se trace dessus, avec le mot dit (« RIEN »)."""
    gid = c.uid("cg"); rows = math.ceil(n / cols); W = cols * cell; H = rows * cell
    html = f'<div class="cgrid" id="{gid}" style="left:{cx - W / 2:.0f}px;top:{cy - H / 2:.0f}px;width:{W}px;height:{H}px">'
    ops = ""
    for k in range(n):
        q, r_ = divmod(k, cols)
        html += f'<span class="cgp" id="{gid}p{k}" style="left:{r_ * cell:.0f}px;top:{q * cell:.0f}px">{svg("person", int(cell * .78), color="#fff", sw=2.2)}</span>'
        ops += f'tl.fromTo("#{gid}p{k}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.18,ease:"back.out(2.4)"}},{t0 + 0.012 * k + 0.02 * q:.3f});'
    html += (f'<svg class="cgx" viewBox="0 0 {W} {H}"><line id="{gid}x1" x1="20" y1="20" x2="{W - 20}" y2="{H - 20}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
             f'<line id="{gid}x2" x1="{W - 20}" y1="20" x2="20" y2="{H - 20}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
             f'<div class="cgl" id="{gid}l"><span>{label}</span></div></div>')
    ops += (f'tl.to("#{gid} .cgp",{{opacity:0.28,duration:0.25}},{t_kill:.3f});'
            f'tl.to("#{gid}x1",{{strokeDashoffset:0,duration:0.18,ease:"power2.in"}},{t_kill:.3f});'
            f'tl.to("#{gid}x2",{{strokeDashoffset:0,duration:0.18,ease:"power2.in"}},{t_kill + 0.14:.3f});'
            f'tl.fromTo("#{gid}l",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:0.2,ease:"power3.in"}},{t_kill + 0.3:.3f});')
    _put(c, layer, html, ops + fade_out(f"#{gid}", t1, hard=hard_out))
    for q in range(6): c.sfx("pop", t0 + 0.1 * q, -4 - q)
    c.sfx("slash", t_kill, -1); c.sfx("slash", t_kill + 0.14, -3); c.sfx("hit", t_kill + 0.3, -2)


def typing_bubble(c, layer, t0, t1, name="Benjamin", cx=540, cy=900, hard_out=True):
    """Bulle de message « en train d'écrire » : nom de l'expéditeur, trois points qui sautillent."""
    bid = c.uid("tb"); reps = max(1, int((t1 - t0 - 0.3) / 0.5))
    html = (f'<div class="tbub" id="{bid}" style="left:{cx - 210:.0f}px;top:{cy - 80:.0f}px"><i>{name}</i>'
            f'<span class="tbd"><b id="{bid}a"></b><b id="{bid}b"></b><b id="{bid}c"></b></span></div>')
    ops = f'tl.fromTo("#{bid}",{{opacity:0,y:30,scale:0.8}},{{opacity:1,y:0,scale:1,duration:0.26,ease:"back.out(2)"}},{t0:.3f});'
    for k, s in enumerate("abc"):
        ops += f'tl.to("#{bid}{s}",{{y:-12,duration:0.18,yoyo:true,repeat:{2 * reps - 1},repeatDelay:0.14,ease:"sine.inOut"}},{t0 + 0.2 + 0.12 * k:.3f});'
    _put(c, layer, html, ops + fade_out(f"#{bid}", t1, hard=hard_out))
    c.sfx("notif", t0, -3)


def read_pills(c, layer, items, t1, x=70, y_top=330, row=82, max_vis=4, count_to=None, t_count=None, count_xy=(830, 330), hard_out=True):
    """Lecture d'une liste à voix haute : chaque élément lu arrive en pastille en haut de la pile (les précédentes descendent, la plus
       ancienne s'efface) ; un compteur « demandes » avance d'un cran par élément, puis passe à `count_to` (ex. « 30+ ») à t_count.
       items = [(t, « texte »)]."""
    pid = c.uid("rp"); html = f'<div class="rpil" id="{pid}">'; ops = ""; n = len(items)
    for j, (tj, txt) in enumerate(items):
        q = f"{pid}p{j}"
        html += f'<span class="rpp" id="{q}" style="left:{x}px;top:{y_top}px">{svg("doc", 34, color="#0b0b0b", sw=2.2)}<span>{txt}</span></span>'
        ops += f'tl.fromTo("#{q}",{{opacity:0,x:-60,scale:0.9}},{{opacity:1,x:0,scale:1,duration:0.22,ease:"back.out(2)"}},{tj:.3f});'
        for k in range(j + 1, n):
            d = k - j; tk = items[k][0]
            if d >= max_vis: ops += f'tl.to("#{q}",{{opacity:0,y:{d * row},duration:0.18}},{tk:.3f});'; break
            ops += f'tl.to("#{q}",{{y:{d * row},opacity:{1 - 0.2 * d:.2f},duration:0.2,ease:"power2.out"}},{tk:.3f});'
        c.sfx("pop", tj, -4)
    cx, cy = count_xy
    html += (f'<div class="rpc" id="{pid}c" style="left:{cx - 110:.0f}px;top:{cy - 20:.0f}px"><b>' +
             "".join(f'<span id="{pid}n{j}">{j + 1}</span>' for j in range(n)) +
             (f'<span id="{pid}nz" class="rpz">{count_to}</span>' if count_to else "") +
             f'</b><i><span id="{pid}l1">demande</span><span id="{pid}l2">demandes</span></i></div>')
    ops += f'tl.set("#{pid}l1",{{opacity:1}},{items[0][0]:.3f});' + (f'tl.set("#{pid}l1",{{opacity:0}},{items[1][0]:.3f});tl.set("#{pid}l2",{{opacity:1}},{items[1][0]:.3f});' if n > 1 else "")
    ops += f'tl.fromTo("#{pid}c",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.22,ease:"back.out(2)"}},{items[0][0]:.3f});'
    for j, (tj, _) in enumerate(items):
        ops += f'tl.set("#{pid}n{j}",{{opacity:1}},{tj:.3f});' + (f'tl.set("#{pid}n{j - 1}",{{opacity:0}},{tj:.3f});' if j else "")
    if count_to:
        ops += (f'tl.set("#{pid}n{n - 1}",{{opacity:0}},{t_count:.3f});'
                f'tl.fromTo("#{pid}nz",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:0.22,ease:"power3.in"}},{t_count:.3f});'
                f'tl.to("#{pid}c",{{scale:1.18,duration:0.12,yoyo:true,repeat:1}},{t_count + 0.2:.3f});')
        c.sfx("impact", t_count + 0.2, -4); c.sfx("money", t_count + 0.22, -6)
    _put(c, layer, html + "</div>", ops + fade_out(f"#{pid}", t1, hard=hard_out))
