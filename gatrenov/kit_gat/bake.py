#!/usr/bin/env python3
"""Bande image des pubs GhattRenov : fabrique <pub>/assets/cam.mp4 (1080×1920, 30 i/s) d'après edl.json, image par image.
   Repris de client Rayan/kit_motion/bake.py (on découpe dans la source en pleine résolution la bande que le mouvement parcourt,
   PUIS on réduit ; lents mouvements c0 -> c1 en virgule flottante), avec les transitions de la vidéo de référence :
     whip   filé de caméra : le plan sort en glissant avec un flou de bouger directionnel, le suivant arrive de l'autre côté
            (centré sur la coupe, 2×h images) — dir l / r / u / d = sens du mouvement de l'image ;
     iris   anneau bleu flou qui s'ouvre au centre et révèle le plan suivant (n images à partir de la coupe) ;
     xf     fondu enchaîné (n images à partir de la coupe, l'image précédente continue de bouger) ;
     reveal avant / après : le plan suivant (« après ») gagne l'image de gauche à droite derrière un filet blanc (n images).
   Plan (edl["shots"]) : {"f": [a, b], "src": chemin | "blank", "color": "#15283d" (blank), "in": s (vidéo), "look": photo|stock,
                          "c0"/"c1": (cx, cy, zoom), "tr": {"kind": …, "dir", "h", "n"}, "blur": px (fond derrière le téléphone),
                          "dark": 0-1}.
   usage (racine) : work/.venv/bin/python gatrenov/kit_gat/bake.py <pub> [--apercu]
     --apercu : 3 images par plan (début, milieu, fin), exactement le cadre fabriqué -> <pub>/build/apercu.jpg"""
import json, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import looks as L
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")); from decodage import hw   # décodage matériel des gros rushes

W, H, FPS = 1080, 1920, 30
pub = sys.argv[1].rstrip("/"); APERCU = "--apercu" in sys.argv
edl = json.load(open(f"{pub}/edl.json")); shots = edl["shots"]
N = sum(s["frames"] for s in edl["segments"])
CACHE = f"{pub}/build/src"; os.makedirs(CACHE, exist_ok=True)
BLEU = (215, 91, 31)                              # anneau de l'iris (#1F5BD7, en BGR)


def probe(path):
    st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height:stream_side_data=rotation", "-of", "json", path], capture_output=True, text=True).stdout)["streams"][0]
    w, h = int(st["width"]), int(st["height"])
    if any(abs(int(d.get("rotation", 0))) % 180 == 90 for d in st.get("side_data_list", [])): w, h = h, w
    return w, h


def base(w, h):
    bw = min(w, h * W / H); return bw, bw * H / W


def window(w, h, c):
    cx, cy, z = c; bw, bh = base(w, h); cw, ch = bw / z, bh / z
    x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return x, y, cw, ch


def sharpen(img, amount=0.4):
    b = cv2.GaussianBlur(img, (0, 0), 1.1)
    return cv2.addWeighted(img, 1 + amount, b, -amount, 0)


def hexbgr(h): h = h.lstrip("#"); return (int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16))


