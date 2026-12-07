"""Cartes animées des pubs de l'agence d'avocats — dans la zone libre AU-DESSUS de la tête (y 230-560 : sous l'interface du haut de
   Meta, jamais sur le visage, qui commence vers y 600 dans tous les cadres), une seule carte à la fois.
   Style sobre de cabinet : verre fumé anthracite, filet or, Inter ; l'or (#F2C04E) est aussi celui des mots forts des sous-titres.
   Les instants viennent des MOTS (words.json) : A = Ancres(c) ; A.t("18h47") = début du mot, A.e("répondu") = fin — jamais un temps
   tapé à la main. Chaque fonction ajoute son HTML, ses animations GSAP (toujours immediateRender:false) et un bruitage discret.
       tag(c, t0, t1, "Avocats indépendants")          pastille de ciblage pendant l'accroche
       etats(c, t0, t1, [(t, html), …], titre)          carte dont le contenu change aux instants donnés (heure, « pas 6, pas 10, 5 »)
       frise(c, t0, t1, [(t, "Génération"), …], titre)  parcours en N étapes qui s'allument (la promesse commune aux 7 scripts)
       points(c, t0, t1, n, [(t, k, "légende"), …])     grille de n points dont k restent allumés (100 personnes -> très peu)
       places(c, t0, t1, n, [(t, k, "légende"), …])     n sièges dont k sont pris (5 places par trimestre)
       liste(c, t0, t1, titre, [(t, texte, t_marque, "non"|"oui"), …])
       agenda(c, t0, t1, [(t, "vide"|"plein", "légende"), …])
       pastille(c, t0, t1, texte)                         engagement (« Volume garanti chaque mois »)
       bouton(c, t0, t1, texte, sous)                     appel final : bouton or et flèche vers le bas"""
import re
from compose_jordan import word_text

