#!/usr/bin/env python3
"""Moteur des pubs GhattRenov — style de la vidéo de référence (analyse/style_reference.md) : AUCUN sous-titre, prises de vue réelles
   plein cadre, filés de caméra, iris bleu, ouverture sur le logo dont la forme devient une fenêtre, téléphone qui porte l'histoire
   (interface d'app claire), capitales fines très espacées, carton final bleu pâle.

   plan.py d'une pub (dans gatrenov/pubs/<pub>/) :
       P = Plan(PUB, fin=1.2)                                   # fin = secondes ajoutées après la voix (le logo tient)
       P.shot(0, MK(241), c0=(.5,.5,1), c1=(.5,.5,1.08))         # plan qui commence sur le mot 0 (ou à un instant : 12.4)
       P.shot(7, G("G057"), tr=whip("l"))                         # photo du client (G001…G135 : analyse/photos/index.json)
       P.phone(t0, t1, [screen("banque", t0, t1, …)])           # téléphone (écrans de gat.js)
       P.label(t0, t1, [("GARANTIE DÉCENNALE", t)])              # capitales fines espacées
       P.build(VERSIONS)
   Sorties : edl.json (bande image : kit_gat/bake.py), index.html (HyperFrames + gat.js), assets/, mix_*.wav.
   Contrôles : plan trop court, même source deux fois, texte affiché trop peu de temps, élément d'habillage qui finit après la vidéo,
   texte hors des zones sûres Meta (y < 270 ou > 1540)."""
import json, os, shutil, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
KIT = os.path.dirname(os.path.abspath(__file__))
CLIENT = os.path.dirname(KIT)
sys.path.append(os.path.join(ROOT, "kit"))
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("signe_compose", os.path.join(ROOT, "kit", "compose.py"))
_signe = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_signe)   # mixage voix + bruitages + musiques, mastering -14 LUFS
sys.path.insert(0, KIT); import looks as L

W, H, FPS = 1080, 1920, 30
LEAD = 0.10                                                 # une coupe tombe 0,10 s avant le mot qu'elle illustre
PHOTOS = json.load(open(os.path.join(CLIENT, "analyse", "photos", "index.json")))
STOCK = os.path.join(CLIENT, "stock")
THEME = json.load(open(os.path.join(CLIENT, "theme.json")))


def G(k, look="photo"): return dict(src=os.path.abspath(os.path.join(ROOT, PHOTOS[k])), look=look, key=k)
def MK(i):
    p = os.path.join(STOCK, f"mixkit_{i}.mp4")
    if not os.path.exists(p): p = os.path.join(ROOT, "client Rayan", "stock", f"mixkit_{i}.mp4")
    return dict(src=p, look="stock", key=f"mk{i}")
def BLANK(color=None): return dict(src="blank", color=color or THEME["couleurs"]["nuit"], key=None)
def whip(d="l", h=4): return dict(kind="whip", dir=d, h=h)
def iris(n=12): return dict(kind="iris", n=n)
def xf(n=8): return dict(kind="xf", n=n)
def reveal(n=24): return dict(kind="reveal", n=n)
def screen(kind, t0, t1, **o): return dict(kind=kind, t0=round(t0, 3), t1=round(t1, 3), **o)


def probe_dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


