#!/usr/bin/env python3
"""Moteur de montage du style Kart (analyse/style_reference.md) : la bande image (assets/cam.mp4, fabriquée par bake.py) plein cadre,
   des SOUS-TITRES élégants (serif fine, phrase par morceaux de 3 à 7 mots, fondu court, sur un dégradé discret en bas), des CARTONS
   typographiques (« étiquette espacée / filet / titre serif », sur l'image floutée et assombrie par bake.py), le vrai LOGO Kart et un
   CARTON DE FIN (logo + « APPLY BELOW »). Aucune icône, aucun zoom punch, aucun flash : la retenue est le style.
   Reprend du kit Signé (kit/compose.py) : mots (words.json), mixage voix + bruitages + musiques, mastering -14 LUFS, garde-fous.

   Dans plan.py :
       c = CompR(PUB, edl)                     # edl = {"fps", "segments", "shots"} : écrit edl.json
       c.say(7, 9)                             # sous-titre : mots 7 à 9 (texte du script)
       c.card(t0, t1, label="DUBAI", title="Prime Minister's Office")
       c.logo(t0, t1)  ;  c.end(t0, ...)       # logo Kart ; carton de fin
       c.build() ; c.mix_versions(VERSIONS)    # puis bake.py (la bande image, avec les voiles des cartons)"""
import json, os, re, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
import compose

W, H, FPS = 1080, 1920, 30
KIT = os.path.dirname(os.path.abspath(__file__))
LOGO_W = f"{ROOT}/Zhamed rawy/kart group /Kart Group - Logo/White Logo/Kart Group Logo - white with Group.png"
CAP_Y = 1352                       # haut des sous-titres (≈ 1380-1440 au centre : au-dessus de la zone Meta, y < 1540)


def shown(w):
    """mot affiché dans un sous-titre : tel que dans le script, sans le tiret ni les points de suspension de fin"""
    return re.sub(r"[…]+$", "", w).replace("'", "’")


