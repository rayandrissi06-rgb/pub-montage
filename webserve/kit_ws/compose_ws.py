#!/usr/bin/env python3
"""Moteur de montage webserve — style des références « WNY » (webserve/reference/, analyse dans webserve/analyse/style_reference.md) :
   écran noir 1080×1920, l'image en BANDE 4:3 pleine largeur centrée (y 555→1365), qui s'ouvre en 1,8 s au début ;
   UN SEUL MOT de sous-titre à la fois, blanc, majuscules, petit, au centre (y≈958) ; marque en filigrane gris (y≈1245) ;
   carton de fin : la marque en grand, au centre, sur noir. Aucune autre animation : la sobriété est le style.
   Reprend du kit Signé (kit/compose.py) : mots (words.json), coupes (edl.json + resserrage), bruitages, musiques, mastering -14 LUFS.

   Dans plan.py :
       from compose_ws import CompWS
       c = CompWS(VID, brand="WEBSERVE", outro=2.2)
       c.captions()                    # un mot à la fois sur toute la vidéo
       c.push(t0, t1, 1.0, 1.06)        # lent travelling avant sur une plage (facultatif)
       c.sfx("impact", 0, -10) …
       c.build(); c.mix_versions(VERSIONS)"""
import json, os, re, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
import compose
from compose import f2t

W, H, FPS = 1080, 1920, 30
BAND_Y, BAND_H = 555, 810                 # bande 4:3 centrée (références : y 370→909 sur 1280 = 555→1365 sur 1920)
OPEN_DUR, OPEN_H = 1.8, 270               # ouverture : la bande passe de 270 px à 810 px de haut en 1,8 s, à vitesse constante
CAP_Y = 1230 - BAND_Y                     # centre du mot : bas de la bande, au niveau du torse (2026-10-22, retour de l'utilisateur :
                                          # « évite de mettre les sous-titres pile sur sa tête, mets-les plus bas » ; avant : y=958 comme les références)
MARK_Y = 1245 - BAND_Y                    # filigrane (références : y=1245)
KIT = os.path.dirname(os.path.abspath(__file__))


def plans(B, inserts, zooms=(1.0, 1.12), cam=None, min_piece=10):
    """Plans de la bande : un plan face caméra par morceau (B = bornes des morceaux en images), cadre alterné zooms[0]/zooms[1]
       à chaque raccord, puis les plans de coupe `inserts` ({"f": [a, b], "type": "broll", "src": "0003", "in": s, …}) posés
       par-dessus. Un bout de face caméra de moins de `min_piece` images coincé contre un plan de coupe est absorbé par celui-ci
       (son « in » est recalé). cam = {k: {...}} : réglages propres au plan face caméra du morceau k (face_y, zoom…)."""
    shots = [dict({"f": [B[k], B[k + 1]], "type": "cam", "zoom": zooms[k % 2]}, **(cam or {}).get(k, {})) for k in range(len(B) - 1)]
    ins_sorted = sorted(inserts, key=lambda s: s["f"][0])
    for k, ins in enumerate(ins_sorted):
        a, b = ins["f"]; out = []
        nxt = ins_sorted[k + 1]["f"][0] if k + 1 < len(ins_sorted) else None     # deux plans de coupe collés : ne pas déborder sur le suivant
        for sh in shots:
            s0, s1 = sh["f"]
            if s1 <= a or s0 >= b or sh["type"] != "cam": out.append(sh); continue
            if s0 < a:
                if a - s0 < min_piece and s0 > 0: ins["in"] = round(ins["in"] - (a - s0) / 30, 3); a = s0; ins["f"][0] = a
                else: out.append(dict(sh, f=[s0, a]))
            if s1 > b:
                if s1 - b < min_piece:
                    if nxt is not None and nxt < s1:
                        b = max(b, nxt); ins["f"][1] = b                           # le reste du bout est couvert par le plan suivant
                    else: b = s1; ins["f"][1] = b
                else: out.append(dict(sh, f=[b, s1]))
        out.append(ins); shots = sorted(out, key=lambda s: s["f"][0])
    for x, y in zip(shots, shots[1:]): assert x["f"][1] == y["f"][0], f"trou ou chevauchement entre {x['f']} et {y['f']}"
    # pas de SAUT D'IMAGE (retour du 2026-10-16) : un bout de face caméra très court entre deux coupes saute à l'œil
    for k, sh in enumerate(shots):
        n = sh["f"][1] - sh["f"][0]
        if sh["type"] == "cam" and (n < 12 or (n < 30 and 0 < k < len(shots) - 1 and shots[k - 1]["type"] == "broll" and shots[k + 1]["type"] == "broll")):
            print(f"  ATTENTION saut d'image : face caméra de {n / 30:.2f} s à {sh['f'][0] / 30:.2f} s — l'absorber dans un plan de coupe ou la rallonger")
    return shots


