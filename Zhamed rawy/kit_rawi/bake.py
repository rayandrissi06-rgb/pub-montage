#!/usr/bin/env python3
"""Bande image du style Kart : fabrique assets/cam.mp4 (1080×1920, 30 i/s) d'après edl.json, image par image.
   Chaque plan (edl["shots"]) :
     {"f": [a, b], "src": "Zhamed rawy/kart group /…/DSC_0089.JPG", "look": "bw"}                        photo
     {"f": [a, b], "src": "Zhamed rawy/Vidéo Insta /kart_group/…mp4", "in": 16.0, "look": "reel"}         extrait de réel
     options : "c0"/"c1" = (cx, cy, zoom) au début / à la fin du plan (cx, cy en fraction de l'image source, zoom 1 = le plus grand
               cadre possible) -> lent mouvement de l'un à l'autre ; "layout": "frame" = image paysage posée en cadre sur fond noir
               (photos trop petites pour un plein cadre vertical net) ; "x": durée du fondu enchaîné AVEC le plan précédent (centré sur
               la coupe ; 0 = coupe franche) ; "seg": [début, fin] du plan d'origine dans le réel (contrôle : on ne déborde pas dessus).
   edl["veils"] = [[t0, t1, force]] : sous les cartons, l'image se floute et s'assombrit (rampes de 0,5 s).
   Mouvement en virgule flottante (cv2.warpAffine) : pas de saccade, contrairement à zoompan. Étalonnage par famille (looks.py)
   avant recadrage ; compensation du rendu HyperFrames (RENDU) puis grain, sur toute la bande.
   usage (racine) : work/.venv/bin/python "Zhamed rawy/kit_rawi/bake.py" <pub> [--apercu]
     --apercu : 3 images par plan (début, milieu, fin), exactement le cadre fabriqué, sans voile -> <pub>/build/apercu.jpg"""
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


def ffgrade_image(path, look):
    """photo -> tableau BGR étalonné, orientation EXIF appliquée (cv2 la lit ; ffmpeg non : on lui passe un PNG déjà tourné)"""
    key = f"{CACHE}/{abs(hash((path, look))) % 10**10}.png"
    if not os.path.exists(key):
        img = cv2.imread(path, cv2.IMREAD_COLOR)
        if img is None: raise SystemExit(f"photo illisible : {path}")
        tmp = key + ".raw.png"; cv2.imwrite(tmp, img)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-vf", f"format=rgb24,{L.LOOKS[look]}", "-frames:v", "1", key], check=True)
        os.remove(tmp)
    return cv2.imread(key, cv2.IMREAD_COLOR)