OR, TOP = "#F2C04E", 262
CSS = f"""
.ct {{ position: absolute; left: 50%; top: {TOP}px; transform: translateX(-50%); width: 860px; box-sizing: border-box; opacity: 0;
       padding: 26px 34px 28px; border-radius: 30px; background: rgba(16,16,18,.80); border: 1.5px solid rgba(242,192,78,.42);
       box-shadow: 0 18px 48px rgba(0,0,0,.32); color: #fff; font-family: "Inter", sans-serif; text-align: center; }}
.ct .ti {{ font-size: 24px; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; color: {OR}; margin-bottom: 14px; }}
.ct .st {{ position: absolute; left: 0; right: 0; top: 0; bottom: 0; display: flex; flex-direction: column; align-items: center;
           justify-content: center; opacity: 0; }}
.ct .gros {{ font-size: 86px; font-weight: 800; letter-spacing: -.02em; line-height: 1; }}
.ct .moyen {{ font-size: 40px; font-weight: 700; line-height: 1.12; }}
.ct .fin {{ font-size: 28px; font-weight: 500; color: rgba(255,255,255,.78); margin-top: 10px; }}
.ct .or {{ color: {OR}; }}
.ct .barre {{ position: relative; display: inline-block; }}
.ct .barre i {{ position: absolute; left: -6%; top: 52%; width: 112%; height: 6px; background: #E5574F; border-radius: 3px;
                transform: scaleX(0); transform-origin: 0 50%; }}
.fr {{ position: relative; height: 150px; margin: 6px 10px 0; }}
.fr .ln, .fr .lo {{ position: absolute; top: 27px; height: 4px; border-radius: 2px; background: rgba(255,255,255,.22); }}
.fr .lo {{ background: {OR}; transform: scaleX(0); transform-origin: 0 50%; }}
.fr .nd {{ position: absolute; top: 0; width: 58px; height: 58px; margin-left: -29px; border-radius: 50%; box-sizing: border-box;
           border: 3px solid rgba(255,255,255,.35); background: #1b1b1e; font-size: 26px; font-weight: 800; line-height: 52px;
           color: rgba(255,255,255,.55); }}
.fr .nd b {{ position: absolute; inset: -3px; border-radius: 50%; background: {OR}; color: #16161a; transform: scale(0);
             line-height: 58px; }}
.fr .lb {{ position: absolute; top: 72px; font-size: 23px; font-weight: 600; line-height: 1.16;
           color: rgba(255,255,255,.55); }}
.fr .lb.on {{ color: #fff; }}
.fr .lb u {{ text-decoration: none; position: absolute; left: 0; right: 0; top: 0; color: #fff; opacity: 0; }}
.pt {{ display: grid; gap: 9px; justify-content: center; margin: 4px auto 0; }}
.pt i {{ display: block; border-radius: 50%; background: rgba(255,255,255,.85); }}
.pt i.pl {{ background: {OR}; }}
.pt i b {{ display: block; width: 100%; height: 100%; border-radius: 50%; background: {OR}; transform: scale(0); }}
.lg {{ position: relative; height: 46px; margin-top: 14px; }}
.lg div {{ position: absolute; left: 0; right: 0; top: 0; font-size: 32px; font-weight: 700; opacity: 0; }}
.li {{ text-align: left; margin: 0 6px; }}
.li .r {{ display: flex; align-items: center; justify-content: space-between; height: 56px; font-size: 33px; font-weight: 600;
          border-top: 1px solid rgba(255,255,255,.12); opacity: .3; }}
.li .r:first-child {{ border-top: 0; }}
.li .mk {{ width: 38px; height: 38px; border-radius: 50%; display: flex; align-items: center; justify-content: center; transform: scale(0); }}
.li .mk.non {{ background: #E5574F; }} .li .mk.oui {{ background: {OR}; }}
.ag {{ display: flex; gap: 14px; justify-content: center; margin-top: 4px; }}
.ag .j {{ width: 132px; }}
.ag .j p {{ margin: 0 0 8px; font-size: 22px; font-weight: 700; letter-spacing: .1em; color: rgba(255,255,255,.7); }}
.ag .s {{ position: relative; height: 30px; margin-top: 8px; border-radius: 8px; border: 2px dashed rgba(255,255,255,.28); box-sizing: border-box; }}
.ag .s b {{ position: absolute; inset: -2px; border-radius: 8px; background: {OR}; transform: scaleX(0); transform-origin: 0 50%; }}
.pi {{ position: absolute; left: 50%; top: {TOP + 40}px; transform: translateX(-50%); opacity: 0; white-space: nowrap;
       display: flex; align-items: center; gap: 16px; padding: 18px 34px 18px 22px; border-radius: 60px; background: rgba(16,16,18,.82);
       border: 2px solid {OR}; color: #fff; font-family: "Inter", sans-serif; font-size: 38px; font-weight: 700; }}
.pi .ic {{ width: 52px; height: 52px; border-radius: 50%; background: {OR}; display: flex; align-items: center; justify-content: center; }}
.tg {{ position: absolute; left: 50%; top: {TOP + 10}px; transform: translateX(-50%); opacity: 0; white-space: nowrap;
       display: flex; align-items: center; gap: 14px; padding: 14px 30px 14px 20px; border-radius: 60px; background: rgba(16,16,18,.78);
       border: 1.5px solid rgba(242,192,78,.6); color: #fff; font-family: "Inter", sans-serif; font-size: 30px; font-weight: 700;
       letter-spacing: .14em; text-transform: uppercase; }}
.bt {{ position: absolute; left: 50%; top: {TOP + 6}px; transform: translateX(-50%); opacity: 0; text-align: center;
       font-family: "Inter", sans-serif; }}
.bt .b {{ display: inline-flex; align-items: center; gap: 18px; padding: 26px 46px; border-radius: 22px; background: {OR}; color: #16161a;
          font-size: 44px; font-weight: 800; white-space: nowrap; box-shadow: 0 14px 40px rgba(0,0,0,.35); }}
.bt .sb {{ margin-top: 16px; font-size: 30px; font-weight: 700; color: #fff; letter-spacing: .04em;
           text-shadow: 0 2px 10px rgba(0,0,0,.6); }}
"""