class Plan:
    def __init__(self, pub, fin=1.2):
        self.pub = pub.rstrip("/")
        self.words = json.load(open(f"{self.pub}/words.json"))
        self.voix = json.load(open(f"{self.pub}/build/voix_segments.json"))["dur"]
        self.dur = round(round((self.voix + fin) * FPS) / FPS, 4)
        self.shots, self.ov, self.sfxs, self.warn, self.thumbs = [], [], [], [], {}

    # ---------- temps ----------
    def t(self, i): return self.words[i]["s"]
    def e(self, i): return self.words[i]["e"]
    def tw(self, i): return round(self.t(i) - 0.06, 3)       # un élément apparaît 2 images avant que le mot soit dit
    def cut(self, i):
        if isinstance(i, float): return round(round(i * FPS) / FPS, 4)
        if i == 0: return 0.0
        c = max(self.t(i) - LEAD, self.e(i - 1)); c = min(c, self.t(i) - 0.02)
        return round(round(c * FPS) / FPS, 4)

    # ---------- bande image ----------
    def shot(self, at, src, **o):
        self.shots.append(dict(t=self.cut(at), src=src, o=o)); return self

    # ---------- habillage ----------
    def logo(self, t0, t1, **o): self.ov.append(dict(kind="logo", t0=round(t0, 3), t1=round(t1, 3), **o)); return self
    def phone(self, t0, t1, screens, **o):
        for s in screens:
            for k in ("photo", "photos"):
                if k in s: s[k] = [self.thumb(x) for x in s[k]] if k == "photos" else self.thumb(s[k])
        mj = os.path.join(CLIENT, "img", "main", "main.json")          # vraie main (outils/main_tel.py) ; sinon téléphone dessiné
        if os.path.exists(mj) and o.pop("main", True):
            J = json.load(open(mj)); o["hand"] = dict(sw=J["sw"], sh=J["sh"], m3d=J["m3d"], pivot=J["pivot"], src="assets/main.png")
            shutil.copyfile(os.path.join(CLIENT, "img", "main", "main.png"), f"{self.pub}/assets/main.png")
        self.ov.append(dict(kind="phone", t0=round(t0, 3), t1=round(t1, 3), screens=screens, **o)); return self
    def label(self, t0, t1, lines, **o):
        """lines = [(texte, instant)] ou [(texte, instant, {taille, graisse…})] ; capitales fines espacées, une ligne à la fois"""
        L_ = [dict(tx=l[0], t=round(l[1], 3), **(l[2] if len(l) > 2 else {})) for l in lines]
        self.ov.append(dict(kind="label", t0=round(t0, 3), t1=round(t1, 3), lines=L_, **o)); return self
    def chip(self, t0, t1, title, sub, **o): self.ov.append(dict(kind="chip", t0=round(t0, 3), t1=round(t1, 3), title=title, sub=sub, **o)); return self
    def tags(self, t0, t1, **o): self.ov.append(dict(kind="tags", t0=round(t0, 3), t1=round(t1, 3), **o)); return self
    def end(self, t0, lines, tlogo, sig, **o): self.ov.append(dict(kind="end", t0=round(t0, 3), t1=self.dur, lines=[dict(tx=a, t=round(b, 3)) for a, b in lines],
                                                                   tlogo=round(tlogo, 3), sig=sig, **o)); return self
    def sfx(self, name, t, db=0.0): self.sfxs.append((name, round(max(t, 0.0), 3), db)); return self

    def thumb(self, k):
        """vignette d'une photo du client pour l'écran du téléphone (même étalonnage que la bande) -> assets/th_<k>.jpg"""
        out = f"{self.pub}/assets/th_{k}.jpg"
        if not os.path.exists(out):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", G(k)["src"], "-vf", f"scale=720:-2,format=rgb24,{L.PHOTO},{L.RENDU}", "-q:v", "3", out], check=True)
        return f"assets/th_{k}.jpg"

    # ---------- sortie ----------
    def build(self, versions=None):
        pub = self.pub; os.makedirs(f"{pub}/assets", exist_ok=True); os.makedirs(f"{pub}/build", exist_ok=True)
        N = int(round(self.dur * FPS)); F = lambda t: int(round(t * FPS))
        S = sorted(self.shots, key=lambda s: s["t"]); used = {}
        if S[0]["t"] != 0: self.warn.append(f"le premier plan commence à {S[0]['t']} s (il faut 0)")
        out = []
        for k, s in enumerate(S):
            t1 = S[k + 1]["t"] if k + 1 < len(S) else self.dur; o = s["o"]; src = s["src"]
            f0, f1 = F(s["t"]), F(t1)
            if f1 - f0 < o.get("min", 0.75) * FPS: self.warn.append(f"plan {k} ({src['key']}, {s['t']:.2f} s) : {(f1 - f0) / FPS:.2f} s, trop court")
            sh = dict(f=[f0, f1], src=src["src"], look=o.get("look", src["look"]) if src["src"] != "blank" else "none")
            if src["src"] == "blank": sh["color"] = src["color"]
            for kk in ("c0", "c1", "blur", "dark", "tr"):
                if kk in o: sh[kk] = o[kk]
            if src["src"].lower().endswith((".mp4", ".mov")):
                inn = o.get("inn", 0.0); sh["in"] = inn; d = probe_dur(src["src"])
                if inn + (f1 - f0 + 12) / FPS > d - 0.05: self.warn.append(f"plan {k} : {src['key']} trop court ({inn:.1f}+{(f1 - f0) / FPS:.1f} > {d:.1f} s)")
                key = (src["key"], round(inn))
            else:
                key = (src["key"], 0)
                sh.setdefault("c0", (0.5, 0.5, 1.0)); sh.setdefault("c1", (sh["c0"][0], sh["c0"][1], sh["c0"][2] * 1.06))
            if src["key"] and key in used and not o.get("again"): self.warn.append(f"plan {k} : {src['key']} déjà utilisé au plan {used[key]} (même plan deux fois)")
            if src["key"]: used[key] = k
            out.append(sh)
        out[-1]["f"][1] = N
        edl = dict(fps=FPS, segments=[dict(frames=N)], shots=out)
        json.dump(edl, open(f"{pub}/edl.json", "w"), ensure_ascii=False, indent=1)
        # contrôles de l'habillage
        for o in self.ov:
            if o["t1"] > self.dur + 1e-3: self.warn.append(f"{o['kind']} à {o['t0']} s finit après la vidéo ({o['t1']} > {self.dur})")
            if o["kind"] == "label":
                for l in o["lines"]:
                    if o["t1"] - l["t"] < 1.0: self.warn.append(f"texte « {l['tx']} » affiché {o['t1'] - l['t']:.2f} s seulement (< 1 s)")
                y = o.get("y", 1150)
                if y < 270 or y > 1540: self.warn.append(f"texte « {o['lines'][0]['tx']} » à y = {y} (hors zone sûre 270-1540)")
            if o["kind"] == "phone":
                for s in o["screens"]:
                    if s["t1"] - s["t0"] < 0.8: self.warn.append(f"écran {s['kind']} à {s['t0']} s : {s['t1'] - s['t0']:.2f} s, trop court")
        for f, d in (("Montserrat.ttf", os.path.join(ROOT, "kit", "fonts", "Montserrat.ttf")), ("Inter.ttf", os.path.join(ROOT, "webserve", "kit_ws", "fonts", "Inter.ttf")),
                     ("gsap.min.js", os.path.join(ROOT, "kit", "vendor", "gsap.min.js")), ("gat.js", os.path.join(KIT, "gat.js")), ("gat.css", os.path.join(KIT, "gat.css"))):
            shutil.copyfile(d, f"{pub}/assets/{f}")
        spec = dict(dur=self.dur, ov=self.ov, theme=THEME)
        self._html(spec)
        self._audio(versions)
        print(f"composition : {pub}/index.html  {self.dur:.2f} s (voix {self.voix:.2f} s), {len(out)} plans, {len(self.ov)} éléments d'habillage, {len(self.sfxs)} sons")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun plan trop court ni en double, textes lisibles, tout dans la vidéo")
        return spec

    def _html(self, spec):
        d = f"{spec['dur']:.4f}"
        html = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Montserrat.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="preload" href="assets/Inter.ttf" as="font" type="font/ttf" crossorigin/>
