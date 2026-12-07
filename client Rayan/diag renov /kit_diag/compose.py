#!/usr/bin/env python3
"""Moteur de montage des pubs Diagonales (motion design 9:16 : voix off + b-rolls + cartes).

   plan.py d'une pub :
       P = Plan(PUB)
       P.b(0, V("parquet"), inn=12.0)                       # b-roll qui commence sur le mot 0 (jusqu'au beat suivant)
       P.b(9, PH("temple-chantier-portique"), c0=(.5,.5,1), c1=(.45,.5,1.1))
       P.c(14, "carte", wipe=True, label=P.lab("paris · île-de-france", 14), title=P.rows((14, 17), box={17}), …)
       P.build(VERSIONS)
   Un beat = un plan (b-roll) ou une carte ; il commence juste avant son premier mot et finit où commence le suivant.
   Sur un b-roll, les mots sont affichés en sous-titres (pages de 1 à 4 mots, le dernier mot fort en grand dans la boîte d'or) ;
   dans une carte, les mots SONT le titre de la carte (rows) : chaque mot de la voix est à l'écran, au moment où il est dit.
   Sorties : edl.json (bande image : kit_diag/bake.py), index.html (HyperFrames), assets/ (polices, logos, photos), mix_*.wav.
   Contrôles à la construction : mot jamais affiché, sous-titre trop bref, plan trop court, carte sans fin, plan vidéo plus long
   que sa source, même plan deux fois."""
import json, os, re, shutil, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
KIT = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(ROOT, "client Rayan", "diag renov ")
sys.path.append(os.path.join(ROOT, "kit"))                 # sfxlib, musicbed (moteur Signé)
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("signe_compose", os.path.join(ROOT, "kit", "compose.py"))
_signe = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_signe)   # mixage voix + bruitages + musiques, mastering -14 LUFS
import cv2

W, H, FPS = 1080, 1920, 30
LEAD = 0.10                                                 # une coupe tombe 0,10 s avant le mot qu'elle illustre
FAIBLE = set("plus très tout tous toute même souvent avant entre après bien aussi encore jamais toujours vite cette être fait".split())   # pas de boîte d'or
FONC = set("le la les l' un une des de du d' et ou à au aux en que qui ne se sa son ses nos notre votre vos par pour sur dans avec sans "
           "ce cette ces il y a est c'est nous vous on qu'il qu'un qu'une puis mais ni jusqu'à".split())

PHOTOS = json.load(open(os.path.join(D, "analyse/photos/index.json")))
VIDEOS = {                                                  # vidéos du client (catalogue : analyse/catalogue.md)
    "v01": "Diagonale Rénovation Assets/Chantier Quai Augustins/20260128_115029.mp4",
    "v02": "Diagonale Rénovation Assets/Chantier Quai Augustins/20260204_093942.mp4",
    "v03": "Diagonale Rénovation Assets 2/Chantier Quai Augustins/20260211_093003.mp4",
    "v04": "Diagonale Rénovation Assets 3/Chantier Quai Augustins/20260211_100537.mp4",
    "v05": "Diagonale Rénovation Assets/Chantier Quai Augustins/20260211_103044.mp4",
    "v06": "Diagonale Rénovation Assets/Chantier Quai Augustins/20260211_103458.mp4",
    "v07": "Diagonale Rénovation Assets 2/Chantier Quai Augustins/20260216_094405.mp4",
    "v08": "Diagonale Rénovation Assets 2/Chantier Quai Augustins/20260318_100014.mp4",
    "v09": "Diagonale Rénovation Assets/Chifflier/20260504_123904.mp4",
    "v10": "Diagonale Rénovation Assets 3/Chifflier/VID-20260430-WA0022.mp4",
    "v11": "Diagonale Rénovation Assets 3/Chifflier/Vidéo de Plamen.mp4",
    "v12": "Diagonale Rénovation Assets 3/Chifflier/Vidéo de Plamen(1).mp4",
    "v13": "Diagonale Rénovation Assets 3/Chifflier/Vidéo de Plamen(2).mp4",
    "v14": "Diagonale Rénovation Assets 3/Chifflier/Vidéo de Plamen(3).mp4",
    "v15": "Diagonale Rénovation Assets 3/Cuisine_.mp4",
}
STOCK = os.path.join(D, "broll")                            # plans libres de droits (Mixkit, licence « Free »), broll/mixkit_<id>.mp4


