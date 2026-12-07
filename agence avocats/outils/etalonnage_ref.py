"""Étalonnage de la réf (autre monteur) retrouvé sur le même tournage : on cale l'image brute de la caméra 2 sur l'image de la réf
   (même instant cherché à ±1 s, même cadrage par similitude), puis on ajuste une correspondance couleur RGB -> RGB (polynôme de degré 3)
   écrite en LUT 3D (.cube, 33³) pour ffmpeg lut3d. Contrôle : écart moyen avant / après, et vignettage restant selon le rayon.
   usage (racine) : work/.venv/bin/python "agence avocats/outils/etalonnage_ref.py" <ref.mp4> <sortie.cube> t_ref:t_rush …"""
import sys, subprocess, itertools, numpy as np, cv2
sys.path.insert(0, "agence avocats/outils")
from cadrage_ref import image, similitude, CAM2

def rafale(t0, dur, w=540, h=960):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", CAM2, "-vf", f"transpose=2,scale={w}:{h}",
           "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    b = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(-1, h, w, 3)

def masque(h=1920, w=1080):
    m = np.ones((h, w), bool); m[:300] = False; m[980:1330] = False; return m

def termes(x):   # x : N×3 dans [0,1]
    r, g, b = x.T; c = [np.ones_like(r)]
    for d in (1, 2, 3):
        for e in itertools.combinations_with_replacement((r, g, b), d): c.append(np.prod(e, axis=0))
    return np.stack(c, 1)

def paires(ref_mp4, tref, trush):
    R = image(ref_mp4, tref)
    best = None
    for k, fr in enumerate(rafale(trush - 1.0, 2.0)):
        big = cv2.resize(fr, (1080, 1920))
        M, n = similitude(R, big)
        if M is None or n < 30: continue
        W = cv2.warpAffine(big, M, (1080, 1920), borderValue=(0, 0, 0))
        val = cv2.warpAffine(np.ones((1920, 1080), np.uint8), M, (1080, 1920)) > 0
        m = masque() & val
        a = cv2.cvtColor(R, cv2.COLOR_BGR2GRAY)[m].astype(float); b = cv2.cvtColor(W, cv2.COLOR_BGR2GRAY)[m].astype(float)
        ncc = np.corrcoef(a, b)[0, 1]
        if best is None or ncc > best[0]: best = (ncc, trush - 1.0 + k / 25, W, m)
    ncc, t, W, m = best
    print(f"  réf {tref} <-> brut {t:.2f}  corrélation {ncc:.3f}")
    # flou léger contre les petits décalages, sous-échantillonnage
    Rb, Wb = cv2.GaussianBlur(R, (0, 0), 3), cv2.GaussianBlur(W, (0, 0), 3)
    m = cv2.erode(m.astype(np.uint8), np.ones((15, 15))) > 0
    ys, xs = np.nonzero(m); sel = np.random.default_rng(0).choice(len(ys), min(60000, len(ys)), replace=False)
    ys, xs = ys[sel], xs[sel]
    return Wb[ys, xs][:, ::-1] / 255.0, Rb[ys, xs][:, ::-1] / 255.0, np.hypot(xs - 540, ys - 960) / 1101

if __name__ == "__main__":
    ref_mp4, out = sys.argv[1], sys.argv[2]
    X, Y, D = [], [], []
    for a in sys.argv[3:]:
        x, y, d = paires(ref_mp4, *map(float, a.split(":"))); X.append(x); Y.append(y); D.append(d)
    X, Y, D = np.concatenate(X), np.concatenate(Y), np.concatenate(D)
    A = termes(X); lam = 1e-3
    C = np.linalg.solve(A.T @ A + lam * np.eye(A.shape[1]), A.T @ Y)
    P = np.clip(A @ C, 0, 1)
    print(f"écart moyen (sur 255) : brut {np.abs(X - Y).mean() * 255:.1f}  ->  après LUT {np.abs(P - Y).mean() * 255:.1f}")
    lum = lambda z: z @ [0.2126, 0.7152, 0.0722]
    for r0 in np.arange(0, 1.0, 0.1):
        s = (D >= r0) & (D < r0 + 0.1)
        if s.sum() > 200: print(f"  rayon {r0:.1f}-{r0 + .1:.1f} : réf/LUT luminance {np.median(lum(Y[s]) / np.maximum(lum(P[s]), 1e-3)):.3f}")
    N = 33; g = np.linspace(0, 1, N)
    b_, g_, r_ = np.meshgrid(g, g, g, indexing="ij")          # .cube : R varie le plus vite
    grid = np.stack([r_.ravel(), g_.ravel(), b_.ravel()], 1)
    L = np.clip(termes(grid) @ C, 0, 1)
    with open(out, "w") as f:
        f.write(f'TITLE "ref ScaleLabs"\nLUT_3D_SIZE {N}\n')
        for v in L: f.write(f"{v[0]:.5f} {v[1]:.5f} {v[2]:.5f}\n")
    print("écrit", out)