ICONES = {
    "oui": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "non": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/></svg>',
    "tel": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z" fill="{c}"/></svg>',
    "balance": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 3v17M7 20h10M4 7h16M6 7l-3 6a3 3 0 006 0zM18 7l-3 6a3 3 0 006 0z" fill="none" stroke="{c}" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    "fleche": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 4v15M5.5 12.5L12 19l6.5-6.5" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "cadenas": '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2" fill="{c}"/><path d="M8 10.5V8a4 4 0 018 0v2.5" fill="none" stroke="{c}" stroke-width="2.4"/></svg>',
}


def icone(nom, s=30, c="#16161a"): return ICONES[nom].format(s=s, c=c)


class Ancres:
    """instants tirés des mots : t(« phrase ») = début de son 1er mot, e(« phrase ») = fin de son dernier mot ; apres = temps (s)
       à partir duquel chercher (pour un mot qui revient : « 5 » de « 5 places » puis de « pas 10, 5 »)."""
    def __init__(self, c): self.c = c; self.W = c.words

    @staticmethod
    def _n(w): return re.sub(r"[^\wà-ÿ']", "", word_text(w).lower().replace("’", "'"))

    def _find(self, phrase, apres=0.0):
        for alt in phrase.split("|"):                  # « garanti|garantie » : la 1re graphie trouvée (Whisper hésite)
            seq = [self._n(x) for x in alt.split()]
            for i in range(len(self.W) - len(seq) + 1):
                if self.W[i]["s"] < apres - 0.01: continue
                if all(self._n(self.W[i + k]["w"]) == seq[k] for k in range(len(seq))): return i, i + len(seq) - 1
        raise SystemExit(f"ATTENTION ancre introuvable : « {phrase} » (après {apres:.2f} s) — écrire le mot comme Whisper l'a écrit")

    def t(self, phrase, apres=0.0): return self.W[self._find(phrase, apres)[0]]["s"]
    def e(self, phrase, apres=0.0): return self.W[self._find(phrase, apres)[1]]["e"]


def _arr(sels): return "[" + ",".join(f'"{x}"' for x in sels) + "]"


def _cadre(c, cid, t0, t1, cls="ct", y=None):
    """apparition / disparition communes (glisse de 22 px, léger zoom) ; t1 = instant où elle part"""
    c.ops.append(f'tl.fromTo("#{cid}",{{opacity:0,y:22,scale:.96}},{{opacity:1,y:0,scale:1,duration:.34,ease:"power3.out",immediateRender:false}},{t0:.3f});'
                 f'tl.to("#{cid}",{{opacity:0,y:-14,duration:.24,ease:"power2.in"}},{max(t0 + .4, t1 - .24):.3f});')


def _pop(c, sel, t, d=.32, s0=0):
    c.ops.append(f'tl.fromTo("{sel}",{{scale:{s0}}},{{scale:1,duration:{d},ease:"back.out(2.2)",immediateRender:false}},{t:.3f});')


def _show(c, sel, t, d=.25):
    c.ops.append(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{d},ease:"power2.out",immediateRender:false}},{t:.3f});')


def _hide(c, sel, t, d=.18):
    c.ops.append(f'tl.to("{sel}",{{opacity:0,duration:{d},ease:"power2.in"}},{t:.3f});')


def tag(c, t0, t1, texte, icon="balance"):
    i = c.uid("tg")
    c.add(f'<div class="tg" id="{i}">{icone(icon, 34, OR)}<span>{texte}</span></div>')
    _cadre(c, i, t0, t1); c.sfx("pop", t0, -10)


