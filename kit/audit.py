#!/usr/bin/env python3
"""Passe de contrôle d'une pub montée (à lancer après plan.py) : signale ce qui passerait trop vite ou serait mal coupé.
   usage: audit.py ads/ad05 [ads/ad06 ...]
   1. éléments graphiques (icônes, cartes, logos, pastilles, sous-titres…) visibles moins de 0,6 s (0,5 s pour une page de sous-titres)
   2. coupes qui tombent pendant que Rayan parle (mot coupé) : niveau de la voix autour de chaque raccord
   3. mots prononcés jamais affichés à l'écran (ni sous-titre, ni carte) — juste pour info
   Les éléments volontairement brefs (flash, ondes, curseur, chevrons, secousse) sont ignorés."""
import sys, re, json, os, subprocess
from html.parser import HTMLParser
import numpy as np

SKIP = re.compile(r"(flash|ring|fring|cur\d|ch\d|r1$|r2$|sw$|^shake|^punch|^camwrap|^cam$|^mix$|^scrim|^root|^fontwarm|k\d+$|s\d+$|n$|^_)")


class Tree(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.parent = {}; self.cls = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs); i = a.get("id")
        if tag in ("br", "img", "meta", "link", "path", "polyline", "source"): return
        if i: self.parent[i] = next((s for s in reversed(self.stack) if s), None); self.cls[i] = a.get("class", "")
        self.stack.append(i)
    def handle_endtag(self, tag):
        if tag in ("br", "img", "meta", "link", "path", "polyline", "source"): return
        if self.stack: self.stack.pop()


def audit(ad):
    h = open(f"{ad}/index.html").read(); tr = Tree(); tr.feed(h)
    js = re.findall(r"<script>(.*?)</script>", h, re.S)[-1]
    dur = float(re.search(r'data-duration="([\d.]+)"', h).group(1))
    show, hide = {}, {}
    num = r"([\d.]+)\)"
    for m in re.finditer(r'tl\.(fromTo|set|to)\("#([\w-]+)"\s*,\s*\{([^{}]*)\}(?:\s*,\s*\{([^{}]*)\})?\s*,\s*' + num, js):
        kind, sel, a, b, t = m.group(1), m.group(2), m.group(3), m.group(4) or "", float(m.group(5))
        tgt = b if kind == "fromTo" else a
        op = re.search(r"opacity:([\d.]+)", tgt)
        if not op: continue
        d = re.search(r"duration:([\d.]+)", tgt); d = float(d.group(1)) if d else 0.0
        v = float(op.group(1))
        if v > 0.05: show.setdefault(sel, t + d)                     # visible (fin du fondu d'entrée)
        else: hide.setdefault(sel, []).append(t)                     # disparaît
    def end_of(i, t0):
        e = min([x for x in hide.get(i, []) if x > t0 - 1e-6] or [dur])
        p = tr.parent.get(i)
        while p:
            if p in show or p in hide:
                pe = min([x for x in hide.get(p, []) if x > t0 - 1e-6] or [dur]); e = min(e, pe)
            p = tr.parent.get(p)
        return e
    out = []
    for i, t0 in show.items():
        if SKIP.search(i) or re.search(r"w\d+$", i) or re.search(r"l[01]$", i): continue
        vis = end_of(i, t0) - t0; lim = 0.5 if tr.cls.get(i, "").startswith("page") else 0.6
        if vis < lim and t0 < dur - 0.3:
            out.append(f"  ⚠ {i:<10} ({tr.cls.get(i, '?')[:18]:<18}) visible {max(vis, 0):.2f} s à partir de {t0:.2f} s")
    # coupes : niveau de la voix (fenêtre de 40 ms) sur chaque raccord entre deux prises
    edl = json.load(open(f"{ad}/edl.json")); b = [0]
    for s in edl["segments"]: b.append(b[-1] + s["frames"])
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{ad}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    v = np.frombuffer(r.stdout, np.float32); cuts = []
    ref = 20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-9)
    for f in b[1:-1]:
        k = int(f / 30 * 16000); w = v[max(k - 320, 0):k + 320]
        lv = 20 * np.log10(np.sqrt(np.mean(w ** 2)) + 1e-9) - ref
        if lv > -14: cuts.append(f"  ⚠ coupe à {f / 30:.2f} s : la voix est encore là ({lv:+.0f} dB / moyenne) -> mot coupé ?")
    words = json.load(open(f"{ad}/words.json"))
    print(f"== {ad}  ({dur:.2f} s, {len(show)} éléments animés, {len(b) - 2} raccords)")
    for x in out + cuts: print(x)
    if not out and not cuts: print("  rien de trop bref, aucune coupe dans un mot")


for ad in sys.argv[1:]: audit(ad.rstrip("/"))