def V(key, inn=None, c0=None, c1=None):
    d = dict(src=os.path.join(D, VIDEOS[key]), look="chantier", key=key)
    if inn is not None: d["in"] = inn                       # pour une carte sur vidéo : fond=V("v06", 34.0, c0=…)
    if c0 is not None: d["c0"] = c0
    if c1 is not None: d["c1"] = c1
    return d
def PH(key): return dict(src=PHOTOS[key], look="photo", key=key)
def MK(i, inn=None, c0=None):
    d = dict(src=os.path.join(STOCK, f"mixkit_{i}.mp4"), look="stock", key=f"mk{i}")
    if inn is not None: d["in"] = inn                       # pour une carte sur vidéo : fond=MK(1439, 3.0)
    if c0 is not None: d["c0"] = c0
    return d


def probe_dur(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


class Plan:
    def __init__(self, pub):
        self.pub = pub.rstrip("/")
        self.words = json.load(open(f"{self.pub}/words.json"))
        self.dur = json.load(open(f"{self.pub}/build/voix_segments.json"))["dur"]
        self.beats = []; self.sfxs = []; self.warn = []; self.extra_caps = {}; self._n = 0; self.photos_used = []
        self.overlays = []; self.flashes = []

    # ---------- temps ----------
    def t(self, i): return self.words[i]["s"]
    def e(self, i): return self.words[i]["e"]
    def tw(self, i): return round(self.t(i) - 0.06, 3)       # instant d'apparition d'un mot (2 images avant d'être dit)

    def cut(self, i):
        if i == 0: return 0.0
        c = max(self.t(i) - LEAD, self.e(i - 1)); c = min(c, self.t(i) - 0.02)
        return round(round(c * FPS) / FPS, 4)

    # ---------- beats ----------
    def b(self, i, src, **o): self.beats.append(dict(kind="broll", i=i, src=src, o=o)); return self
    def c(self, i, kind, **o): self.beats.append(dict(kind="card", i=i, card=kind, o=o)); return self

    # ---------- aides pour les cartes ----------
    def lab(self, text, i=None, top=380, t=None):
        return dict(text=text, t=round(t if t is not None else (self.tw(i) if i is not None else 0), 3), top=top)

    def rows(self, *spans, box=(), alert=(), top=440, size=96, text=None, cls=None, left=None, right=None):
        """titre : une ligne par span (i0, i1) ; box = mots dans la boîte d'or ; text = {i: texte affiché} ;
           (i0, i1, taille) pour une ligne d'une autre taille"""
        rows = []
        for sp in spans:
            i0, i1 = sp[0], sp[1]; ws = []
            for k in range(i0, i1 + 1):
                ws.append(dict(w=(text or {}).get(k, self.words[k]["w"]), t=self.tw(k), b=int(k in box), a=int(k in alert)))
                self._said(k)
            rows.append(dict(words=ws, size=sp[2]) if len(sp) > 2 else ws)
        d = dict(top=top, size=size, rows=rows)
        if cls: d["cls"] = cls
        if left is not None: d["left"] = left
        if right is not None: d["right"] = right
        return d

    def said(self, i0, i1):
        """mots dits pendant une carte qui les montre autrement (puces, chiffres) : comptés comme affichés"""
        for k in range(i0, i1 + 1): self._said(k)

    def _said(self, k): self.extra_caps[k] = True

    def photo(self, key, w=1400):
        """copie réduite d'une photo du client dans assets/ (un fichier par usage) -> chemin relatif pour le HTML"""
        self._n += 1; src = PHOTOS[key]; name = f"ph{self._n:02d}_{key}.jpg"
        img = cv2.imread(src); h0, w0 = img.shape[:2]; s = min(1.0, w / max(h0, w0))
        if s < 1: img = cv2.resize(img, (int(w0 * s), int(h0 * s)), interpolation=cv2.INTER_AREA)
        os.makedirs(f"{self.pub}/assets", exist_ok=True); cv2.imwrite(f"{self.pub}/assets/{name}", img, [cv2.IMWRITE_JPEG_QUALITY, 90])
        self.photos_used.append(key); return f"assets/{name}"

    def frame_of(self, key, t, w=1100, name=None):
        """une image d'une vidéo du client (pour un téléphone, une vignette)"""
        self._n += 1; name = name or f"fr{self._n:02d}_{key}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", os.path.join(D, VIDEOS[key]), "-frames:v", "1", "-vf", f"scale={w}:-2",
                        "-q:v", "3", f"{self.pub}/assets/{name}"], check=True)
        return f"assets/{name}"

    def sfx(self, name, t, db=0.0): self.sfxs.append((name, round(max(0.0, t), 3), db)); return self
    def pin(self, text, t0, t1, x=72, y=378): self.overlays.append(dict(kind="pin", text=text, t0=t0, t1=t1, x=x, y=y)); return self   # sous le logo d'angle (v3)
    def _cale_overlays(self, S):
        """Règle TOUS PROJETS (04/11) : jamais de coupe juste avant l'arrivée d'une puce / étiquette ni juste après son départ
           (« le plan saute, puis l'animation »). Entrée calée sur la coupe des 0,6 s d'avant, sortie sur la coupe des 0,6 s d'après :
           elle disparaît sur l'image de la coupe (ou pendant le fondu d'un défilé, xo = sa durée). Une étiquette de lieu identique
           sur deux plans de suite reste allumée (elle s'éteignait puis revenait)."""
        cuts = [(q["f"][0] / FPS, q.get("xf", 0) / FPS) for q in S[1:]]
        for o in self.overlays:
            x = [k for k, _ in cuts if o["t0"] - .6 <= k <= o["t0"] + .10]
            if x: o["t0"] = round(max(x), 3)
            x = [(k, xf) for k, xf in cuts if o["t1"] - .25 <= k <= o["t1"] + .6]
            if x: o["t1"], o["xo"] = round(min(x)[0], 3), round(min(x)[1], 3)
        out = []
        for o in sorted(self.overlays, key=lambda o: o["t0"]):
            if out and o["kind"] == "pin" and out[-1]["kind"] == "pin" and out[-1]["text"] == o["text"] and abs(o["t0"] - out[-1]["t1"]) < .05:
                out[-1]["t1"], out[-1]["xo"] = o["t1"], o.get("xo", 0)
            else: out.append(o)
        self.overlays[:] = out

    def chip(self, text, t0, t1, x, y, **o): self.overlays.append(dict(kind="chip", text=text, t0=t0, t1=t1, x=x, y=y, **o)); return self

    # carte de Paris (contours officiels du site) : viewBox recadré, épingles par arrondissement
    def zone(self, vb=(330, 140, 520, 330), pins=(), mw=1000, my=820):
        svg = open(os.path.join(KIT, "img/zone.svg")).read()
        A = json.load(open(os.path.join(KIT, "img/zone_arr.json")))
        gs = re.findall(r"<g([^>]*)>(.*?)</g>", svg, re.S)
        ctx, served, paris = gs[0][1], gs[1][1], gs[2][1]
        x0, y0, w0, h0 = vb; mh = int(mw * h0 / w0)
        out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w0} {h0}">'
               f'<g class="ctx" fill="#e2e5e8" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round">{ctx}</g>'
               f'<g class="zone" fill="#e7e9e5" stroke="#ffffff" stroke-width="0.9" stroke-linejoin="round">{served}{paris}</g></svg>')
        P = []
        for p in pins:
            if p["where"] == "ile": cx, cy = A["ile_saint_louis"]
            else: a = A["arr"][str(p["where"])]; cx, cy = a["cx"], a["cy"]
            P.append(dict(x=round((cx - x0) * mw / w0, 1), y=round((cy - y0) * mh / h0, 1), t=p["t"], text=p.get("text"), side=p.get("side", "r")))
        return dict(svg=out, mw=mw, mh=mh, my=my, pins=P)

    # ---------- construction ----------
    def build(self, versions=None, music_default=None):
        pub = self.pub; os.makedirs(f"{pub}/assets", exist_ok=True); os.makedirs(f"{pub}/build", exist_ok=True)
        B = sorted(self.beats, key=lambda b: b["i"])
        for k, b in enumerate(B):
            b["t0"] = self.cut(b["i"]); b["j"] = B[k + 1]["i"] if k + 1 < len(B) else len(self.words)
        for k, b in enumerate(B): b["t1"] = B[k + 1]["t0"] if k + 1 < len(B) else round(self.dur, 4)
        N = int(round(self.dur * FPS)); F = lambda t: int(round(t * FPS))
        shots, caps, cards, runs, wipes, punches = [], [], [], [], [], []
        used = {}
        for k, b in enumerate(B):
            o = b["o"]; prev = B[k - 1] if k else None; nxt = B[k + 1] if k + 1 < len(B) else None
            if b["t1"] - b["t0"] < 0.75 and b["kind"] == "broll": self.warn.append(f"plan {k} (mot {b['i']}) : {b['t1'] - b['t0']:.2f} s, trop court")
            if o.get("wipe"):
                wipes.append(dict(t=b["t0"], d=o.get("wd", 0.5))); self.sfx("whoosh", b["t0"] - 0.03, -1)
            if b["kind"] == "broll":
                # un plan peut enchaîner plusieurs images sous les mêmes sous-titres (v3) : seq=[dict(i=mot | t=s, src=PH(…), c0, c1,
                # xf=images de fondu (6 par défaut), pin="paris 8ᵉ")] -> défilé de réalisations, chacune avec son lieu
                parts = [(b["t0"], b["src"], o)] + [(self.cut(it["i"]) if "i" in it else it["t"], it["src"], it) for it in o.get("seq", ())]
                for n, (ta, s, oo) in enumerate(parts):
                    tb = parts[n + 1][0] if n + 1 < len(parts) else b["t1"]
                    f0, f1 = F(ta), F(tb)
                    if len(parts) > 1 and f1 - f0 < 12: self.warn.append(f"plan {k}, image {n} ({s['key']}) : {(f1 - f0) / FPS:.2f} s, trop court")
                    sh = dict(f=[f0, f1], src=s["src"], look=oo.get("look", s["look"]))
                    if n: sh["xf"] = oo.get("xf", 6)
                    elif o.get("xf"): sh["xf"] = o["xf"]
                    if s["src"].lower().endswith((".mp4", ".mov", ".m4v")):
                        inn = oo.get("inn", 0.0); sh["in"] = inn; d = probe_dur(s["src"])
                        if inn + (f1 - f0 + sh.get("xf", 0)) / FPS > d - 0.05: self.warn.append(f"plan {k} : {s['key']} trop court ({inn:.1f}+{(f1 - f0) / FPS:.1f} > {d:.1f} s)")
                        key = (s["key"], round(inn))
                        if "c0" in oo: sh["c0"] = oo["c0"]
                        if "c1" in oo: sh["c1"] = oo["c1"]
                        else: sh["c1"] = tuple(oo.get("c0", (0.5, 0.5, 1.0))[:2]) + (oo.get("c0", (0.5, 0.5, 1.0))[2] * 1.04,)
                    else:
                        key = (s["key"], 0)
                        sh["c0"] = oo.get("c0", (0.5, 0.5, 1.0)); sh["c1"] = oo.get("c1", (sh["c0"][0], sh["c0"][1], sh["c0"][2] * 1.07))
                    if key in used: self.warn.append(f"plan {k} : {s['key']} déjà utilisé au plan {used[key]} (même plan deux fois)")
                    used[key] = k
                    shots.append(sh)
                    if oo.get("pin"): self.pin(oo["pin"], round(f0 / FPS, 3), round(f1 / FPS, 3))   # calée sur les coupes (_cale_overlays)
                if o.get("punch", prev is not None and prev["kind"] == "broll" and not o.get("wipe") and not o.get("xf")):
                    punches.append(dict(t=b["t0"], s=o.get("ps", 1.05), d=0.3)); self.sfx("cutzoom", b["t0"], -4)
                caps += self._caps(b, o)
            else:
                fd = o.get("fond")   # v4 (« plus de vidéos de chantier ») : carte posée SUR une vidéo du client (voile sombre, titres blancs)
                if fd:
                    sh = dict(f=[F(b["t0"]), F(b["t1"])], src=fd["src"], look=fd["look"], **{kk: fd[kk] for kk in ("in", "c0", "c1") if kk in fd})
                    if fd["src"].lower().endswith((".mp4", ".mov", ".m4v")):
                        sh.setdefault("in", 0.0); sh.setdefault("c0", (0.5, 0.5, 1.0))
                        sh.setdefault("c1", tuple(sh["c0"][:2]) + (sh["c0"][2] * 1.04,))
                        if sh["in"] + (sh["f"][1] - sh["f"][0]) / FPS > probe_dur(fd["src"]) - 0.05: self.warn.append(f"carte {k} : {fd['key']} trop court")
                        key = (fd["key"], round(sh["in"]))
                    else:
                        key = (fd["key"], 0); sh.setdefault("c0", (0.5, 0.5, 1.0)); sh.setdefault("c1", (sh["c0"][0], sh["c0"][1], sh["c0"][2] * 1.07))
                    if key in used: self.warn.append(f"carte {k} : {fd['key']} déjà utilisé au plan {used[key]} (même plan deux fois)")
                    used[key] = k; shots.append(sh)
                else: shots.append(dict(f=[F(b["t0"]), F(b["t1"])], src="blank"))
                c = dict(kind=b["card"], id=f"cd{k}", t0=b["t0"], t1=b["t1"], exit=bool(nxt and nxt["kind"] == "card" and not nxt["o"].get("wipe")))
                c.update({kk: v for kk, v in o.items() if kk not in ("wipe", "wd", "nosfx", "fond")})
                if fd: c["surv"] = True
                cards.append(c)
                if not o.get("wipe") and not o.get("nosfx") and not (prev and prev["kind"] == "card"): self.sfx("swoosh", b["t0"] + 0.02, -5)
                elif prev and prev["kind"] == "card" and not o.get("wipe") and not o.get("nosfx"): self.sfx("swoosh", b["t0"] + 0.02, -8)
                self._card_sfx(c)
                if fd: pass                       # pas de toile sous une carte sur vidéo (et le logo d'angle reste clair)
                elif not runs or abs(runs[-1]["t1"] - b["t0"]) > 1e-6 or (prev and (prev["kind"] != "card" or prev["o"].get("fond"))): runs.append(dict(t0=b["t0"], t1=b["t1"]))
                else: runs[-1]["t1"] = b["t1"]
        # plans contigus « blank » fusionnés
        S = []
        for sh in shots:
            if S and sh["src"] == "blank" and S[-1]["src"] == "blank": S[-1]["f"][1] = sh["f"][1]
            else: S.append(sh)
        S[-1]["f"][1] = N
        for p, q in zip(S, S[1:]): q["f"][0] = p["f"][1]
        edl = dict(fps=FPS, segments=[dict(frames=N)], shots=S)
        self._cale_overlays(S)
        json.dump(edl, open(f"{pub}/edl.json", "w"), ensure_ascii=False, indent=1)
        # mots jamais affichés
        shown = set(self.extra_caps)
        for c in caps:
            for w in c["small"] + c["big"]: shown.add(w["k"])
        miss = [k for k in range(len(self.words)) if k not in shown]
        if miss: self.warn.append("mots jamais affichés : " + " ".join(f"{k}:{self.words[k]['w']}" for k in miss))
        spec = dict(dur=round(self.dur, 4), caps=caps, cards=cards, runs=runs, wipes=wipes, punches=punches, overlays=self.overlays, flashes=self.flashes)
        self._html(spec)
        self._audio(edl, versions, music_default)
        print(f"composition : {pub}/index.html  {self.dur:.2f} s, {len([b for b in B if b['kind'] == 'broll'])} plans, "
              f"{len(cards)} cartes, {len(caps)} pages de sous-titres, {len(wipes)} transitions, {len(self.sfxs)} sons")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : tous les mots affichés, aucun plan trop court, aucun plan en double")
        return spec

    # ---------- bruitages propres à chaque carte (calés sur ses instants) ----------
    def _card_sfx(self, c):
        k, g = c["kind"], c.get
        if k == "chiffre" and g("tnum") + g("dnum", 0.9) > c["t1"] - 0.4:
            self.warn.append(f"carte {c['id']} : le chiffre finit de rouler à {g('tnum') + g('dnum', 0.9):.2f} s, la carte se ferme à {c['t1']:.2f} s (au moins 0,4 s plein)")
        for key in ("tnum", "tclick", "tstamp", "tover", "tslip", "tbreak", "thammer", "tmsg", "tseal", "tslots", "tq"):
            if g(key) is not None and g(key) > c["t1"] - 0.25:
                self.warn.append(f"carte {c['id']} ({k}) : {key} à {g(key):.2f} s, trop près de la fin de la carte ({c['t1']:.2f} s)")
        if k == "cta" or k == "fin":
            if g("tbtn") is not None: self.sfx("pop", g("tbtn"), -3)
            if g("tclick") is not None: self.sfx("click", g("tclick"), 0)
            if g("tdoc") is not None: self.sfx("swoosh", g("tdoc"), -6)
            if g("tstamp") is not None: self.sfx("stamp", g("tstamp") + 0.2, -3)
            if k == "fin" and g("tlogo") is not None: self.sfx("sparkle", g("tlogo"), -2)
        elif k == "logo":
            self.sfx("impact", g("tlogo"), -2); self.sfx("sparkle", g("tlogo") + 0.1, -3)
        elif k == "chiffre":
            self.sfx("pop", g("tnum"), -3); self.sfx("check", g("tnum") + g("dnum", 0.9) - 0.05, -6)
        elif k == "coches":
            for it in g("items", []): self.sfx("check", (it.get("tck") or it["t"]) + 0.2, -5)
        elif k == "calendrier":
            for i, _ in enumerate(g("slots") or [0, 0, 0]): self.sfx("pop", g("tslots") + i * 0.22, -5)
        elif k == "planning":
            self.sfx("glitch", g("tslip") + 0.3, -4)
        elif k == "budget":
            self.sfx("riser_short", g("tover") + 0.6, -6); self.sfx("hit", g("tover") + 0.5, -6)
        elif k == "metiers":
            if g("mode") == "chaos": self.sfx("slash", g("tbreak"), -4)
            elif g("mode") == "file":
                for i in range(len(g("names") or range(6))): self.sfx("textpop", g("tin") + i * 0.2, 0)
            elif g("mode") == "cote":
                if g("tstrike"): self.sfx("slash", g("tstrike"), -2)
            elif g("mode") == "pile":
                for i in range(len(g("names") or range(6))): self.sfx("hit", g("tin") + i * 0.16 + 0.32, -9)
                if g("tstrike"): self.sfx("slash", g("tstrike"), -2)
            else: self.sfx("sparkle", g("thub"), -6)
        elif k == "plan":
            self.sfx("write", g("tplan"), -6)
            if g("thammer"): self.sfx("hit", g("thammer"), 0)
        elif k == "tel":
            self.sfx("notif", g("tmsg"), -3)
        elif k == "carte":
            for p in g("pins", []): self.sfx("pop", p["t"], -8)
        elif k == "mosaique":
            for t in g("tiles", []): self.sfx("textpop", t["t"], 0)
        elif k == "sceau":
            self.sfx("stamp", g("tseal") + 0.25, -6)
        elif k == "combles":
            self.sfx("write", g("tdraw"), -6)
        elif k == "projet":
            if g("callout"): self.sfx("check", g("callout")["t"] + 0.15, -6)
            if g("merge"): self.sfx("hit", g("merge")["tjoin"] + 0.3, -8)
        elif k == "question":
            self.sfx("write", g("tq"), -6)
        elif k == "duo":
            for it in g("items", []): self.sfx("check" if it.get("ok") else "glitch", it["tmark"], -6)
        elif k == "appels":
            for i in range(len(g("calls") or [0, 1, 2, 3])): self.sfx("tick", g("tcalls") + i * 0.22, -2)
            self.sfx("glitch", g("tcalls") + 0.75, -5)
        elif k == "frise":
            self.sfx("swoosh", g("ta"), -6); self.sfx("check", g("tb") + 0.1, -5)
        elif k == "finitions":
            self.sfx("glitch", g("tbad") + 0.25, -5)
        elif k == "bilingue":
            self.sfx("pop", g("tfr"), -5); self.sfx("pop", g("ten"), -5)

    # ---------- sous-titres : pagination automatique ----------
    def _caps(self, b, o):
        ws = list(range(b["i"], b["j"])); pages = []; cur = []
        forced = o.get("pages")                                  # [(i0, i1), …] : pagination imposée
        if forced: pages = [list(range(a, z + 1)) for a, z in forced]
        else:
            for k in ws:
                cur.append(k); w = self.words[k]["w"]; chars = sum(len(self.words[q]["w"]) + 1 for q in cur)
                if re.search(r"[,.:?!»]$", w) or len(cur) >= 4 or chars >= 21: pages.append(cur); cur = []
            if cur: pages.append(cur)
            # une page d'un seul petit mot se colle à la suivante (ou à la précédente)
            k = 0
            while k < len(pages):
                p = pages[k]
                if len(p) == 1 and self.words[p[0]]["w"].lower().strip(",.:") in FONC and len(pages) > 1:
                    if k + 1 < len(pages): pages[k + 1] = p + pages[k + 1]
                    else: pages[k - 1] += p
                    pages.pop(k); continue
                k += 1
            # page trop brève (< 0,5 s) : fusion avec la suivante si elle reste lisible
            k = 0
            while k < len(pages) - 1:
                d = self.t(pages[k + 1][0]) - self.t(pages[k][0])
                if d < 0.5 and len(pages[k]) + len(pages[k + 1]) <= 5: pages[k] += pages.pop(k + 1); continue
                k += 1
        out = []
        nobox = set(o.get("nobox", ())); boxw = set(o.get("box", ()))
        for n, p in enumerate(pages):
            # le grand mot : le dernier mot plein de la page (avec ce qui le suit)
            content = [q for q in p if self.words[q]["w"].lower().strip(",.:?!«»  ") not in FONC]
            big0 = content[-1] if content else p[-1]
            if "big" in o and any(q in p for q in o["big"]): big0 = min(q for q in o["big"] if q in p)
            small = [q for q in p if q < big0]; big = [q for q in p if q >= big0]
            if len(" ".join(self.words[q]["w"] for q in small)) > 26 and len(big) == 1 and len(small) >= 3:
                pass
            t0 = max(b["t0"], self.tw(p[0]))
            t1 = max(b["t0"], self.tw(pages[n + 1][0])) if n + 1 < len(pages) else b["t1"]
            hard = n + 1 == len(pages)
            bigtxt = " ".join(self.words[q]["w"] for q in big); smalltxt = " ".join(self.words[q]["w"] for q in small)
            bsize = min(92, int(920 / max(1, len(bigtxt) * 0.78)))
            ssize = min(52, int(920 / max(1, len(smalltxt) * 0.68)))
            def fort(q):                                          # mot qui reçoit sa boîte d'or
                if q in nobox: return False
                if boxw: return q in boxw
                w = self.words[q]["w"].lower().strip(",.:?!«»\u202f ")
                return w not in FONC and w not in FAIBLE and len(w) >= 4 or w.isdigit()
            box = any(fort(q) for q in big)
            vis_last = t1 - max(t0, self.tw(p[-1]))
            if t1 - t0 < 0.42 or vis_last < 0.25:
                self.warn.append(f"sous-titre trop bref : « {smalltxt} {bigtxt} » {t1 - t0:.2f} s (dernier mot {vis_last:.2f} s) à {t0:.2f} s")
            out.append(dict(t0=round(t0, 3), t1=round(t1, 3), hard=hard, box=bool(box), bigSize=bsize, smallSize=ssize, top=o.get("ctop", 1150),
                            small=[dict(w=self.words[q]["w"], t=max(t0, self.tw(q)), k=q) for q in small],
                            big=[dict(w=self.words[q]["w"], t=max(t0, self.tw(q)), k=q, b=int(fort(q))) for q in big]))
        return out

    # ---------- HTML ----------
    def _html(self, spec):
        pub = self.pub
        for f in ("mona-sans.woff2", "martian-mono-cote.woff2"): shutil.copyfile(f"{KIT}/fonts/{f}", f"{pub}/assets/{f}")
        for f in ("logo_d_navy.png", "logo_d_light.png", "logo_full_light.png", "logo_full_navy.png", "logo_h_light.png", "logo_h_navy.png"):
            shutil.copyfile(f"{KIT}/img/{f}", f"{pub}/assets/{f}")
        shutil.copyfile(f"{KIT}/gsap.min.js", f"{pub}/assets/gsap.min.js"); shutil.copyfile(f"{KIT}/diag.js", f"{pub}/assets/diag.js")
        css = open(f"{KIT}/diag.css").read().replace('url("mona-sans.woff2")', 'url("assets/mona-sans.woff2")').replace('url("martian-mono-cote.woff2")', 'url("assets/martian-mono-cote.woff2")')
        d = f"{spec['dur']:.4f}"
        html = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/mona-sans.woff2" as="font" type="font/woff2" crossorigin/>
