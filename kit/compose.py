#!/usr/bin/env python3
"""Moteur de montage Signé : génère la composition HyperFrames (index.html) + la bande-son (mix.wav).

Le plan de chaque pub (ads/adNN/plan.py) appelle ces fonctions :
    c = Comp("ads/ad01")
    c.emph(0, 5, big=3)            # sous-titre « accroche » : petite ligne + gros mots en italique, mot à mot
    c.norm(18, 20)                 # sous-titre normal (2-4 mots, apparaît d'un bloc)
    with c.card(199, 345) as k:    # carte plein écran fond noir + logo Signé flouté
        k.emph(27, 32, big=31)
    c.flash(0, .9); c.sfx("whoosh", 0, -20)
    c.build()
Les temps viennent de words.json (mot -> seconde) et de edl.json (plans, en images à 30 i/s).
"""
import json, os, re, shutil, sys, wave
import numpy as np

W, H, FPS = 1080, 1920, 30
CAM_Y, CARD_Y = 1180, 900            # centre vertical des sous-titres (face cam / cartes)


_MAP, _MAP_END = None, None                                   # edl["timemap"] posé par kit/tighten.py (blancs resserrés)
# edl["cut_eps"] (pubs 11+, 2026-10-27) : les instants posés sur une coupe sont avancés de quelques millisecondes. Sans lui, l'arrondi
# au millième (22,4667 -> « 22.467 ») faisait disparaître sous-titres et animations UNE image trop tard : ils restaient visibles sur la
# 1re image du plan suivant (vu sur l'export de la pub 12). 0 pour les pubs déjà livrées (reconstruction à l'identique).
_EPS = 0.0
def _raw(f): return round(max(0.0, f / FPS - _EPS), 4)         # image du montage ACTUEL -> seconde
def f2t(f):
    """image n du montage tel qu'il était quand plan.py a été écrit -> seconde dans le montage actuel.
       Sans resserrage c'est n / 30 ; après kit/tighten.py, les blancs retirés sont décomptés (même calcul que tighten.py)."""
    if not _MAP: return _raw(f)
    t = f / FPS
    for o0, o1, n0 in _MAP:
        if t < o0 - 1e-6: return round(round(n0 * FPS) / FPS - _EPS, 4)
        if t <= o1 + 1e-6: return round(round((n0 + t - o0) * FPS) / FPS - _EPS, 4)
    return round(_MAP_END - _EPS, 4)
def clean(w): return re.sub(r"[.,;:]+$", "", w).upper()
def est_w(text, size, k): return len(text) * size * k      # largeur estimée d'une ligne