def etats(c, t0, t1, etats, titre=None, h=230, sfx="pop"):
    """etats = [(t, html)] : chaque état remplace le précédent (fondu) ; html libre (classes gros / moyen / fin / or / barre)"""
    i = c.uid("ct"); body = "".join(f'<div class="st" id="{i}s{k}">{html}</div>' for k, (_, html) in enumerate(etats))
    hd = f'<div class="ti">{titre}</div>' if titre else ""
    c.add(f'<div class="ct" id="{i}">{hd}<div style="position:relative;height:{h}px">{body}</div></div>')
    _cadre(c, i, t0, t1)
    for k, (t, _) in enumerate(etats):
        t = max(t, t0)
        c.ops.append(f'tl.fromTo("#{i}s{k}",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.26,ease:"power2.out",immediateRender:false}},{t:.3f});')
        if k + 1 < len(etats): _hide(c, f"#{i}s{k}", max(etats[k + 1][0], t0) - .02, .14)
        if k and sfx: c.sfx(sfx, t, -12)
        if "barre" in etats[k][1]:                                   # mot barré : le trait passe 0,45 s après l'état
            c.ops.append(f'tl.fromTo("#{i}s{k} .barre i",{{scaleX:0}},{{scaleX:1,duration:.3,ease:"power2.inOut",immediateRender:false}},{t + .45:.3f});')
            c.sfx("slash", t + .45, -8)
    c.sfx("pop", t0, -10)