def word_text(w):
    """mot affiché : majuscules, sans ponctuation finale (les références n'en ont pas), apostrophes et traits d'union gardés"""
    w = re.sub(r"[.,;:!?…»«\"]+$", "", w.strip()); w = re.sub(r"^[«\"]+", "", w)
    return w.upper().replace("'", "’")


class CompWS(compose.Comp):
    def __init__(self, vid, brand=None, outro=0.0, hold=0.5):
        """brand : texte du filigrane et du carton de fin (None = ni filigrane ni carton : demandé pour webserve le 2026-10-16)"""
        super().__init__(vid)
        self.base = self.dur                       # fin de la parole + marge (la vidéo de la bande)
        self.outro = outro; self.dur = self.base + outro
        self.brand = brand; self.hold = hold       # un mot reste au plus `hold` s après sa fin s'il est suivi d'une pause
        self.caps = []                             # (texte, début, fin)
        self.cap_y = CAP_Y                         # hauteur des sous-titres dans la bande (réglable par vidéo)
        self.panels = []                           # vidéos fixes hors de la bande (ex. v08 : le minuteur filmé, sous la bande)
        self.couches = []                          # vidéos plein écran AU-DESSUS de la bande sur une plage (react : écran partagé, 08/11)
        self.band_ops = []

    # ---- sous-titres : un mot à la fois -----------------------------------------------------------------------------------
    def captions(self, i0=0, i1=None, text=None, min_show=0.12, max_lag=0.2, cle=None, cle_show=0.7):
        """Un mot à la fois. Quand ça parle vite, Whisper donne des petits mots de 1 ou 2 images : chaque mot reste au moins
           min_show s et les suivants arrivent un peu plus tard ; le retard se rattrape à la première pause. Alerte si un mot
           arrive plus de max_lag s après avoir été dit.
           cle = numéros de mots à mettre EN GROS et en couleur (mot-clé du lead magnet, ex. « AGENDA » — demande de Reis,
           2026-10-17) ; ils restent au moins cle_show s (les mots suivants rattrapent leur retard ensuite)."""
        ws = self.words; i1 = len(ws) - 1 if i1 is None else i1; text = text or {}
        cuts = sorted(set(self.cuts + [self.base]))
        cle = set(cle or []); disp = []; prev = -1.0; gap = min_show
        for i in range(i0, i1 + 1):
            d = max(ws[i]["s"], prev + gap); disp.append(d); prev = d
            gap = cle_show if i in cle else min_show
            if d - ws[i]["s"] > max_lag: self.warn.append(f'mot « {word_text(ws[i]["w"])} » affiché {d - ws[i]["s"]:.2f} s après avoir été dit (à {ws[i]["s"]:.2f} s)')
        self.lag = max(d - ws[i0 + k]["s"] for k, d in enumerate(disp))
        for k, i in enumerate(range(i0, i1 + 1)):
            s = disp[k]; e = max(ws[i]["e"], s)
            nxt = disp[k + 1] if k + 1 < len(disp) else self.base
            end = min(nxt, max(e, s + (cle_show if i in cle else min_show)) + self.hold)
            cut = next((c for c in cuts if e - 0.06 <= c < end), None)          # une coupe après le mot : il s'arrête dessus
            if cut is not None and cut > s + 0.1: end = cut
            self.caps.append((text.get(i, word_text(ws[i]["w"])), s, min(end, self.base), "cle" if i in cle else ""))
        return self

    def panel(self, src, top, width, height, radius=18):
        """vidéo fixe HORS de la bande, centrée, pendant toute la vidéo (même durée que la bande), qui apparaît avec l'ouverture.
           v08 (2026-10-22) : le minuteur filmé, sous la bande — « faudrait qu'on voie tout le temps le minuteur quand il parle »."""
        self.panels.append((src, top, width, height, radius))

    def couche(self, src, t0, t1, top=0, height=H, ouverture=None):
        """vidéo pleine largeur AU-DESSUS de la bande, visible seulement de t0 à t1 (elle cache la bande et nos sous-titres).
           Vidéos react (retour du 08/11 : « faut qu'on voie Reis en même temps que le react ») : l'écran partagé reel + Reis
           fabriqué par kit_ws/bake_react.py (assets/split_<k>.mp4). ouverture = durée de l'ouverture façon bande (au début de la vidéo)."""
        self.couches.append((src, t0, t1, top, height, ouverture))

    def push(self, t0, t1, s0=1.0, s1=1.06):
        """lent travelling avant (zoom de s0 à s1) sur la plage t0-t1 ; revient à 1 à t1"""
        self.band_ops.append(f'tl.fromTo("#push",{{scale:{s0}}},{{scale:{s1},duration:{t1 - t0:.3f},ease:"none",immediateRender:false}},{t0:.3f});'
                             f'tl.set("#push",{{scale:1}},{t1:.3f});')

    def fins_de_phrase(self, db=-10.0):
        """creux d'aigus dans la musique sur chaque fin de phrase / fin de morceau (09/11) : mot suivi de ponctuation, d'une pause
           ≥ 0,18 s ou d'une coupe ; fenêtre large (les fins de mots de Whisper sont souvent trop tôt : « business » 0,17 s)."""
        ws = self.words; cuts = sorted(self.cuts); out = []
        for i, w in enumerate(ws):
            nxt = ws[i + 1]["s"] if i + 1 < len(ws) else self.base
            fin = w["w"].rstrip()[-1:] in ".?!,…" or nxt - w["e"] >= 0.18 or any(w["e"] - 0.05 <= c <= w["e"] + 0.35 for c in cuts)
            if fin: out.append((max(0.0, w["e"] - 0.25), min(self.base, max(w["e"] + 0.35, w["e"] + 0.2)), db))
        return out

    def mix_versions(self, versions):
        """comme compose.Comp.mix_versions, avec les creux d'aigus des fins de phrase (sauf si la version les précise)"""
        creux = self.fins_de_phrase()
        for name, m in versions.items():
            m = dict(m); m.setdefault("creux", creux)
            self._mix(m, f"mix_{name}.wav"); print("  bande-son", name, "->", f"{self.ad}/assets/mix_{name}.wav")

    # ---- sortie -----------------------------------------------------------------------------------------------------------
    def build(self):
        vid = self.ad; os.makedirs(f"{vid}/assets", exist_ok=True)
        shutil.copyfile(f"{KIT}/fonts/Inter.ttf", f"{vid}/assets/Inter.ttf")
        shutil.copyfile(f"{ROOT}/kit/vendor/gsap.min.js", f"{vid}/assets/gsap.min.js")
        d, b = f"{self.dur:.4f}", f"{self.base:.4f}"
        html_caps, ops = [], []
        for k, (txt, s, e, *cls) in enumerate(self.caps):
            html_caps.append(f'<div class="w{" " + cls[0] if cls and cls[0] else ""}" id="w{k}">{txt}</div>')
            ops.append(f'tl.set("#w{k}",{{opacity:1}},{s:.3f});tl.set("#w{k}",{{opacity:0}},{e:.3f});')
            if e - s < 0.08: self.warn.append(f"mot « {txt} » visible {e - s:.2f} s seulement (à {s:.2f} s)")
        # ouverture : la bande s'ouvre (masque) pendant que l'image grossit de 0,9 à 1 — mesuré sur les 6 références
        ins = (BAND_H - OPEN_H) // 2
        ops.insert(0, f'tl.fromTo("#band",{{clipPath:"inset({ins}px 0px {ins}px 0px)"}},{{clipPath:"inset(0px 0px 0px 0px)",duration:{OPEN_DUR},ease:"none"}},0);'
                      f'tl.fromTo("#zoomin",{{scale:0.9}},{{scale:1,duration:{OPEN_DUR},ease:"power1.out"}},0);')
        # carton de fin : coupe sèche sur la marque en grand
        if self.brand and self.outro: ops.append(f'tl.set("#band",{{opacity:0}},{b});tl.set("#outro",{{opacity:1}},{b});')
        for k in range(len(self.panels)):
            ops.append(f'tl.fromTo("#panel{k}",{{opacity:0}},{{opacity:1,duration:{OPEN_DUR},ease:"none"}},0);')
        for k, (src, t0, t1, top, hh, ouv) in enumerate(self.couches):
            ops.append(f'tl.set("#couche{k}",{{opacity:1}},{t0:.4f});tl.set("#couche{k}",{{opacity:0}},{t1:.4f});')
            if ouv:
                ci = int(hh * (1 - OPEN_H / BAND_H) / 2)
                ops.append(f'tl.fromTo("#couche{k}",{{clipPath:"inset({ci}px 0px {ci}px 0px)"}},{{clipPath:"inset(0px 0px 0px 0px)",duration:{ouv},ease:"none"}},{t0:.4f});')
        ops += self.band_ops + self.ops
        if "tl.call(" in "".join(ops): self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        css = open(f"{KIT}/style_ws.css").read()
        html = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Inter.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>
{css}
</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="band" style="top:{BAND_Y}px;height:{BAND_H}px">
    <div id="zoomin"><div id="push"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{b}" data-track-index="0" data-has-audio="false"></video></div></div>
    <div id="caps" style="top:{self.cap_y}px">{''.join(html_caps)}</div>
    {''.join(self.html)}
    {f'<div id="mark" style="top:{MARK_Y}px">{self.brand}</div>' if self.brand else ''}
  </div>
  {''.join(f'<div class="panel" id="panel{k}" style="top:{t}px;left:{(W - w) // 2}px;width:{w}px;height:{h}px;border-radius:{r}px"><video id="panelvid{k}" class="clip" src="{src}" muted playsinline preload="auto" data-start="0" data-duration="{b}" data-track-index="{2 + k}" data-has-audio="false"></video></div>' for k, (src, t, w, h, r) in enumerate(self.panels))}
  {''.join(f'<div id="couche{k}" style="position:absolute;left:0;top:{top}px;width:{W}px;height:{hh}px;overflow:hidden;background:#000;opacity:0;z-index:5"><video id="couchevid{k}" class="clip" src="{src}" muted playsinline preload="auto" data-start="{t0:.4f}" data-duration="{t1 - t0:.4f}" data-track-index="{10 + k}" data-has-audio="false" style="display:block;width:{W}px;height:{hh}px"></video></div>' for k, (src, t0, t1, top, hh, ouv) in enumerate(self.couches))}
  {f'<div id="outro"><div class="brand">{self.brand}</div></div>' if self.brand and self.outro else ''}
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="fontwarm"><span style="font-weight:600">a</span><span style="font-weight:700">a</span></div>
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
        open(f"{vid}/index.html", "w").write(html)
        self._mix()
        print(f"composition : {vid}/index.html  ({self.dur:.2f}s dont {self.outro:.1f}s de carton de fin, {len(self.caps)} mots, retard max des mots {getattr(self, "lag", 0):.2f} s, {len(self.sfxs)} sons)")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun mot illisible")