class _Layer:
    """Ce qui peut recevoir des sous-titres : la face cam (y=1180) ou une carte (y=900)."""
    def __init__(self, comp, lid, y, t0, t1, glow):
        self.c, self.id, self.y, self.t0, self.t1, self.glow = comp, lid, y, t0, t1, glow
        self.pages = []; self.html = []

    # ---- sous-titre « accroche » : l1 petite ligne, l2 gros italique ; chaque mot arrive à son timestamp
    def emph(self, i0, i1, big=None, lines=None, layout=None, y=None, size=74, small=48, until=None, underline=False, text=None,
             strike=None, count=None, start=None, across=False):
        """big = index du 1er gros mot (avant : petite ligne). lines = découpe des gros mots en plusieurs lignes.
           layout = découpe libre : [("s",18,19),("b",20,20),("s",21,23)]  (s = petite ligne, b = grosse ligne italique).
           start = la page n'arrive qu'à cet instant (les mots déjà dits s'affichent d'emblée) : laisse la page d'avant lisible.
           across=True (avec until) = la page enjambe la coupe qui suit son dernier mot au lieu de s'arrêter dessus."""
        ws = self.c.words; pid = self.c.uid("e")
        if not layout:
            big = i0 if big is None else big
            layout = ([("s", i0, big - 1)] if big > i0 else []) + [("b", a, b) for a, b in (lines or [(big, i1)])]
        h = f'<div class="page emph{" glow" if self.glow else ""}" id="{pid}" style="top:{y or self.y}px">'
        first_big = None
        for kind, a, b in layout:
            idx = range(a, b + 1); txt = " ".join((text or {}).get(i, clean(ws[i]["w"])) for i in idx)
            def _w(i):
                inner = (text or {}).get(i, clean(ws[i]["w"]))
                if count and i in count: inner = f'<b class="cnt" id="{pid}k{i}">{count[i][0]}</b>' + re.sub(r"^[0-9]+", "", inner)
                if strike and i in strike: inner += f'<i class="strk" id="{pid}s{i}"></i>'
                return f'<span class="w" id="{pid}w{i}">{inner}</span>'
            sp = " ".join(_w(i) for i in idx)
            if kind == "s":
                fs = min(small, int(small * 940 / max(est_w(txt, small, .70), 1))); h += f'<div class="l1" style="font-size:{fs}px">{sp}</div>'
            else:
                fs = min(size, int(size * 930 / max(est_w(txt, size, .735), 1))); h += f'<div class="l2" style="font-size:{fs}px">{sp}</div>'
                if first_big is None:
                    first_big = a
                    if underline:
                        h += ('<svg class="swoosh" viewBox="0 0 420 40" preserveAspectRatio="none"><path id="%ssw" d="M6 26 C 110 6, 300 4, 414 18" '
                              'pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>' % pid)
        h += "</div>"
        self.html.append(h)
        self.pages.append(dict(id=pid, kind="emph", i0=i0, i1=i1, start=ws[i0]["s"] if start is None else start, until=until, underline=underline, across=across,
                               big_last=max((b for kind, a, b in layout if kind == "b"), default=None),
                               ul_at=ws[first_big if first_big is not None else i0]["s"] + 0.12, strike=strike or {}, count=count or {}))
        return self

    # ---- sous-titre normal : la page entière apparaît (flou -> net) au 1er mot
    def norm(self, i0, i1, text=None, y=None, until=None, size=48, width=640):
        ws = self.c.words; pid = self.c.uid("n")
        t = text or " ".join(clean(ws[i]["w"]) for i in range(i0, i1 + 1))
        self.html.append(f'<div class="page norm{" glow" if self.glow else ""}" id="{pid}" style="top:{y or self.y}px;'
                         f'font-size:{size}px"><div class="nw" style="max-width:{width}px">{t}</div></div>')
        self.pages.append(dict(id=pid, kind="norm", i0=i0, i1=i1, start=ws[i0]["s"], until=until))
        return self

    def hide_captions(self, t0, t1):       # plage sans sous-titre (logo, bouton…)
        self.pages.append(dict(id=None, kind="gap", start=t0, until=t1)); return self

    def _ops(self):
        ws = self.c.words; ops = []; pages = sorted(self.pages, key=lambda p: p["start"])
        for k, p in enumerate(pages):
            if p["kind"] == "gap": continue
            nxt = pages[k + 1]["start"] if k + 1 < len(pages) else self.t1
            end = min(nxt, p["until"] if p["until"] else ws[p["i1"]]["e"] + 0.45, self.t1)
            start = max(p["start"], self.t0); sel = f'#{p["id"]}'
            for cut in sorted(self.c.cuts):            # coupe après le dernier mot de la page -> fin de page sur la coupe
                if p.get("across") or self.id != "cam": break   # dans une carte, la vidéo (et ses coupes) est cachée dessous
                if ws[p["i1"]]["e"] - 0.06 <= cut < end and cut > start + 0.2: end = cut; break
            # rattrapage automatique (blancs resserrés) : si le dernier gros mot n'a pas le temps d'être lu avant la coupe, la page
            # déborde sur le plan suivant et la page d'après arrive un peu plus tard (au plus 0,35 s après son premier mot)
            if p["kind"] == "emph" and p.get("big_last") is not None:
                need = max(ws[p["big_last"]]["s"], start) + 0.42
                nxp = pages[k + 1] if k + 1 < len(pages) else None
                cap = self.t1 if nxp is None else (nxp["start"] if nxp["kind"] == "gap" else nxp["start"] + 0.35)
                if p["until"] and p["until"] > need: cap = min(cap, p["until"])
                new_end = min(need, cap, self.t1)
                if end < need - 0.01 and new_end > end + 0.01:
                    end = new_end
                    if nxp is not None and nxp["kind"] != "gap" and nxp["start"] < end: nxp["start"] = end
            hard = abs(end - self.t1) < 1e-3 or any(abs(end - c) < 0.02 for c in self.c.cuts)
            # lisibilité : le dernier mot d'une page (souvent le gros mot) doit rester ≥ 0,4 s, une page « normale » ≥ 0,5 s
            if p["kind"] == "emph":      # le dernier GROS mot doit rester ≥ 0,4 s à l'écran, le tout dernier mot ≥ 0,2 s
                v_big = end - max(ws[p["big_last"]]["s"], start) if p.get("big_last") is not None else 9
                v_last = end - max(ws[p["i1"]]["s"], start); bad = v_big < 0.39 or v_last < 0.18
                quoi = f'gros mot « {clean(ws[p["big_last"]]["w"])} » visible {v_big:.2f} s' if v_big < 0.39 else f'dernier mot visible {v_last:.2f} s'
            else:                        # une page « normale » ≥ 0,5 s
                bad = end - start < 0.5; quoi = f"page visible {end - start:.2f} s"
            if bad:
                self.c.warn.append(f'sous-titre trop bref ({quoi}) : « {" ".join(clean(ws[i]["w"]) for i in range(p["i0"], p["i1"] + 1))} » '
                                   f'à {start:.2f} s -> regrouper des pages, ou décaler la coupe / la carte')
            if p["kind"] == "emph":
                ops.append(f'tl.set("{sel}",{{opacity:1}},{start:.3f});')
                for i in range(p["i0"], p["i1"] + 1):
                    t = max(ws[i]["s"], start)
                    ops.append(f'tl.fromTo("{sel}w{i}",{{opacity:0,y:20,filter:"blur(10px)"}},'
                               f'{{opacity:1,y:0,filter:"blur(0px)",duration:0.2,ease:"power2.out"}},{t:.3f});')
                if p["underline"]:
                    ops.append(f'tl.to("{sel}sw",{{strokeDashoffset:0,duration:0.3,ease:"power2.out"}},{p["ul_at"]:.3f});')
                for i, ts in p.get("strike", {}).items():
                    ops.append(f'tl.fromTo("{sel}s{i}",{{scaleX:0}},{{scaleX:1,duration:0.16,ease:"power3.out"}},{ts:.3f});')
                    ops.append(f'tl.to("{sel}w{i}",{{opacity:0.55,duration:0.15}},{ts + 0.1:.3f});')
                for i, (v0, v1, d) in p.get("count", {}).items():
                    ops.append(f'var _o{p["id"]}{i}={{v:{v0}}};tl.fromTo(_o{p["id"]}{i},{{v:{v0}}},{{v:{v1},duration:{d},ease:"power2.out",'
                               f'onUpdate:function(){{document.getElementById("{p["id"]}k{i}").textContent=Math.round(this.targets()[0].v)}}}},{ws[i]["s"]:.3f});')
            else:
                ops.append(f'tl.set("{sel}",{{opacity:1}},{start:.3f});')
                ops.append(f'tl.fromTo("{sel} .nw",{{opacity:0,filter:"blur(9px)",scale:1.05}},'
                           f'{{opacity:1,filter:"blur(0px)",scale:1,duration:0.14,ease:"power2.out"}},{start:.3f});')
            if hard: ops.append(f'tl.set("{sel}",{{opacity:0}},{end:.3f});')
            else:    ops.append(f'tl.to("{sel}",{{opacity:0,filter:"blur(8px)",duration:0.09,ease:"power1.in"}},{max(end - 0.09, start + 0.05):.3f});')
        return ops