class Shot:
    def __init__(self, k, sh):
        self.k, self.sh = k, sh; self.a, self.b = sh["f"]
        self.src = sh["src"]; self.blank = self.src == "blank"; self.look = sh.get("look", "photo")
        self.video = (not self.blank) and os.path.splitext(self.src)[1].lower() in (".mp4", ".mov", ".m4v")
        self.c0 = tuple(sh.get("c0", (0.5, 0.5, 1.0))); self.c1 = tuple(sh.get("c1", (self.c0[0], self.c0[1], self.c0[2] * 1.05)))
        self.tr = sh.get("tr") or {}; self.frames = None; self.extra = 0; self.pre = 0
        self.blur, self.dark = sh.get("blur", 0), sh.get("dark", 0)

    def load(self):
        if self.frames is not None: return
        if self.blank: self.frames = [np.full((H, W, 3), hexbgr(self.sh.get("color", "#15283d")), np.uint8)]; return
        if self.video:
            w0, h0 = probe(self.src); self.full = (w0, h0)
            n = self.b - self.a + self.extra
            xs, ys = [], []
            for c in (self.c0, self.c1):
                x, y, cw, ch = window(w0, h0, c); xs += [x, x + cw]; ys += [y, y + ch]
            xa, xb = int(max(0, min(xs)) // 2 * 2), int(min(w0, max(xs) + 1) // 2 * 2)
            ya, yb = int(max(0, min(ys)) // 2 * 2), int(min(h0, max(ys) + 1) // 2 * 2)
            k = min(1.0, (H * 1.04 * max(self.c0[2], self.c1[2])) / (yb - ya))
            cw_, ch_ = int((xb - xa) * k) // 2 * 2, int((yb - ya) * k) // 2 * 2
            self.off, self.kk = (xa, ya), (cw_ / (xb - xa), ch_ / (yb - ya))
            r = subprocess.run(["ffmpeg", "-v", "error", *hw(self.src), "-ss", f"{max(self.sh.get('in', 0), 0):.4f}", "-i", self.src, "-vf",
                                f"fps={FPS},crop={xb - xa}:{yb - ya}:{xa}:{ya},scale={cw_}:{ch_}:flags=lanczos,format=rgb24,{L.LOOKS[self.look]},format=bgr24",
                                "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
            fr = np.frombuffer(r.stdout, np.uint8); m = len(fr) // (cw_ * ch_ * 3)
            if m < self.b - self.a: raise SystemExit(f"{os.path.basename(self.src)} : {m} images seulement à partir de {self.sh.get('in', 0):.2f} s (il en faut {self.b - self.a})")
            self.frames = [fr[i * cw_ * ch_ * 3:(i + 1) * cw_ * ch_ * 3].reshape(ch_, cw_, 3) for i in range(min(m, n))]
        else:
            key = f"{CACHE}/{abs(hash((self.src, self.look, self.c0[2], self.c1[2]))) % 10**10}.png"
            if not os.path.exists(key):
                img = cv2.imread(self.src, cv2.IMREAD_COLOR)            # (cv2 redresse selon l'EXIF)
                if img is None: raise SystemExit(f"photo illisible : {self.src}")
                h, w = img.shape[:2]; bw, bh = base(w, h); s = min(1.0, 1.3 * W * max(self.c0[2], self.c1[2]) / bw)
                if s < 1: img = cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
                tmp = key + ".raw.png"; cv2.imwrite(tmp, img)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-vf", f"format=rgb24,{L.LOOKS[self.look]}", "-frames:v", "1", key], check=True)
                os.remove(tmp)
            img = cv2.imread(key, cv2.IMREAD_COLOR); self.frames = [img]
            self.full = (img.shape[1], img.shape[0]); self.off, self.kk = (0, 0), (1.0, 1.0)

    def render(self, f):
        self.load()
        if self.blank: return self.frames[0]
        u = (f - self.a) / max(1, self.b - self.a - 1)
        if u < 0: u = u * 0.65
        elif u <= 1: u = u * u * (3 - 2 * u) * 0.35 + u * 0.65
        else: u = 1 + (u - 1) * 0.65
        c = tuple(self.c0[i] + (self.c1[i] - self.c0[i]) * u for i in range(3))
        x, y, cw, ch = window(*self.full, c)
        x = (x - self.off[0]) * self.kk[0]; y = (y - self.off[1]) * self.kk[1]; cw *= self.kk[0]
        img = self.frames[min(max(f - self.a, 0), len(self.frames) - 1)] if self.video else self.frames[0]
        s = W / cw
        M = np.float32([[s, 0, -x * s], [0, s, -y * s]])
        out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if s > 1.12: out = sharpen(out, 0.45 if s > 1.35 else 0.28)
        if self.blur: out = cv2.GaussianBlur(out, (0, 0), self.blur)
        if self.dark: out = cv2.convertScaleAbs(out, alpha=1 - self.dark)
        return out


S = [Shot(k, sh) for k, sh in enumerate(shots)]
for p, q in zip(shots, shots[1:]): assert p["f"][1] == q["f"][0], f"trou ou chevauchement entre {p['f']} et {q['f']}"
assert shots[0]["f"][0] == 0 and shots[-1]["f"][1] == N, f"les plans couvrent {shots[0]['f'][0]}-{shots[-1]['f'][1]}, il faut 0-{N}"

# fenêtres de transition : (début, fin, plan précédent, plan suivant, transition)
WIN = []
for p, q in zip(S, S[1:]):
    t = q.tr; k = t.get("kind")
    if not k or k == "cut": continue
    c = q.a
    if k == "whip": h = t.get("h", 4); w0, w1 = c - h, c + h
    else: w0, w1 = c, c + t.get("n", {"iris": 12, "xf": 8, "reveal": 24}[k])
    w0 = max(w0, p.a + 1); w1 = min(w1, q.b - 1)
    WIN.append((w0, w1, p, q, t)); p.extra = max(p.extra, w1 - p.b + 1)

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
DIST = np.sqrt((XX - W / 2) ** 2 + (YY - H / 2) ** 2)


def shift_blur(img, dx, dy, ln, vert):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if ln > 2: out = cv2.blur(out, (1, ln) if vert else (ln, 1))
    return out


def trans(f, w):
    w0, w1, p, q, t = w; k = t["kind"]; n = w1 - w0; u = (f - w0 + 0.5) / n
    if k == "whip":
        d = t.get("dir", "l"); vert = d in "ud"; sg = -1 if d in "lu" else 1
        amp = (H if vert else W) * 0.55
        def side(img, s, sgn):
            off = sgn * amp * s * s; ln = int(6 + 300 * s)
            return shift_blur(img, 0 if vert else off, off if vert else 0, ln, vert)
        if u < 0.5: out = side(p.render(f), u / 0.5, sg)
        else: out = side(q.render(f), (1 - u) / 0.5, -sg)
        if 0.38 < u < 0.62:                                         # raccord : les deux plans flous se mêlent (50/50 sur la coupe)
            a = 0.5 - abs(u - 0.5) / 0.24
            o = side(q.render(f), (1 - u) / 0.5, -sg) if u < 0.5 else side(p.render(f), u / 0.5, sg)
            out = cv2.addWeighted(out, 1 - a, o, a, 0)
        return out
    a, b = p.render(f), q.render(f)
    if k == "xf":
        e = u * u * (3 - 2 * u); return cv2.addWeighted(a, 1 - e, b, e, 0)
    if k == "iris":
        e = u ** 1.35; R = 60 + e * 1250; wid = 55 + 90 * u
        bb = cv2.GaussianBlur(b, (0, 0), 1 + 10 * (1 - u)); aa = cv2.GaussianBlur(a, (0, 0), 1 + 8 * u)
        m = np.clip((R - DIST) / 28 + 0.5, 0, 1)[..., None]
        out = aa * (1 - m) + bb * m
        ring = np.exp(-((DIST - R) / wid) ** 2)[..., None] * (0.9 - 0.45 * u)
        out = out * (1 - ring) + np.array(BLEU, np.float32) * ring
        return np.clip(out, 0, 255).astype(np.uint8)
    if k == "reveal":
        e = u * u * (3 - 2 * u); x = e * W
        m = np.clip((x - XX) / 3 + 0.5, 0, 1)[..., None]
        out = a * (1 - m) + b * m
        line = np.exp(-((XX - x) / 4.0) ** 2)[..., None]; shade = np.exp(-((XX - x - 14) / 22.0) ** 2)[..., None] * 0.35
        out = out * (1 - shade) * (1 - line) + 255 * line
        return np.clip(out, 0, 255).astype(np.uint8)
    raise SystemExit(f"transition inconnue : {k}")


def frame(f):
    for w in WIN:
        if w[0] <= f < w[1]: return trans(f, w)
    s = next(s for s in S if s.a <= f < s.b)
    return s.render(f)


def label(img, txt):
    img = img.copy(); cv2.rectangle(img, (0, 0), (W, 70), (0, 0, 0), -1)
    cv2.putText(img, txt, (14, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA); return img


if APERCU:
    tiles = []
    for s in S:
        if s.blank: continue
        for f in (s.a, (s.a + s.b) // 2, s.b - 1):
            tiles.append(cv2.resize(label(s.render(f), f"{s.k} {f / FPS:.1f}s {os.path.basename(s.src)[:20]}"), (270, 480), interpolation=cv2.INTER_AREA))
        s.frames = None
    for w in WIN:                                                     # milieu de chaque transition
        f = (w[0] + w[1]) // 2
        tiles.append(cv2.resize(label(trans(f, w), f"{w[4]['kind']} {f / FPS:.1f}s"), (270, 480), interpolation=cv2.INTER_AREA))
        w[2].frames = None; w[3].frames = None
    cols = 12
    while len(tiles) % cols: tiles.append(np.full((480, 270, 3), 60, np.uint8))
    g = np.vstack([np.hstack([cv2.copyMakeBorder(t, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(90, 90, 90)) for t in tiles[r:r + cols]])
                   for r in range(0, len(tiles), cols)])
    cv2.imwrite(f"{pub}/build/apercu.jpg", g, [cv2.IMWRITE_JPEG_QUALITY, 86]); print(f"aperçu : {pub}/build/apercu.jpg ({len(S)} plans, {len(WIN)} transitions)")
    sys.exit()

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", f"format=rgb24,{L.RENDU},{L.VIGNETTE},format=yuv444p,{L.GRAIN},format=yuv420p",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        f"{pub}/assets/cam.mp4"], stdin=subprocess.PIPE)
for f in range(N):
    enc.stdin.write(np.ascontiguousarray(frame(f)).tobytes())
    for s in S:                                                       # libère les plans passés (fenêtres de transition comprises)
        if s.frames is not None and s.b + s.extra + 2 < f: s.frames = None
    if f % 300 == 0: print(f"  {f / FPS:5.1f} s / {N / FPS:.1f} s", flush=True)
enc.stdin.close(); enc.wait()
print(f"-> {pub}/assets/cam.mp4 ({N} images, {len(S)} plans, {len(WIN)} transitions)")
