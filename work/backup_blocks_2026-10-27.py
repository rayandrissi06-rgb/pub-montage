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


def logo_pop(c, layer, src, t0, t1, y=1180, width=250, ratio=1.16, hard_out=False, sfx=("pop", 0)):
    """Logo client qui apparaît à la place du sous-titre (comme T&T dans la référence R1). ratio = hauteur/largeur."""
    lid = c.uid("lg")
    html = (f'<div class="logo" id="{lid}" style="left:{540 - width / 2:.0f}px;top:{y - width * ratio / 2:.0f}px;width:{width}px;'
            f'height:{width * ratio:.0f}px;background-image:url({src})"></div>')
    ops = (f'tl.fromTo("#{lid}",{{opacity:0,scale:0.55,rotation:-5,filter:"blur(10px)"}},'
           f'{{opacity:1,scale:1,rotation:0,filter:"blur(0px)",duration:0.3,ease:"back.out(2)"}},{t0:.3f});'
           + (f'tl.set("#{lid}",{{opacity:0}},{t1:.3f});' if hard_out else
              f'tl.to("#{lid}",{{opacity:0,scale:0.9,filter:"blur(6px)",duration:0.12}},{t1 - 0.12:.3f});'))
    layer.add(html, ops) if hasattr(layer, "extra_html") else c.add(html, ops)
    if sfx: c.sfx(sfx[0], t0, sfx[1]); c.sfx("sparkle", t0 + 0.08, 0)


def icon(c, layer, name, x, y, size, t0, t1, color=None, hard_out=False, draw=False, sfx=None, sw=None):
    """Icône au trait centrée sur (x,y) : pop, ou tracé qui se dessine (draw=True)."""
    iid = c.uid("ic")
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


def comment_bubble(c, layer, t0, t1, text, y=985, who="Ce qu'on me dit souvent", t_down=None, hard_out=False):
    """Bulle de commentaire (avatar + citation), puis un pouce vers le bas rouge qui s'y colle : « certains me disent que… »."""
    bid = c.uid("cb")
    html = (f'<div class="cbub" id="{bid}" style="top:{y - 90}px"><div class="cav">{svg("person", 44, color="#fff", sw=2.2)}</div>'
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
