#!/usr/bin/env python3
"""Bande image des pubs motion design (kit_motion, repris de Diagonales) : fabrique <pub>/assets/cam.mp4 (1080×1920, 30 i/s) d'après edl.json, image par image.
   Repris du moteur Rawi, avec une lecture vidéo qui garde la définition : on découpe d'abord, dans la source en pleine
   résolution, la bande verticale que le mouvement va parcourir, PUIS on réduit (une vidéo 4K paysage recadrée en vertical
   reste nette ; réduire avant de recadrer l'aurait agrandie 2,5 fois).
   Plan (edl["shots"]) : {"f": [a, b], "src": chemin | "blank", "in": s (vidéo), "look": chantier|photo|stock,
                          "c0"/"c1": (cx, cy, zoom) au début / à la fin (fractions de la source ; zoom 1 = le plus grand cadre)}.
   "blank" = sous une carte (couleur de la toile, rien à fabriquer).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/bake.py" <pub> [--apercu]
     --apercu : 3 images par plan (début, milieu, fin), exactement le cadre fabriqué -> <pub>/build/apercu.jpg"""
import json, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import looks as L
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")); from decodage import hw   # décodage matériel des gros rushes (kit/decodage.py)

W, H, FPS = 1080, 1920, 30
pub = sys.argv[1].rstrip("/"); APERCU = "--apercu" in sys.argv
edl = json.load(open(f"{pub}/edl.json")); shots = edl["shots"]
N = sum(s["frames"] for s in edl["segments"])
CACHE = f"{pub}/build/src"; os.makedirs(CACHE, exist_ok=True)


def probe(path):
    st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height:stream_side_data=rotation", "-of", "json", path], capture_output=True, text=True).stdout)["streams"][0]
    w, h = int(st["width"]), int(st["height"])
    if any(abs(int(d.get("rotation", 0))) % 180 == 90 for d in st.get("side_data_list", [])): w, h = h, w    # téléphone tourné : ffmpeg redresse
    return w, h


def base(w, h):
    """plus grand cadre vertical (9:16) dans une image w×h"""
    bw = min(w, h * W / H); return bw, bw * H / W


def window(w, h, c):
    cx, cy, z = c; bw, bh = base(w, h); cw, ch = bw / z, bh / z
    x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
    return x, y, cw, ch


def sharpen(img, amount=0.4):
    b = cv2.GaussianBlur(img, (0, 0), 1.1)
    return cv2.addWeighted(img, 1 + amount, b, -amount, 0)


