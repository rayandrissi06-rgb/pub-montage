#!/usr/bin/env python3
"""Moteur de montage repris de Jordan pour les pubs de l'agence d'avocats (or #F2C04E au lieu du jaune ; cartes : cartes.py) — format du tournage : face caméra assis, décor « podcast » (micro, bureau en
   bois, applique ronde), filmé à la VERTICALE par deux caméras synchronisées (face / trois-quarts). Donc :
   - image PLEIN CADRE 1080×1920 (pas de bande sur noir : le cadre vertical natif et le décor sont l'atout du tournage) ;
   - réalisation à deux caméras : chaque raccord (reprise retirée, silence coupé) tombe sur un changement d'angle ou de valeur de
     plan -> aucun « saut d'image » ; léger travelling avant sur les plans longs ;
   - sous-titres par petits groupes (1 à 3 mots), mots qui apparaissent au moment où ils sont dits, Inter ExtraBold blanc avec ombre,
     sous le visage (sur le torse) et au-dessus de l'interface Instagram / Meta (y < 1540) ; mots-clés en gros et en couleur
     (règle de Reis : le mot-clé du CTA en gros et d'une autre couleur) ;
   - aucune marque à l'écran (règle webserve), peu de bruitages, musique sous la voix, −14 LUFS.
   Hérite de kit/compose.Comp : mots (words.json), coupes (edl.json + resserrage), bruitages, musiques (mix_versions), mastering.
       c = CompJ(VID); c.captions(cle=[…]); c.push(t0, t1); c.build(); c.mix_versions(VERSIONS)"""
import os, re, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
import compose

W, H, FPS = 1080, 1920, 30
KIT = os.path.dirname(os.path.abspath(__file__))
CAP_Y = 1180                    # centre des sous-titres : sur la poitrine (t-shirt noir) ; à 1265 ils tombaient sur ses genoux en jean clair (plan large)

CSS = """
@font-face { font-family: "Inter"; src: url("assets/Inter.ttf") format("truetype"); font-weight: 100 900; font-style: normal; }
html, body { margin: 0; padding: 0; background: #000; width: 1080px; height: 1920px; overflow: hidden; }
#root { position: relative; width: 1080px; height: 1920px; background: #000; overflow: hidden; }
#punch, #push { position: absolute; inset: 0; transform-origin: 50% 38%; }
#cam { display: block; width: 1080px; height: 1920px; object-fit: cover; }
#caps { position: absolute; left: 0; width: 1080px; height: 0; }
#caps .pg { position: absolute; left: 60px; width: 960px; top: 0; transform: translateY(-50%); text-align: center; opacity: 0;
            font-family: "Inter", sans-serif; font-weight: 800; font-size: 62px; line-height: 1.08; letter-spacing: -0.005em;
            color: #fff; text-transform: uppercase;
            text-shadow: 0 3px 14px rgba(0,0,0,.55), 0 0 3px rgba(0,0,0,.6), 0 1px 1px rgba(0,0,0,.5); }
#caps .pg .w { display: inline-block; }
#caps .pg .w.cle { color: #F2C04E; font-size: 1.32em; }
#caps .pg .w.hl { color: #F2C04E; }
#fontwarm { position: absolute; left: 0; top: 0; opacity: 0; font-family: "Inter", sans-serif; }
"""


def word_text(w):
    """mot affiché : sans ponctuation finale (sauf ? et ! utiles au sens), apostrophes typographiques"""
    w = re.sub(r"[.,;:…»«\"]+$", "", w.strip()); w = re.sub(r"^[«\"]+", "", w)
    return w.replace("'", "’")