def ffgrade_clip(path, t0, n, look):
    """n images à 30 i/s à partir de t0 (étalonnées) -> liste de tableaux BGR"""
    st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=width,height:stream_side_data=rotation", "-of", "json", path], capture_output=True, text=True).stdout)["streams"][0]
    w, h = int(st["width"]), int(st["height"])
    if any(abs(int(d.get("rotation", 0))) % 180 == 90 for d in st.get("side_data_list", [])): w, h = h, w    # iPhone tourné : ffmpeg le redresse
    sc = ""
    if w > 1400:                                             # 4K : réduit à la lecture (1,25× la sortie suffit, sinon >1 Go par plan)
        k = 1350 / w; w, h = 1350, int(round(h * k / 2) * 2); sc = f"scale={w}:{h}:flags=lanczos,"
    r = subprocess.run(["ffmpeg", "-v", "error", *hw(path), "-ss", f"{max(t0, 0):.4f}", "-i", path, "-vf", f"fps={FPS},{sc}format=rgb24,{L.LOOKS[look]},format=bgr24",
                        "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    fr = np.frombuffer(r.stdout, np.uint8)
    k = len(fr) // (w * h * 3)
    if k < n: raise SystemExit(f"{os.path.basename(path)} : {k} images seulement à partir de {t0:.2f} s (il en faut {n}) — plan trop long")
    return [fr[i * w * h * 3:(i + 1) * w * h * 3].reshape(h, w, 3) for i in range(n)]


def sharpen(img, amount=0.45):
    b = cv2.GaussianBlur(img, (0, 0), 1.1)
    return cv2.addWeighted(img, 1 + amount, b, -amount, 0)


class Shot:
    def __init__(self, k, sh):
        self.k, self.sh = k, sh; self.a, self.b = sh["f"]
        nxt = shots[k + 1] if k + 1 < len(shots) else None
        self.pre = int(round(sh.get("x", 0) * FPS / 2))                      # images avant la coupe (fondu avec le précédent)
        self.post = int(round(nxt.get("x", 0) * FPS / 2)) if nxt else 0      # images après la coupe (fondu avec le suivant)
        self.frames = None; self.src = sh["src"]; self.look = sh.get("look", "photo")
        self.video = os.path.splitext(self.src)[1].lower() in (".mp4", ".mov", ".m4v")

    def load(self):
        if self.frames is not None: return
        if self.video:
            n = self.b - self.a + self.pre + self.post; t0 = self.sh["in"] - self.pre / FPS
            seg = self.sh.get("seg")
            if seg and (t0 < seg[0] - 0.02 or t0 + n / FPS > seg[1] + 0.02):
                print(f"  ⚠ plan {self.k} : {t0:.2f}-{t0 + n / FPS:.2f} s déborde du plan d'origine {seg} (coupe visible dans le réel)")
            self.frames = ffgrade_clip(self.src, t0, n, self.look)
        else:
            self.frames = [ffgrade_image(self.src, self.look)]
        img = self.frames[0]; self.sh_src = img.shape[1], img.shape[0]
        if not self.video:                                                   # photo : réduite pour que le plus grand cadre ≈ 1,25× la sortie
            w0 = self.base(*self.sh_src)[0]; s = min(1.0, 1.25 * self.outw() / w0)
            if s < 1: self.frames = [cv2.resize(img, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)]; self.sh_src = self.frames[0].shape[1], self.frames[0].shape[0]

    def outw(self): return W
    def out_h(self):
        if self.sh.get("layout") == "frame":
            w, h = self.sh_src; return int(round(W * h / w / 2) * 2)
        return H

    def base(self, w, h):
        """plus grand cadre au format de sortie dans l'image source"""
        if self.sh.get("layout") == "frame": return w, h
        bw = min(w, h * W / H); return bw, bw * H / W

    def render(self, f):
        """image f (numéro global) du plan -> image 1080×1920"""
        self.load()
        u = (f - self.a) / max(1, self.b - self.a - 1)                      # 0 -> 1 sur la durée du plan (déborde un peu dans les fondus)
        c0 = self.sh.get("c0", (0.5, 0.5, 1.0)); c1 = self.sh.get("c1", (c0[0], c0[1], c0[2] * 1.05))
        cx, cy, z = (c0[i] + (c1[i] - c0[i]) * u for i in range(3))
        img = self.frames[min(max(f - self.a + self.pre, 0), len(self.frames) - 1)] if self.video else self.frames[0]
        w, h = self.sh_src; bw, bh = self.base(w, h); cw, ch = bw / z, bh / z
        x = min(max(cx * w - cw / 2, 0), w - cw); y = min(max(cy * h - ch / 2, 0), h - ch)
        oh = self.out_h(); s = W / cw
        M = np.float32([[s, 0, -x * s], [0, s, -y * s]])
        out = cv2.warpAffine(img, M, (W, oh), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        if s > 1.15: out = sharpen(out, 0.5 if s > 1.4 else 0.3)            # source plus petite que la sortie (réel 720 px)
        if oh == H: return out
        canvas = np.full((H, W, 3), 10, np.uint8); top = int(self.sh.get("frame_y", 900) - oh / 2)
        canvas[top:top + oh] = out; return canvas


S = [Shot(k, sh) for k, sh in enumerate(shots)]
for p, q in zip(shots, shots[1:]): assert p["f"][1] == q["f"][0], f"trou ou chevauchement entre {p['f']} et {q['f']}"
assert shots[0]["f"][0] == 0 and shots[-1]["f"][1] == N, f"les plans couvrent {shots[0]['f'][0]}-{shots[-1]['f'][1]}, il faut 0-{N}"
for s in S:
    if (s.b - s.a) / FPS < 1.0: print(f"  ⚠ plan {s.k} : {(s.b - s.a) / FPS:.2f} s (saut d'image : au moins 1 s)")


def label(img, txt):
    cv2.rectangle(img, (0, 0), (W, 70), (0, 0, 0), -1)
    cv2.putText(img, txt, (14, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.25, (255, 255, 255), 2, cv2.LINE_AA); return img


if APERCU:
    tiles = []
    for s in S:
        for f in (s.a, (s.a + s.b) // 2, s.b - 1):
            tiles.append(cv2.resize(label(s.render(f), f"{s.k} {f / FPS:.1f}s {os.path.basename(s.src)[:22]}"), (270, 480), interpolation=cv2.INTER_AREA))
        s.frames = None
    cols = 12
    while len(tiles) % cols: tiles.append(np.full((480, 270, 3), 60, np.uint8))
    g = np.vstack([np.hstack([cv2.copyMakeBorder(t, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(90, 90, 90)) for t in tiles[r:r + cols]])
                   for r in range(0, len(tiles), cols)])
    cv2.imwrite(f"{pub}/build/apercu.jpg", g, [cv2.IMWRITE_JPEG_QUALITY, 86]); print(f"aperçu : {pub}/build/apercu.jpg ({len(S)} plans)")
    sys.exit()

veils = edl.get("veils", [])


def veil_at(t):
    v = 0.0
    for t0, t1, force in veils:
        if t0 - 0.5 <= t <= t1 + 0.5:
            r = min(1, (t - (t0 - 0.5)) / 0.5, ((t1 + 0.5) - t) / 0.5); v = max(v, force * (r * r * (3 - 2 * r)))
    return v


enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", f"format=rgb24,{L.RENDU},format=yuv444p,{L.GRAIN},format=yuv420p",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        f"{pub}/assets/cam.mp4"], stdin=subprocess.PIPE)
cur = 0
for f in range(N):
    while S[cur].b <= f:
        cur += 1
        if cur >= 2: S[cur - 2].frames = None                                 # le plan d'avant reste chargé pour le fondu
    s = S[cur]; img = s.render(f).astype(np.float32)
    nx = S[cur + 1] if cur + 1 < len(S) else None
    if nx is not None and nx.pre and f >= s.b - nx.pre:                       # fondu vers le plan suivant
        k = (f - (s.b - nx.pre) + 0.5) / (2 * nx.pre); img = img * (1 - k) + nx.render(f).astype(np.float32) * k
    elif s.pre and f < s.a + s.pre and cur > 0:                               # fin du fondu depuis le précédent
        k = 0.5 + (f - s.a + 0.5) / (2 * s.pre); pv = S[cur - 1]; img = pv.render(f).astype(np.float32) * (1 - k) + img * k
    v = veil_at(f / FPS)
    if v > 0.01:
        img = cv2.GaussianBlur(img, (0, 0), 1 + 15 * v) * (1 - 0.58 * v)
    enc.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    if f % 300 == 0: print(f"  {f / FPS:5.1f} s / {N / FPS:.1f} s", flush=True)
enc.stdin.close(); enc.wait()
print(f"-> {pub}/assets/cam.mp4 ({N} images, {len(S)} plans)")