class Shot:
    def __init__(self, k, sh):
        self.k, self.sh = k, sh; self.a, self.b = sh["f"]
        self.src = sh["src"]; self.blank = self.src == "blank"; self.look = sh.get("look", "photo")
        self.video = (not self.blank) and os.path.splitext(self.src)[1].lower() in (".mp4", ".mov", ".m4v")
        self.c0 = tuple(sh.get("c0", (0.5, 0.5, 1.0))); self.c1 = tuple(sh.get("c1", (self.c0[0], self.c0[1], self.c0[2] * 1.05)))
        self.frames = None
        self.xf = 0; self.extra = 0      # fondu depuis le plan précédent (images) ; images à lire en plus pour le fondu du plan suivant

    def load(self):
        if self.frames is not None: return
        if self.blank: self.frames = [np.full((H, W, 3), (242, 242, 241), np.uint8)]; return
        if self.video:
            w0, h0 = probe(self.src); self.full = (w0, h0)
            need = self.b - self.a; n = need + self.extra
            # bande parcourue par le cadre (union des cadres de début et de fin), en pleine résolution, puis réduite
            xs, ys = [], []
            for c in (self.c0, self.c1):
                x, y, cw, ch = window(w0, h0, c); xs += [x, x + cw]; ys += [y, y + ch]
            xa, xb = int(max(0, min(xs)) // 2 * 2), int(min(w0, max(xs) + 1) // 2 * 2)
            ya, yb = int(max(0, min(ys)) // 2 * 2), int(min(h0, max(ys) + 1) // 2 * 2)
            k = min(1.0, (H * 1.04 * max(self.c0[2], self.c1[2])) / (yb - ya))          # assez de pixels pour le zoom le plus serré
            cw_, ch_ = int((xb - xa) * k) // 2 * 2, int((yb - ya) * k) // 2 * 2
            self.off, self.kk = (xa, ya), (cw_ / (xb - xa), ch_ / (yb - ya))
            r = subprocess.run(["ffmpeg", "-v", "error", *hw(self.src), "-ss", f"{max(self.sh.get('in', 0), 0):.4f}", "-i", self.src, "-vf",
                                f"fps={FPS},crop={xb - xa}:{yb - ya}:{xa}:{ya},scale={cw_}:{ch_}:flags=lanczos,format=rgb24,{L.LOOKS[self.look]},format=bgr24",
                                "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
            fr = np.frombuffer(r.stdout, np.uint8); m = len(fr) // (cw_ * ch_ * 3)
            if m < need: raise SystemExit(f"{os.path.basename(self.src)} : {m} images seulement à partir de {self.sh.get('in', 0):.2f} s (il en faut {need})")
            self.frames = [fr[i * cw_ * ch_ * 3:(i + 1) * cw_ * ch_ * 3].reshape(ch_, cw_, 3) for i in range(min(m, n))]
        else:
            key = f"{CACHE}/{abs(hash((self.src, self.look, self.c0[2], self.c1[2]))) % 10**10}.png"
            if not os.path.exists(key):
                img = cv2.imread(self.src, cv2.IMREAD_COLOR)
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
        u = u * u * (3 - 2 * u) * 0.35 + u * 0.65 if u <= 1 else 1 + (u - 1) * 0.65   # départ et arrivée adoucis ; au-delà (fondu) : même vitesse
        c = tuple(self.c0[i] + (self.c1[i] - self.c0[i]) * u for i in range(3))
        x, y, cw, ch = window(*self.full, c)
        x = (x - self.off[0]) * self.kk[0]; y = (y - self.off[1]) * self.kk[1]; cw *= self.kk[0]
        img = self.frames[min(max(f - self.a, 0), len(self.frames) - 1)] if self.video else self.frames[0]
        s = W / cw
        M = np.float32([[s, 0, -x * s], [0, s, -y * s]])
        out = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if s > 1.12: out = sharpen(out, 0.45 if s > 1.35 else 0.28)                        # source plus petite que la sortie
        return out


S = [Shot(k, sh) for k, sh in enumerate(shots)]
for p, q in zip(S, S[1:]):                       # fondu enchaîné (v3, défilés de réalisations) : seulement entre deux images
    if q.sh.get("xf") and not p.blank and not q.blank: q.xf = int(q.sh["xf"]); p.extra = q.xf
for p, q in zip(shots, shots[1:]): assert p["f"][1] == q["f"][0], f"trou ou chevauchement entre {p['f']} et {q['f']}"
assert shots[0]["f"][0] == 0 and shots[-1]["f"][1] == N, f"les plans couvrent {shots[0]['f'][0]}-{shots[-1]['f'][1]}, il faut 0-{N}"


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
    cols = 12
    while len(tiles) % cols: tiles.append(np.full((480, 270, 3), 60, np.uint8))
    g = np.vstack([np.hstack([cv2.copyMakeBorder(t, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(90, 90, 90)) for t in tiles[r:r + cols]])
                   for r in range(0, len(tiles), cols)])
    cv2.imwrite(f"{pub}/build/apercu.jpg", g, [cv2.IMWRITE_JPEG_QUALITY, 86]); print(f"aperçu : {pub}/build/apercu.jpg ({len(tiles) // 3} plans)")
    sys.exit()

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", f"format=rgb24,{L.RENDU},format=yuv444p,{L.GRAIN},format=yuv420p",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        f"{pub}/assets/cam.mp4"], stdin=subprocess.PIPE)
cur = 0; prev = None
for f in range(N):
    while S[cur].b <= f:
        if prev is not None: prev.frames = None
        prev = S[cur]; cur += 1
    s = S[cur]; img = s.render(f)
    if prev is not None:
        if s.xf and f < s.a + s.xf:                # l'image précédente continue de bouger sous le fondu
            a = (f - s.a + 1) / (s.xf + 1); a = a * a * (3 - 2 * a)
            img = cv2.addWeighted(prev.render(f), 1 - a, img, a, 0)
        else:
            prev.frames = None; prev = None
    enc.stdin.write(np.ascontiguousarray(img).tobytes())
    if f % 300 == 0: print(f"  {f / FPS:5.1f} s / {N / FPS:.1f} s", flush=True)
enc.stdin.close(); enc.wait()
print(f"-> {pub}/assets/cam.mp4 ({N} images, {len(S)} plans)")