class _Card(_Layer):
    def __init__(self, comp, f0, f1, flash_in, flash_out):
        self.f0, self.f1 = f0, f1
        super().__init__(comp, comp.uid("card"), CARD_Y, f2t(f0), f2t(f1), True)
        self.extra_html = []; self.extra_ops = []; self.flash_in, self.flash_out = flash_in, flash_out
    def __enter__(self): return self
    def __exit__(self, *a):
        c = self.c; t0, t1 = self.t0, self.t1; cid = self.id
        c.html.append(
            f'<div class="card" id="{cid}"><div class="cardbg">'
            f'<div class="sg sg1" id="{cid}a"></div><div class="sg sg2" id="{cid}b"></div>'
            f'<div class="sg sg3"></div><div class="grain"></div></div>'
            + "".join(self.extra_html) + "".join(self.html) + "</div>")
        c.ops.append(f'tl.fromTo("#{cid}",{{opacity:0,scale:1.22,filter:"blur(18px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:0.22,ease:"power3.out",immediateRender:false}},{t0:.4f});'
                     f'tl.to("#{cid}",{{opacity:0,scale:0.86,filter:"blur(16px)",duration:0.16,ease:"power2.in"}},{t1:.4f});')
        c.ops.append(f'tl.fromTo("#{cid}a",{{scale:1,x:0}},{{scale:1.07,x:18,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
        c.ops.append(f'tl.fromTo("#{cid}b",{{scale:1.05,x:0}},{{scale:1,x:-14,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
        c.ops += self._ops() + self.extra_ops
        c.cuts += [t0, t1]
        c.cardspans.append((t0, t1))
        if self.flash_in:  c.flash(t0, self.flash_in)
        if self.flash_out: c.flash(t1, self.flash_out)
    def add(self, html, ops=""):
        self.extra_html.append(html); self.extra_ops.append(ops); return self


class _Split(_Layer):
    """Écran PARTAGÉ (pubs webinaire Signé, 18/11 : « fais attention qu'on voie bien Rayan, essaie de partager ») : un panneau animé
       descend en haut de l'écran (0 -> h px) pendant que l'image de Rayan glisse vers le bas de `shift` px — son visage reste visible
       sous le panneau. Les sous-titres de la face cam sont masqués pendant le partage ; ceux du panneau (k.emph / k.norm) sont posés
       dans le panneau (y absolu, ~cap_y). Ajout pur : aucune pub existante ne l'appelle."""
    def __init__(self, comp, t0, t1, shift, h, cap_y, edge):
        super().__init__(comp, comp.uid("split"), cap_y, t0, t1, True)
        self.shift, self.h, self.edge = shift, h, edge
        self.extra_html = []; self.extra_ops = []
    def __enter__(self): return self
    def __exit__(self, *a):
        c = self.c; t0, t1 = self.t0, self.t1; cid = self.id; h = self.h; e = self.edge
        c.html.append(
            f'<div class="split" id="{cid}"><div class="splitbg" id="{cid}bg" style="height:{h}px;'
            f'-webkit-mask-image:linear-gradient(to bottom,#000 0,#000 {h - e}px,transparent {h}px);'
            f'mask-image:linear-gradient(to bottom,#000 0,#000 {h - e}px,transparent {h}px)">'
            f'<div class="spgrid" id="{cid}g"></div><div class="spglow"></div><div class="sg spsg" id="{cid}a"></div></div>'
            f'<div class="spline" id="{cid}ln" style="top:{h - 30:.0f}px"></div>'
            + "".join(self.extra_html) + "".join(self.html) + "</div>")
        d_in, d_out = 0.42, 0.34
        c.ops.append(f'tl.set("#{cid}",{{opacity:1}},{t0 - 0.06:.4f});'
                     f'tl.fromTo("#{cid}bg",{{y:-{h + 40}}},{{y:0,duration:{d_in},ease:"power3.out",immediateRender:false}},{t0 - 0.06:.4f});'
                     f'tl.fromTo("#{cid}ln",{{scaleX:0,opacity:0}},{{scaleX:1,opacity:1,duration:0.5,ease:"power2.out",immediateRender:false}},{t0 + 0.12:.4f});'
                     f'tl.fromTo("#cam",{{y:0}},{{y:{self.shift},duration:{d_in},ease:"power3.inOut",immediateRender:false}},{t0 - 0.08:.4f});'
                     f'tl.to("#{cid}ln",{{opacity:0,duration:0.12}},{t1 - d_out:.4f});'
                     f'tl.to("#{cid}bg",{{y:-{h + 40},duration:{d_out},ease:"power3.in"}},{t1 - d_out:.4f});'
                     f'tl.to("#cam",{{y:0,duration:{d_out + 0.04},ease:"power3.inOut"}},{t1 - d_out:.4f});'
                     f'tl.set("#{cid}",{{opacity:0}},{t1 + 0.02:.4f});')
        c.ops.append(f'tl.fromTo("#{cid}a",{{scale:1,x:0}},{{scale:1.08,x:22,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});'
                     f'tl.fromTo("#{cid}g",{{y:0}},{{y:-40,duration:{t1 - t0:.3f},ease:"none"}},{t0:.4f});')
        c.ops += self._ops() + self.extra_ops
        c.cam.hide_captions(t0 - 0.06, t1)
        c.splits.append((t0, t1))
    def add(self, html, ops=""):
        self.extra_html.append(html); self.extra_ops.append(ops); return self


class Comp:
    def split(self, t0, t1, shift=500, h=880, cap_y=770, edge=120):
        """Écran partagé de t0 à t1 (secondes) : voir _Split. Contenu : B.…(c, k, …), sous-titres k.emph(…, y≈770)."""
        return _Split(self, t0, t1, shift, h, cap_y, edge)

    def __init__(self, ad):
        self.ad = ad
        self.words = json.load(open(f"{ad}/words.json")); self.edl = json.load(open(f"{ad}/edl.json"))
        self.nframes = sum(s["frames"] for s in self.edl["segments"]); self.dur = self.nframes / FPS
        global _MAP, _MAP_END, _EPS
        _MAP, _MAP_END = self.edl.get("timemap"), self.dur          # f2t() de plan.py passe par le resserrage des blancs
        _EPS = float(self.edl.get("cut_eps", 0.0))
        self.html, self.ops, self.sfxs, self._n = [], [], [], 0
        self.warn = []                                                   # avertissements de build (à corriger avant le rendu)
        self.sfx_duck_db = 0.0     # > 0 : les bruitages baissent d'autant de dB pendant que Rayan parle (pubs 04+ : 4, la voix reste claire)
        self.cuts = [_raw(s["f"][0]) for s in self.edl["shots"]]          # toutes les coupes image
        self.cam = _Layer(self, "cam", CAM_Y, 0, self.dur, False)
        self.music = dict(db=-32.0)
        self.splits = []                                                 # écrans partagés (pubs webinaire, 18/11)
        self.cardspans = []                                              # cartes plein écran (t0, t1) — snap_cuts les saute (19/11)

    def uid(self, p): self._n += 1; return f"{p}{self._n}"
    def t(self, i): return self.words[i]["s"]                # début du mot i
    def te(self, i): return self.words[i]["e"]

    # raccourcis vers la couche face cam
    def emph(self, *a, **k): self.cam.emph(*a, **k); return self
    def norm(self, *a, **k): self.cam.norm(*a, **k); return self
    def card(self, f0, f1, flash_in=0.85, flash_out=0.5): return _Card(self, f0, f1, flash_in, flash_out)

    def flash(self, t, strength=0.85, dur=0.36):
        fid = self.uid("fl"); self.html.append(f'<div class="flash" id="{fid}"></div>')
        self.ops.append(f'tl.fromTo("#{fid}",{{opacity:{strength}}},{{opacity:0,duration:{dur},ease:"power2.out",immediateRender:false}},{t:.4f});')
    def sfx(self, name, t, db=-20.0): self.sfxs.append((name, max(t, 0.0), db))
    def add(self, html, ops=""): self.html.append(html); self.ops.append(ops)

    def cam_moves(self, intro=1.18, moves=None):
        """Lent travelling avant sur chaque plan (ou arrière pour un plan large) + zoom d'intro."""
        moves = moves or {}
        for i, sh in enumerate(self.edl["shots"]):
            a, b = _raw(sh["f"][0]), _raw(sh["f"][1]); d = b - a
            s0, s1 = moves.get(i, (1.0, min(1.0 + 0.011 * d, 1.045)))
            if sh.get("zoom") == "wide" and i not in moves: s0, s1 = 1.075, 1.0
            if i == 0 and intro:
                self.ops.append(f'tl.fromTo("#camwrap",{{scale:{intro}}},{{scale:{s0 + (s1 - s0) * 0.45 / d:.4f},duration:0.45,ease:"power3.out",immediateRender:false}},0);')
                self.ops.append(f'tl.to("#camwrap",{{scale:{s1},duration:{d - 0.452:.3f},ease:"none"}},0.45);')
            else:
                self.ops.append(f'tl.fromTo("#camwrap",{{scale:{s0}}},{{scale:{s1},duration:{d - 0.002:.4f},ease:"none",immediateRender:false}},{a:.4f});')

    def snap_cuts(self, scale=1.065, dur=0.22, db=-9.0, skip=()):
        """SNAP ZOOM sur chaque changement de plan visible (Signé 19/11 : « rends le tout plus dynamique, y a plein de mauvais cuts ») :
           le nouveau plan entre légèrement plus serré et se pose en 0,22 s — la coupe devient un geste voulu (et cache le saut de
           prise). Couche #snap à part (punch / travelling / écran partagé intacts). Sautés : coupes sous une carte, à moins de 0,3 s
           d'une entrée / sortie d'écran partagé (son propre mouvement), plans trop courts. Un « cutzoom » discret, sauf bruitage voisin.
           À appeler APRÈS avoir posé les cartes, écrans partagés et bruitages."""
        cuts = sorted(set(_raw(sh["f"][0]) for sh in self.edl["shots"][1:]))
        ends = cuts[1:] + [self.dur]; n = 0
        for t, nxt in zip(cuts, ends):
            if any(skip_t - 0.05 <= t <= skip_t + 0.05 for skip_t in skip): continue
            if any(a - 0.05 <= t <= b + 0.05 for a, b in self.cardspans): continue
            if any(abs(t - a) < 0.3 or abs(t - b) < 0.3 for a, b in self.splits): continue
            if nxt - t < dur + 0.08: continue
            self.ops.append(f'tl.fromTo("#snap",{{scale:{scale}}},{{scale:1,duration:{dur},ease:"power3.out",immediateRender:false}},{t:.4f});')
            if not any(abs(z[1] - t) < 0.12 for z in self.sfxs): self.sfx("cutzoom", t, db)
            n += 1
        return n

    def voile(self, t0, t1, blur=24, lum=0.5, sfx=True):
        """VOILE (Signé 19/11 : « regarde toutes les images où il ne regarde pas la caméra ») : l'image de Rayan passe en flou foncé de t0 à
           t1 (entrée 0,14 s, sortie 0,18 s) — on ne voit plus ses yeux quand il lit son texte ; sous-titres et animations restent nets
           par-dessus (couche #flou, sous tout le reste). Jamais d'image figée."""
        # filtre COUPÉ hors des voiles (« none ») : un filtre laissé actif, même à 0 px, ralentit beaucoup le rendu (pub 18 : 1 i/s)
        if not getattr(self, "_flou_init", False):
            self.ops.append('tl.set("#flou",{filter:"none"},0);'); self._flou_init = True
        # le flou est COMPLET dès t0 (il monte dans les 0,1 s d'avant : pub 23, une image nette au début du regard)
        a0 = max(0.0, t0 - 0.10)
        self.ops.append(f'tl.set("#flou",{{filter:"blur(0px) brightness(1)"}},{max(0.0, a0 - 0.001):.4f});'
                        f'tl.to("#flou",{{filter:"blur({blur}px) brightness({lum})",duration:{t0 - a0:.2f},ease:"power2.out"}},{a0:.4f});'
                        f'tl.to("#flou",{{filter:"blur(0px) brightness(1)",duration:0.16,ease:"power2.inOut"}},{t1:.4f});'
                        f'tl.set("#flou",{{filter:"none"}},{t1 + 0.17:.4f});')
        if sfx and not any(abs(z[1] - t0) < 0.15 for z in self.sfxs): self.sfx("swoosh", t0, -8)
        self.voiles = getattr(self, "voiles", []) + [(t0, t1)]

    def voiles_auto(self, fichier=None, marge=0.15, mini=0.5, fusion=0.3, logo_fin=None):
        """Voiles posés sur tous les regards hors caméra visibles de <pub>/regards_detail.json (pub Rayan/outils/regards_detail.py, mesuré
           sur la bande caméra SANS image figée) : [t0 − marge, t1 + marge], au moins `mini` s, regards voisins (< fusion s) réunis, rien sous
           une carte. Si le dernier voile touche la fin : logo Signé au centre (écran de fin flouté)."""
        import json as _j, os as _o
        f = fichier or f"{self.ad}/regards_detail.json"
        if not _o.path.exists(f): self.warn.append(f"voiles_auto : {f} absent"); return 0
        R = sorted((max(0.0, r["t0"] - marge), min(self.dur, r["t1"] + marge)) for r in _j.load(open(f)))
        R = [(a, max(b, a + mini)) for a, b in R]
        M = []
        for a, b in R:
            if any(c0 - 0.05 <= a and b <= c1 + 0.05 for c0, c1 in self.cardspans): continue
            if M and a - M[-1][1] < fusion: M[-1] = (M[-1][0], max(M[-1][1], b))
            else: M.append((a, b))
        if M and M[-1][1] >= self.dur - 1.0: M[-1] = (M[-1][0], self.dur + 0.2)   # dernier voile à moins d'1 s de la fin : jusqu'au bout (+ logo)
        for a, b in M:
            # un voile ne déborde pas dans une carte (la carte cache déjà)
            for c0, c1 in self.cardspans:
                if a < c0 < b: b = max(a + 0.3, c0)
                if a < c1 < b: a = min(b - 0.3, c1)
            self.voile(a, min(b, self.dur))
        if logo_fin and M and M[-1][1] >= self.dur - 0.05:
            t = max(M[-1][0], self.dur - 1.2)
            lid = self.uid("vlogo")
            self.html.append(f'<img class="vlogo" id="{lid}" src="{logo_fin}"/>')
            self.ops.append(f'tl.fromTo("#{lid}",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(1.8)",immediateRender:false}},{t + 0.05:.4f});')
        return len(M)

    def punch(self, t, scale=1.09, sfx=True, db=0.0):
        """Zoom « punch » sur un mot fort : saut rapide vers l'avant, tenu jusqu'à la coupe suivante."""
        nxt = min([c for c in self.cuts if c > t + 0.05] + [self.dur])
        self.ops.append(f'tl.fromTo("#punch",{{scale:1}},{{scale:{scale},duration:0.14,ease:"power3.out",immediateRender:false}},{t:.3f});'
                        f'tl.set("#punch",{{scale:1}},{nxt:.4f});')
        if sfx: self.sfx("punch", t + 0.05, db)

    # ------------------------------------------------------------------ sortie
    def build(self):
        ad = self.ad; os.makedirs(f"{ad}/assets", exist_ok=True)
        kit = os.path.dirname(os.path.abspath(__file__))
        for src, dst in (("fonts/Montserrat.ttf", "Montserrat.ttf"), ("fonts/Montserrat-Italic.ttf", "Montserrat-Italic.ttf"),
                         ("img/signe-white.png", "signe-white.png"), ("vendor/gsap.min.js", "gsap.min.js")):
            shutil.copyfile(f"{kit}/{src}", f"{ad}/assets/{dst}")
        ops = self.ops + self.cam._ops()
        # garde-fou : un fromTo dont l'état de départ est VISIBLE s'affiche dès le début de la vidéo (GSAP rend le « from » tout de
        # suite) -> petits éléments parasites à l'écran. Il lui faut immediateRender:false (cf. les ronds de l'épingle, pubs 01-03).
        for m in re.finditer(r'tl\.fromTo\("([^"]+)",\{([^{}]*)\},\{([^{}]*)\},([\d.]+)\)', "".join(ops)):
            op = re.search(r'opacity:([\d.]+)', m.group(2))
            if op and float(op.group(1)) > 0 and float(m.group(4)) > 0.05 and "immediateRender:false" not in m.group(3):
                self.warn.append(f'{m.group(1)} : visible avant son animation (à {m.group(4)} s) -> ajouter immediateRender:false')
        # garde-fou : le moteur de rendu ne connaît pas tl.call() (« tl.call is not a function ») -> tout le script tombe et la vidéo
        # sort sans un seul sous-titre (pub 09 v1). Changer un texte = superposer deux textes et jouer sur l'opacité.
        if "tl.call(" in "".join(ops): self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        css = open(f"{kit}/style.css").read(); d = f"{self.dur:.4f}"
        html = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Montserrat.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="preload" href="assets/Montserrat-Italic.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>
{css}
</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="shake">
  <div id="punch"><div id="snap"><div id="flou"><div id="camwrap"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video></div></div></div></div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="scrim"></div>
  <div id="fontwarm"><span style="font-weight:600">a</span><span style="font-weight:800">a</span><span style="font-weight:800;font-style:italic">a</span><span style="font-weight:500">a</span></div>
  {''.join(self.cam.html)}
  {''.join(self.html)}
  </div>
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
        open(f"{ad}/index.html", "w").write(html)
        self._mix()
        print(f"composition : {ad}/index.html  ({self.nframes} images, {self.dur:.2f}s, {len(ops)} animations, {len(self.sfxs)} sons)")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun élément parasite, aucun sous-titre trop bref")

    def _mix(self, music=None, out_name="mix.wav"):
        """Voix + bruitages (kit/sfxlib) + musique (kit/musicbed). music = dict(track, start, under_voice_db, breaks, boost)."""
        import sfxlib, musicbed, subprocess
        ad = self.ad; SR = sfxlib.SR; n = int(self.dur * SR); sfxlib.reset()
        w = wave.open(f"{ad}/assets/voice.wav"); v = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
        if w.getnchannels() == 2: v = v.reshape(-1, 2).mean(1)
        v = np.pad(v, (0, max(0, n - len(v))))[:n]
        out = np.stack([v, v], 1); fx = np.zeros(n)
        for name, t, db in sorted(self.sfxs, key=lambda z: z[1]):
            x, off = sfxlib.render(name, db); i = int(t * SR) - off
            if i < 0: x = x[-i:]; i = 0
            x = x[: max(0, n - i)]; fx[i:i + len(x)] += x
        if self.sfx_duck_db:                                           # la voix d'abord : bruitages atténués sous la parole, pleins dans les silences
            ve = musicbed.env_follow(v, att=0.01, rel=0.18)
            fx *= 10 ** (-np.clip((ve + 45) / 15, 0, 1) * self.sfx_duck_db / 20)
        out += fx[:, None]
        m = music if music is not None else self.music
        if m and m.get("track"):
            out += musicbed.bed(v, self.dur, m["track"], m["start"], under_voice_db=m.get("under_voice_db", 13), duck_db=m.get("duck_db", 4),
                                breaks=m.get("breaks", ()), boost=m.get("boost", ()), fade_out=m.get("fade_out", 1.4),
                                fade_in=m.get("fade_in", 0.25), fade_from=m.get("fade_from"), creux=m.get("creux", ()),
                                aigus_sous_voix_db=m.get("aigus_sous_voix_db", 0.0), aigus_fc=m.get("aigus_fc", 1200))
        out /= max(1.0, np.abs(out).max() / 0.5)                       # marge : aucun écrêtage avant le mastering
        tmp = f"{ad}/build/mix_pre.f32"; os.makedirs(f"{ad}/build", exist_ok=True)
        out.astype(np.float32).tofile(tmp)
        # mastering : niveau ramené à -14 LUFS (norme réseaux), limiteur à crête vraie -1,5 dB
        pre = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp]
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *pre, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
        import re as _re
        I = float(_re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])
        gain = -14.0 - I
        subprocess.run(["ffmpeg", "-v", "error", "-y", *pre, "-af",
                        f"volume={gain:.2f}dB,alimiter=limit=0.80:attack=2:release=50:level=disabled,aresample=192000,alimiter=limit=0.84:level=disabled,aresample=48000",
                        "-c:a", "pcm_s24le", f"{ad}/assets/{out_name}"], check=True)

    def mix_versions(self, versions):
        """Fabrique une bande-son par musique : assets/mix_<nom>.wav (la vidéo reste la même)."""
        for name, m in versions.items():
            self._mix(m, f"mix_{name}.wav"); print("  bande-son", name, "->", f"{self.ad}/assets/mix_{name}.wav")