class CompJ(compose.Comp):
    def __init__(self, vid, hold=0.35):
        super().__init__(vid)
        self.hold = hold; self.pages = []; self.moves = []; self.css_extra = ""

    FAIBLES = set("le la les l' un une des de du d' à au aux en et ou ni mais ma ta sa mon ton son mes tes ses ce ces cet cette qui que "
                  "qu' je tu il elle on nous vous ils j' t' s' n' m' ne si sur dans par pour avec sans quel quelle quels quoi "
                  "est c'est très plus te me se nous vous leur y n'y n'as n'a n'ai n'est votre vos notre nos leurs".split())   # (2026-11-03 : « VOTRE » seul)   # (2026-10-20 : « TU TE », « MAIS TU N'AS »)

    def paginate(self, i0=0, i1=None, cle=(), hl=(), max_chars=21, hard_chars=23, **_):
        """découpe les mots en pages : coupure OBLIGATOIRE aux ponctuations, aux pauses (> 0,25 s), aux coupes du montage et autour
           d'un mot-clé (plus gros, seul) ; entre deux coupures obligatoires, découpage OPTIMAL (programmation dynamique) :
           2-3 mots par page, ≤ max_chars caractères (jamais > hard_chars), jamais un petit mot en fin de page (« LANCER MA »),
           pas de mot orphelin, pas de page trop brève (< 0,35 s)."""
        ws = self.words; i1 = len(ws) - 1 if i1 is None else i1
        cuts = sorted(self.cuts)
        low = lambda k: word_text(ws[k]["w"]).lower().replace("’", "'")
        txt = lambda k: word_text(ws[k]["w"])
        spans, cur = [], []
        for i in range(i0, i1 + 1):
            if cur:
                prev = ws[cur[-1]]
                # (un changement d'angle ne coupe pas le sous-titre : la parole continue)
                debut_phrase = (re.match(r"[A-ZÀ-Ý][a-zà-ÿ’']", ws[i]["w"]) is not None          # « …construit ça | Tu voudrais »
                                and low(cur[-1]) not in self.FAIBLES and low(cur[-1]) != "maître")   # (pas « le quotidien de | Julien », ni « Maître | Daniel »)
                ponct = re.search(r"[.,;:?!…]$", prev["w"]) is not None
                if ponct and len(cur) == 1 and prev["w"].endswith(",") and ws[i]["s"] - ws[cur[0]]["s"] < 0.35:
                    ponct = False                     # « Puis, | nous » : un mot-virgule dit d'un souffle reste avec la suite (0,03 s sinon)
                if (ponct or ws[i]["s"] - prev["e"] > 0.25 or i in cle or cur[-1] in cle
                        or debut_phrase):
                    spans.append(cur); cur = []
            cur.append(i)
        if cur: spans.append(cur)

        def cost(ch, nxt_start):
            n = len(ch); chars = sum(len(txt(k)) for k in ch) + n - 1
            if chars > 30: return 1e9
            c = 18 if chars > hard_chars else 6 if chars > max_chars else 0      # > 23 : deux lignes, seulement plutôt qu'un mot éclair
            c += {1: 0 if ch[0] in cle else 3, 2: 0, 3: 0, 4: 1.5}.get(n, 4 + 2 * (n - 5))
            if low(ch[-1]) in self.FAIBLES: c += 8
            if n == 1 and low(ch[0]) in self.FAIBLES: c += 8                       # un petit mot seul à l'écran
            if re.fullmatch(r"[0-9][0-9 ,.]*", txt(ch[-1])): c += 8                 # « 8 | ANS » : un nombre ne finit pas une page
            if ch[-1] in hl and ch[-1] + 1 in hl and ch[-1] + 1 <= i1: c += 10      # deux mots-clés qui se suivent restent ensemble
            if nxt_start - ws[ch[0]]["s"] < 0.35: c += 6
            if nxt_start - ws[ch[0]]["s"] < 0.30: c += 20                           # « PAS » seul 0,23 s : jamais sous 0,3 s
            return c

        pages = []
        for sp in spans:
            n = len(sp); best = [0.0] + [1e18] * n; arg = [0] * (n + 1)
            for k in range(1, n + 1):
                for j in range(max(0, k - 6), k):
                    nxt = ws[sp[k]]["s"] if k < n else (ws[sp[-1] + 1]["s"] if sp[-1] + 1 < len(ws) else ws[sp[-1]]["e"] + 0.3)   # (la page suivante la chasse)
                    v = best[j] + cost(sp[j:k], nxt)
                    if v < best[k]: best[k], arg[k] = v, j
            out, k = [], n
            while k > 0: out.append(sp[arg[k]:k]); k = arg[k]
            pages += out[::-1]
        return pages

    def captions(self, i0=0, i1=None, pages=None, cle=(), hl=(), text=None, **kw):
        """pages imposées (listes d'indices) ou calculées ; cle = indices des mots EN GROS et en couleur (seuls sur leur page) ;
           hl = indices des mots seulement en couleur (mots forts d'une phrase) ; text = {i: texte affiché}"""
        cle = set(cle); hl = set(hl); text = text or {}
        for p in (pages or self.paginate(i0, i1, cle=cle, hl=hl, **kw)):
            self.pages.append(dict(ids=list(p), cle=cle, hl=hl, text=text))
        return self

    def push(self, t0, t1, s0=1.0, s1=1.04):
        """lent travelling avant (zoom s0 -> s1) sur la plage t0-t1 ; revient à 1 à t1"""
        self.moves.append(f'tl.fromTo("#push",{{scale:{s0}}},{{scale:{s1},duration:{t1 - t0:.3f},ease:"none",immediateRender:false}},{t0:.3f});'
                          f'tl.set("#push",{{scale:1}},{t1:.3f});')

    def build(self):
        vid = self.ad; os.makedirs(f"{vid}/assets", exist_ok=True); ws = self.words
        shutil.copyfile(f"{ROOT}/webserve/kit_ws/fonts/Inter.ttf", f"{vid}/assets/Inter.ttf")
        shutil.copyfile(f"{ROOT}/kit/vendor/gsap.min.js", f"{vid}/assets/gsap.min.js")
        d = f"{self.dur:.4f}"; html, ops = [], []
        pages = sorted(self.pages, key=lambda p: ws[p["ids"][0]]["s"])
        for k, p in enumerate(pages):
            ids = p["ids"]; start = ws[ids[0]]["s"]
            nxt = ws[pages[k + 1]["ids"][0]]["s"] if k + 1 < len(pages) else self.dur
            end = min(nxt, ws[ids[-1]]["e"] + self.hold, self.dur)
            txt = " ".join(word_text(ws[i]["w"]) for i in ids)
            if end - start < 0.3: self.warn.append(f'sous-titre « {txt} » visible {end - start:.2f} s (à {start:.2f} s)')
            if len(txt) > 24 and not (set(ids) & p["cle"]): self.warn.append(f'sous-titre long « {txt} » ({len(txt)} caractères, à {start:.2f} s)')
            spans = " ".join(f'<span class="w{" cle" if i in p["cle"] else " hl" if i in p["hl"] else ""}">{p["text"].get(i, word_text(ws[i]["w"]))}</span>' for i in ids)
            html.append(f'<div class="pg" id="p{k}">{spans}</div>')
            # la page entière arrive d'un bloc sur son 1er mot (petit « pop »), reste jusqu'à la page suivante
            big = bool(set(ids) & p["cle"])
            ops.append(f'tl.fromTo("#p{k}",{{opacity:0,scale:{1.25 if big else 0.9}}},{{opacity:1,scale:1,duration:{0.16 if big else 0.08},'
                       f'ease:"{"back.out(2)" if big else "power2.out"}",immediateRender:false}},{start:.3f});')
            ops.append(f'tl.set("#p{k}",{{opacity:0}},{end:.3f});')
        ops = self.moves + ops + self.ops
        if "tl.call(" in "".join(ops): self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        for m in re.finditer(r'tl\.fromTo\("([^"]+)",\{([^{}]*)\},\{([^{}]*)\},([\d.]+)\)', "".join(ops)):
            op = re.search(r'opacity:([\d.]+)', m.group(2))
            if op and float(op.group(1)) > 0 and float(m.group(4)) > 0.05 and "immediateRender:false" not in m.group(3):
                self.warn.append(f'{m.group(1)} : visible avant son animation (à {m.group(4)} s) -> ajouter immediateRender:false')
        page = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Inter.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>{CSS}{self.css_extra}</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="punch"><div id="push"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video></div></div>
  <div id="caps" style="top:{CAP_Y}px">{''.join(html)}</div>
  {''.join(self.html)}
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="fontwarm"><span style="font-weight:800">a</span></div>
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
        n_words = sum(len(p["ids"]) for p in pages)
        print(f"composition : {vid}/index.html  ({self.dur:.2f}s, {len(pages)} sous-titres, {n_words}/{len(ws)} mots, {len(self.sfxs)} sons)")
        if n_words != len(ws): self.warn.append(f"{len(ws) - n_words} mot(s) sans sous-titre")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun sous-titre trop bref, aucun élément visible avant son animation")