class CompR(compose.Comp):
    def __init__(self, pub, edl):
        json.dump(edl, open(f"{pub}/edl.json", "w"), ensure_ascii=False, indent=1)
        super().__init__(pub)
        self.caps, self.cards, self.veils = [], [], []
        self.extra_html, self.extra_ops = [], []

    # ---- sous-titres -------------------------------------------------------------------------------------------------------
    def say(self, i0, i1, text=None):
        t = text or " ".join(shown(self.words[i]["w"]) for i in range(i0, i1 + 1))
        t = re.sub(r"[.,;:—]+$", "", t)                          # pas de ponctuation en fin de sous-titre
        self.caps.append((i0, i1, t)); return self

    # ---- cartons -----------------------------------------------------------------------------------------------------------
    def card(self, t0, t1, label=None, title=None, sub=None, lines=None, y=780, size=96, veil=0.85, label_after=False, italic=False, t_label=None,
             tdur=1.2, out=0.45, veil_from=None):
        """carton au centre : étiquette (capitales espacées), filet, titre (serif fine). lines = [(texte, instant)] : titres qui
           arrivent l'un après l'autre (sur leurs mots). veil : force du flou + assombrissement de l'image dessous (0 = aucun).
           label="" : filet seul ; t_label : l'étiquette arrive sur son mot (sinon avec le carton).
           tdur : durée d'apparition des titres (cartons courts : 0,6) ; out : durée du fondu de sortie ; veil_from : début du voile
           (carton posé sur une coupe : t0 + 0,35, pour que le plan d'avant ne se floute pas). Alerte si un titre ou l'étiquette reste
           moins d'1 s entièrement affiché."""
        cid = self.uid("cd")
        lab = f'<div class="lab" id="{cid}l">{label}</div>' if label else ""
        rule = f'<div class="rule" id="{cid}r"></div>' if label is not None else ""
        tits = [(title, t0 + min(0.25, tdur / 4))] if title else []
        tits += [(txt, t) for txt, t in (lines or [])]
        body = "".join(f'<div class="tit{" it" if italic else ""}" id="{cid}t{k}" style="font-size:{size}px">{txt}</div>' for k, (txt, _) in enumerate(tits))
        subh = f'<div class="sub" id="{cid}s">{sub[0]}</div>' if sub else ""
        order = (body + rule + lab) if label_after else (lab + rule + body)
        self.extra_html.append(f'<div class="card" id="{cid}" style="top:{y}px">{order}{subh}</div>')
        o = [f'tl.set("#{cid}",{{opacity:1}},{t0:.3f});']
        if label: o.append(f'tl.fromTo("#{cid}l",{{opacity:0,y:12}},{{opacity:0.92,y:0,duration:0.8,ease:"power2.out"}},{t_label or t0:.3f});')
        if label is not None:
            o.append(f'tl.fromTo("#{cid}r",{{scaleX:0}},{{scaleX:1,duration:0.9,ease:"power3.out"}},{t0 + 0.15:.3f});')
        for k, (txt, t) in enumerate(tits):
            o.append(f'tl.fromTo("#{cid}t{k}",{{opacity:0,y:16,letterSpacing:"0.09em"}},'
                     f'{{opacity:1,y:0,letterSpacing:"0.01em",duration:{tdur},ease:"power2.out"}},{t:.3f});')
            if t1 - out - (t + tdur) < 1.0: self.warn.append(f'carton « {re.sub("<[^>]+>", " ", txt)} » : titre entièrement affiché '
                                                       f'{t1 - out - (t + tdur):.2f} s seulement (au moins 1 s)')
        if sub: o.append(f'tl.fromTo("#{cid}s",{{opacity:0,y:10}},{{opacity:0.95,y:0,duration:0.9,ease:"power2.out"}},{sub[1]:.3f});')
        if label and t1 - out - ((t_label or t0) + 0.8) < 1.0:
            self.warn.append(f'carton « {label} » : étiquette entièrement affichée {t1 - out - ((t_label or t0) + 0.8):.2f} s seulement')
        if t1 < self.dur - 0.05: o.append(f'tl.to("#{cid}",{{opacity:0,duration:{out},ease:"power1.in"}},{t1 - out:.3f});')
        self.extra_ops.append("".join(o)); self.cards.append((t0, t1))
        if veil: self.veils.append([round(veil_from if veil_from is not None else t0 - 0.1, 3), round(t1 - 0.5, 3), veil])   # le voile finit avec le carton
        return self

    def logo(self, t0, t1, y=760, width=440, veil=0.0, block=False):
        """logo Kart blanc au centre ; block=True : aucun sous-titre pendant (carton de fin)"""
        lid = self.uid("lg"); x = (W - width) // 2
        self.logos = getattr(self, "logos", []) + [lid]          # un fichier par apparition (lint HyperFrames : média en double)
        self.extra_html.append(f'<img class="logo" id="{lid}" src="assets/kart_white_{lid}.png" style="top:{y}px;left:{x}px;width:{width}px"/>')
        o = f'tl.fromTo("#{lid}",{{opacity:0,scale:1.03}},{{opacity:1,scale:1,duration:0.9,ease:"power2.out"}},{t0:.3f});'
        if t1 < self.dur - 0.05: o += f'tl.to("#{lid}",{{opacity:0,duration:0.5,ease:"power1.in"}},{t1 - 0.5:.3f});'
        self.extra_ops.append(o)
        if block: self.cards.append((t0, t1))
        if veil: self.veils.append([round(t0 - 0.1, 3), round(t1 - 0.5, 3), veil])
        return self

    def end(self, t0, t_label, label, t_sub=None, sub=None, veil=0.75):
        """carton de fin : logo Kart, filet, appel en capitales espacées, phrase en italique — jusqu'à la dernière image"""
        self.logo(t0, self.dur, y=700, width=470, block=True)
        cid = self.uid("end")
        self.extra_html.append(f'<div class="card endc" id="{cid}" style="top:930px"><div class="rule" id="{cid}r"></div>'
                               f'<div class="lab big" id="{cid}l">{label}</div>'
                               + (f'<div class="sub" id="{cid}s">{sub}</div>' if sub else "") + "</div>")
        o = (f'tl.set("#{cid}",{{opacity:1}},{t0:.3f});'
             f'tl.fromTo("#{cid}r",{{scaleX:0}},{{scaleX:1,duration:0.9,ease:"power3.out"}},{t0 + 0.3:.3f});'
             f'tl.fromTo("#{cid}l",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.8,ease:"power2.out"}},{t_label:.3f});')
        if sub: o += f'tl.fromTo("#{cid}s",{{opacity:0,y:10}},{{opacity:0.95,y:0,duration:0.9,ease:"power2.out"}},{t_sub:.3f});'
        self.extra_ops.append(o)
        if veil: self.veils.append([round(t0 - 0.1, 3), round(self.dur + 1, 3), veil])
        return self

    # ---- sortie ------------------------------------------------------------------------------------------------------------
    def _cap_ops(self):
        ws = self.words; html, ops = [], []
        caps = sorted(self.caps)
        for k, (i0, i1, txt) in enumerate(caps):
            s = max(0.0, ws[i0]["s"] - 0.06)
            nxt = max(0.0, ws[caps[k + 1][0]]["s"] - 0.06) if k + 1 < len(caps) else self.dur
            e = min(nxt, ws[i1]["e"] + 0.45, self.dur)
            for c0, c1 in self.cards:                              # jamais de sous-titre sous un carton
                if c0 <= s < c1:
                    if c1 - s <= 0.45: s = c1                      # il attend la fin du carton (retard ≤ 0,45 s)
                    else: self.warn.append(f"sous-titre « {txt} » ({s:.2f} s) sous un carton : le retirer ou décaler le carton")
            for c0, c1 in self.cards:                              # un carton qui arrive coupe le sous-titre
                if s + 0.05 < c0 < e: e = c0
            if e - s < 0.8: self.warn.append(f"sous-titre trop bref : « {txt} » visible {e - s:.2f} s à {s:.2f} s -> regrouper avec le voisin")
            cid = f"cap{k}"
            html.append(f'<div class="page cap" id="{cid}">{txt}</div>')
            ops.append(f'tl.fromTo("#{cid}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.22,ease:"power2.out"}},{s:.3f});')
            ops.append(f'tl.to("#{cid}",{{opacity:0,duration:0.18,ease:"power1.in"}},{max(e - 0.18, s + 0.3):.3f});')
        # mots jamais affichés (ni sous-titre ni carton) : pour info
        dits = set(i for i0, i1, _ in caps for i in range(i0, i1 + 1))
        self.unsaid = [i for i in range(len(ws)) if i not in dits]
        return html, ops

    def build(self):
        pub = self.ad; os.makedirs(f"{pub}/assets", exist_ok=True)
        for src, dst in ((f"{KIT}/fonts/CormorantGaramond.ttf", "CormorantGaramond.ttf"),
                         (f"{KIT}/fonts/CormorantGaramond-Italic.ttf", "CormorantGaramond-Italic.ttf"),
                         (f"{ROOT}/kit/fonts/Montserrat.ttf", "Montserrat.ttf"), (f"{ROOT}/kit/vendor/gsap.min.js", "gsap.min.js"),
                         *[(LOGO_W, f"kart_white_{lid}.png") for lid in getattr(self, "logos", [])]):
            shutil.copyfile(src, f"{pub}/assets/{dst}")
        caps_html, cap_ops = self._cap_ops()
        ops = cap_ops + self.extra_ops + self.ops
        js = "".join(ops)
        for m in re.finditer(r'tl\.fromTo\("([^"]+)",\{([^{}]*)\},\{([^{}]*)\},([\d.]+)\)', js):     # garde-fou Signé (ronds sur le visage)
            op = re.search(r'opacity:([\d.]+)', m.group(2))
            if op and float(op.group(1)) > 0 and float(m.group(4)) > 0.05 and "immediateRender:false" not in m.group(3):
                self.warn.append(f'{m.group(1)} : visible avant son animation (à {m.group(4)} s) -> immediateRender:false')
        if "tl.call(" in js: self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        edl = json.load(open(f"{pub}/edl.json")); edl["veils"] = self.veils
        json.dump(edl, open(f"{pub}/edl.json", "w"), ensure_ascii=False, indent=1)
        css = open(f"{KIT}/style_rawi.css").read(); d = f"{self.dur:.4f}"
        html = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/CormorantGaramond.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="preload" href="assets/CormorantGaramond-Italic.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="preload" href="assets/Montserrat.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>
{css}
</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="scrim"></div>
  <div id="fontwarm"><span style="font-family:Cormorant;font-weight:400">a</span><span style="font-family:Cormorant;font-weight:600">a</span><span style="font-family:Cormorant;font-style:italic">a</span><span style="font-family:Montserrat;font-weight:400">a</span></div>
  {''.join(caps_html)}
  {''.join(self.extra_html)}
  {''.join(self.html)}
</div>
<script>
  if (typeof gsap === "undefined") {{ document.body.innerHTML = '<div style="position:absolute;inset:0;background:#f00;color:#fff;font-size:90px;padding:80px">GSAP ABSENT : RENDU INVALIDE</div>'; }}
  window.__timelines = window.__timelines || {{}};
  var tl = gsap.timeline({{paused:true}});
  {js}
  tl.to({{}},{{duration:{d}}},0);
  window.__timelines["root"] = tl;
</script>
</body></html>"""
        open(f"{pub}/index.html", "w").write(html)
        self._mix()
        print(f"composition : {pub}/index.html  ({self.dur:.2f} s, {len(self.caps)} sous-titres, {len(self.cards)} cartons/logos, "
              f"{len(self.veils)} voiles, {len(self.sfxs)} sons)")
        if self.unsaid: print("  mots sans sous-titre (couverts par un carton ?) :", " ".join(f"{i}:{self.words[i]['w']}" for i in self.unsaid))
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun élément parasite, aucun sous-titre trop bref")