<link rel="stylesheet" href="assets/gat.css"/>
<script src="assets/gsap.min.js"></script>
<script src="assets/gat.js"></script>
</head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="camwrap"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video></div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="ov"></div>
  <div id="fontwarm"><span style="font-family:Mont;font-weight:300">a</span><span style="font-family:Mont;font-weight:800">a</span><span style="font-family:Ui;font-weight:400">a</span><span style="font-family:Ui;font-weight:700">a</span></div>
</div>
<script>
  if (typeof gsap === "undefined" || typeof GAT === "undefined") {{ document.body.innerHTML = '<div style="position:absolute;inset:0;background:#f00;color:#fff;font-size:90px;padding:80px">GSAP / GAT ABSENT : RENDU INVALIDE</div>'; }}
  window.__timelines = window.__timelines || {{}};
  window.SPEC = {json.dumps(spec, ensure_ascii=False)};
  window.__timelines["root"] = GAT.build(window.SPEC);
</script>
</body></html>"""
        open(f"{self.pub}/index.html", "w").write(html)

    def _audio(self, versions):
        c = _signe.Comp(self.pub)
        c.sfx_duck_db = 4.0
        for n, t, db in self.sfxs: c.sfx(n, t, db)
        if versions:
            c.mix_versions(versions)
            first = next(iter(versions)); shutil.copyfile(f"{self.pub}/assets/mix_{first}.wav", f"{self.pub}/assets/mix.wav")
        else:
            c.music = {}; c._mix()


def versions(pivot, choix):
    """une bande-son par musique : choix = [(tag, fichier dans gatrenov/musique/, instant du temps fort dans le morceau (s), dB sous la voix)] ;
       le temps fort tombe sur `pivot` (l'arrivée du logo GhattRenov) ; mesures : kit/music_fit.py <pub> <pivot> <morceaux…> --target 16 --peaks 12"""
    v = {}
    for c in choix:                                       # 5e élément facultatif : respiration (s) = coupure filtrée juste avant le logo
        tag, f, entree, u = c[:4]; r = c[4] if len(c) > 4 else 0
        v[tag] = dict(track=os.path.join(CLIENT, "musique", f), start=round(entree - pivot, 3), under_voice_db=u, duck_db=4.0, fade_out=1.0,
                      breaks=[(round(pivot - r, 3), round(pivot, 3))] if r else [])
    return v