<link rel="preload" href="assets/martian-mono-cote.woff2" as="font" type="font/woff2" crossorigin/>
<script src="assets/gsap.min.js"></script>
<script src="assets/diag.js"></script>
<style>
{css}
</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="camwrap"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{d}" data-track-index="0" data-has-audio="false"></video></div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="scrim"></div>
  <div id="topscrim"></div>
  <div id="fontwarm"><span style="font-weight:800;font-stretch:110%">A</span><span style="font-weight:600">a</span><span style="font-family:Martian">a</span></div>
</div>
<script>
  if (typeof gsap === "undefined" || typeof DIAG === "undefined") {{ document.body.innerHTML = '<div style="position:absolute;inset:0;background:#f00;color:#fff;font-size:90px;padding:80px">GSAP / DIAG ABSENT : RENDU INVALIDE</div>'; }}
  window.__timelines = window.__timelines || {{}};
  window.SPEC = {json.dumps(spec, ensure_ascii=False)};
  window.__timelines["root"] = DIAG.build(window.SPEC);
</script>
</body></html>"""
        open(f"{pub}/index.html", "w").write(html)

    # ---------- son ----------
    def _audio(self, edl, versions, music_default):
        class _C(_signe.Comp):
            pass
        c = _C(self.pub)
        c.sfx_duck_db = 4.0
        for n, t, db in self.sfxs: c.sfx(n, t, db)
        self._comp = c
        if versions:
            c.mix_versions(versions)
            first = next(iter(versions)); shutil.copyfile(f"{self.pub}/assets/mix_{first}.wav", f"{self.pub}/assets/mix.wav")
        else:
            c.music = music_default or {}; c._mix()