def frise(c, t0, t1, noeuds, titre="Notre système", numeros=True, detail=False):
    """noeuds = [(t_allumage, "Libellé")] ; la ligne d'or avance de nœud en nœud ; detail=True : le libellé de l'étape en cours
       s'affiche en grand sous la frise (script 9, « Étape 1 … Étape 5 »)"""
    i = c.uid("ct"); n = len(noeuds); W = 640 if n > 4 else 600; lw = min(190, W // max(1, n - 1) - 6); xs = [W * k / (n - 1) for k in range(n)] if n > 1 else [W / 2]
    nds = "".join(f'<div class="nd" id="{i}n{k}" style="left:{x:.0f}px">{k + 1 if numeros else ""}<b>{k + 1 if numeros else icone("oui", 30)}</b></div>'
                  for k, x in enumerate(xs))
    lbs = "".join(f'<div class="lb" id="{i}l{k}" style="left:{x:.0f}px;width:{lw}px;margin-left:-{lw // 2}px">{lab}<u>{lab}</u></div>' for k, (x, (_, lab)) in enumerate(zip(xs, noeuds)))
    det = (f'<div class="lg" style="height:52px;margin-top:0">' + "".join(f'<div id="{i}d{k}" class="moyen">{lab}</div>' for k, (_, lab) in enumerate(noeuds))
           + "</div>") if detail else ""
    c.add(f'<div class="ct" id="{i}"><div class="ti">{titre}</div><div class="fr" style="width:{W}px;margin:6px auto 0;{"height:118px" if detail else ""}">'
          f'<div class="ln" style="left:0;width:{W}px"></div><div class="lo" id="{i}lo" style="left:0;width:{W}px"></div>{nds}{lbs if not detail else ""}</div>{det}</div>')
    _cadre(c, i, t0, t1)
    for k, (t, _) in enumerate(noeuds):
        t = max(t, t0 + .15)
        _pop(c, f"#{i}n{k} b", t)
        if not detail: _show(c, f"#{i}l{k} u", t, .2)
        else:
            _show(c, f"#{i}d{k}", t, .22)
            if k + 1 < n: _hide(c, f"#{i}d{k}", max(noeuds[k + 1][0], t0 + .15) - .02, .12)
        if k: c.ops.append(f'tl.to("#{i}lo",{{scaleX:{k / (n - 1):.4f},duration:.3,ease:"power2.out"}},{t - .12:.3f});')
        c.sfx("check", t, -11)


def points(c, t0, t1, n, etapes, cols=20, d=20, titre=None):
    """grille de n points ; etapes = [(t, k_allumés, "légende", or?)] : au-delà de k, les points s'éteignent (0,15) ;
       or=True : les k restants passent à l'or"""
    i = c.uid("ct"); rows = -(-n // cols)
    dots = "".join(f'<i id="{i}p{k}" style="width:{d}px;height:{d}px"><b></b></i>' for k in range(n))
    hd = f'<div class="ti">{titre}</div>' if titre else ""
    lg = "".join(f'<div id="{i}g{k}">{e[2]}</div>' for k, e in enumerate(etapes))
    c.add(f'<div class="ct" id="{i}">{hd}<div class="pt" style="grid-template-columns:repeat({cols},{d}px)">{dots}</div><div class="lg">{lg}</div></div>')
    _cadre(c, i, t0, t1)
    c.ops.append(f'tl.fromTo("#{i} .pt i",{{scale:0}},{{scale:1,duration:.22,ease:"back.out(2)",stagger:{min(.012, .6 / n):.4f},immediateRender:false}},{t0 + .1:.3f});')
    allumes = n
    for k, (t, kk, _, *opt) in enumerate(etapes):
        t = max(t, t0 + .1)
        _show(c, f"#{i}g{k}", t, .2)
        if k + 1 < len(etapes): _hide(c, f"#{i}g{k}", max(etapes[k + 1][0], t0 + .1) - .02, .12)
        if kk < allumes:
            c.ops.append(f'tl.to({_arr(f"#{i}p{j}" for j in range(kk, allumes))},{{opacity:.15,duration:.35,stagger:{min(.01, .5 / max(1, allumes - kk)):.4f}}},{t:.3f});')
            c.sfx("tick", t, -6)
        allumes = min(allumes, kk)
        if opt and opt[0]:
            c.ops.append(f'tl.fromTo({_arr(f"#{i}p{j} b" for j in range(kk))},{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)",stagger:.05,immediateRender:false}},{t:.3f});')
            c.sfx("check", t, -10)


def places(c, t0, t1, n, etapes, titre="Places ce trimestre"):
    """n sièges (gros ronds) ; etapes = [(t, k_pris, "légende")] : les k premiers se remplissent d'or"""
    i = c.uid("ct")
    seats = "".join(f'<i id="{i}p{k}" style="width:88px;height:88px;border:4px solid {OR};background:transparent;box-sizing:border-box"><b></b></i>' for k in range(n))
    lg = "".join(f'<div id="{i}g{k}">{e[2]}</div>' for k, e in enumerate(etapes))
    c.add(f'<div class="ct" id="{i}"><div class="ti">{titre}</div><div class="pt" style="grid-template-columns:repeat({n},88px);gap:26px">{seats}</div><div class="lg">{lg}</div></div>')
    _cadre(c, i, t0, t1)
    c.ops.append(f'tl.fromTo("#{i} .pt i",{{scale:0}},{{scale:1,duration:.28,ease:"back.out(2)",stagger:.08,immediateRender:false}},{t0 + .1:.3f});')
    pris = 0
    for k, (t, kk, _) in enumerate(etapes):
        t = max(t, t0 + .1)
        _show(c, f"#{i}g{k}", t, .2)
        if k + 1 < len(etapes): _hide(c, f"#{i}g{k}", max(etapes[k + 1][0], t0 + .1) - .02, .12)
        if kk > pris:
            c.ops.append(f'tl.fromTo({_arr(f"#{i}p{j} b" for j in range(pris, kk))},{{scale:0}},{{scale:1,duration:.3,ease:"back.out(2)",stagger:.12,immediateRender:false}},{t:.3f});')
            c.sfx("check", t, -10)
        pris = max(pris, kk)


def liste(c, t0, t1, titre, lignes):
    """lignes = [(t_apparition, "texte", t_marque, "non"|"oui")]"""
    i = c.uid("ct")
    rows = "".join(f'<div class="r" id="{i}r{k}"><span>{tx}</span><span class="mk {kind}" id="{i}m{k}">{icone(kind, 26, "#fff" if kind == "non" else "#16161a")}</span></div>'
                   for k, (_, tx, _, kind) in enumerate(lignes))
    c.add(f'<div class="ct" id="{i}"><div class="ti">{titre}</div><div class="li">{rows}</div></div>')
    _cadre(c, i, t0, t1)
    for k, (t, _, tm, kind) in enumerate(lignes):             # lignes visibles en grisé dès le départ (jamais une boîte vide), allumées quand elles sont dites
        c.ops.append(f'tl.fromTo("#{i}r{k}",{{opacity:.3}},{{opacity:1,duration:.22,ease:"power2.out",immediateRender:false}},{max(t, t0 + .1):.3f});')
        _pop(c, f"#{i}m{k}", max(tm, t0 + .2)); c.sfx("slash" if kind == "non" else "check", max(tm, t0 + .2), -9)


def agenda(c, t0, t1, etapes, titre="Votre agenda"):
    """semaine LUN-VEN, 3 créneaux par jour ; etapes = [(t, "vide"|"plein", "légende")] : « plein » remplit les créneaux d'or"""
    i = c.uid("ct"); jours = ["LUN", "MAR", "MER", "JEU", "VEN"]
    cols = "".join(f'<div class="j"><p>{j}</p>' + "".join(f'<div class="s"><b id="{i}c{d}{s}"></b></div>' for s in range(3)) + "</div>"
                   for d, j in enumerate(jours))
    lg = "".join(f'<div id="{i}g{k}" style="font-size:30px">{e[2]}</div>' for k, e in enumerate(etapes))
    c.add(f'<div class="ct" id="{i}"><div class="ti">{titre}</div><div class="ag">{cols}</div><div class="lg" style="height:40px;margin-top:12px">{lg}</div></div>')
    _cadre(c, i, t0, t1)
    for k, (t, etat, _) in enumerate(etapes):
        t = max(t, t0 + .1)
        _show(c, f"#{i}g{k}", t, .2)
        if k + 1 < len(etapes): _hide(c, f"#{i}g{k}", max(etapes[k + 1][0], t0 + .1) - .02, .12)
        if etat == "plein":
            ids = [f"#{i}c{d}{s}" for d in range(5) for s in range(3) if (d + s) % 3 != 2]       # pas tout : un agenda rempli mais choisi
            c.ops.append(f'tl.fromTo({_arr(ids)},{{scaleX:0}},{{scaleX:1,duration:.22,ease:"power2.out",stagger:.045,immediateRender:false}},{t:.3f});')
            c.sfx("check", t, -10)


def pastille(c, t0, t1, texte, icon="oui"):
    i = c.uid("pi")
    c.add(f'<div class="pi" id="{i}"><span class="ic">{icone(icon, 32)}</span><span>{texte}</span></div>')
    _cadre(c, i, t0, t1); _pop(c, f"#{i} .ic", t0 + .12); c.sfx("check", t0, -9)


def bouton(c, t0, t1, texte="Voir si vous êtes éligible", sous=None):
    i = c.uid("bt"); sb = f'<div class="sb">{sous}</div>' if sous else ""
    c.add(f'<div class="bt" id="{i}"><div class="b"><span>{texte}</span>{icone("fleche", 44)}</div>{sb}</div>')
    _cadre(c, i, t0, t1)
    c.ops.append(f'tl.fromTo("#{i} svg",{{y:-6}},{{y:8,duration:.42,ease:"sine.inOut",repeat:{max(1, int((t1 - t0) / .42) - 1)},yoyo:true,immediateRender:false}},{t0 + .3:.3f});')
    c.sfx("click", t0 + .05, -8)
