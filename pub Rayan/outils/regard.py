#!/usr/bin/env python3
"""REGARD DES YEUX (19/11, Signé : « on le voit regarder de côté sur toutes les créas, c'est chiant ») — kit/gaze.py ne voit que la
   TÊTE tournée ; ici on suit l'IRIS dans l'œil. Pour chaque image (pas : --pas, 1 = 30 i/s) de la bande caméra assets/cam.mp4 (ou d'un
   rush) : visage YuNet -> deux yeux -> dans une fenêtre autour de chaque œil, l'iris = la zone sombre ronde la plus marquée (filtre en
   disque sur l'image égalisée) ; décalage horizontal de l'iris par rapport au milieu des deux coins de l'œil estimés (blanc de l'œil
   de part et d'autre) -> « dx » en fraction de la largeur de l'œil (0 = regarde l'objectif ; ± 0,2 et plus = regard sur le côté).
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/regard.py" <pub> [--pas 1] [--planche t0 t1] [--seuil 0.12]
                    work/.venv/bin/python "pub Rayan/outils/regard.py" --rush 0033 t0 t1 [--planche]
   -> passages où les yeux partent (≥ 0,15 s), et regard_<pub>.json (dx par image) ; --planche : yeux agrandis avec dx, pour vérifier."""
import json, os, subprocess, sys
import numpy as np, cv2

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
args = sys.argv[1:]
def opt(name, default, n=1, cast=float):
    if name in args:
        i = args.index(name); v = args[i + 1:i + 1 + n]; del args[i:i + 1 + n]; return [cast(x) for x in v] if n > 1 else cast(v[0])
    return default
PAS = int(opt("--pas", 1)); SEUIL = opt("--seuil", 0.12); PL = opt("--planche", None, 2) if "--planche" in args and len(args) > args.index("--planche") + 2 and args[args.index("--planche") + 1][0].isdigit() else None
if "--planche" in args and PL is None: args.remove("--planche"); PL = (0, 1e9)

det = cv2.FaceDetectorYN_create(f"{ROOT}/work/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)
clahe = cv2.createCLAHE(2.0, (4, 4))


def frames(path, t0=0.0, t1=None, W=1080, H=1920, fps=30):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}"] + (["-t", f"{t1 - t0:.3f}"] if t1 else []) + ["-i", path, "-vf",
           f"fps={fps / PAS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE); n = W * H * 3; k = 0
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield t0 + k * PAS / fps, np.frombuffer(b, np.uint8).reshape(H, W, 3); k += 1


def oeil(gray, ex, ey, d):
    """-> (dx, patch) : position horizontale de l'iris dans l'œil, en fraction de la largeur de l'œil (− = vers la gauche de l'image)"""
    w, h = int(0.62 * d), int(0.30 * d); x0, y0 = int(ex - w / 2), int(ey - h / 2)
    if x0 < 0 or y0 < 0 or x0 + w > gray.shape[1] or y0 + h > gray.shape[0] or w < 20: return None, None
    P = clahe.apply(gray[y0:y0 + h, x0:x0 + w]); Pf = cv2.GaussianBlur(P, (0, 0), max(1.0, d * 0.012)).astype(np.float32)
    r = max(3, int(0.085 * d)); k = np.zeros((2 * r + 1, 2 * r + 1), np.float32); cv2.circle(k, (r, r), r, 1, -1); k /= k.sum()
    S = cv2.filter2D(Pf, -1, k, borderType=cv2.BORDER_REPLICATE)
    S[:, :r] = 1e9; S[:, -r:] = 1e9                                      # l'iris ne touche pas le bord de la fenêtre
    iy, ix = np.unravel_index(np.argmin(S), S.shape)
    # décalage de l'iris par rapport au repère YuNet de l'œil (centre GÉOMÉTRIQUE de l'œil, il ne suit pas la pupille) : mesuré sur la
    # pub 18 (38,47-38,60, coup d'œil vers la droite de l'image, l'image envoyée par l'utilisateur) +0,19 à +0,23 ; face caméra +0,02 ± 0,03.
    # (la 1re méthode, iris par rapport au blanc de l'œil, oscillait de ± 0,1 sur un regard droit : abandonnée)
    contraste = float(np.percentile(Pf, 90) - S.min())
    if contraste < 60: return None, P                                    # paupières fermées / clignement : pas de mesure
    return float((ix - w / 2) / w), P


def mesure(im):
    sm = cv2.resize(im, (540, 960)); _, f = det.detect(sm)
    if f is None or not len(f): return None
    v = max(f, key=lambda q: q[2] * q[3]) * 2
    re, le = v[4:6], v[6:8]; d = float(np.hypot(*(le - re)))
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    r1, p1 = oeil(g, *re, d); r2, p2 = oeil(g, *le, d)
    vals = [x for x in (r1, r2) if x is not None]
    if not vals: return None
    return dict(dx=float(np.mean(vals)), d=d, eyes=(p1, p2), box=v[:4])


def passages(T, DX, seuil, min_d=0.15):
    out = []; a = None
    for t, dx in zip(T, DX):
        bad = dx is not None and abs(dx) >= seuil
        if bad and a is None: a = t
        if not bad and a is not None:
            if t - a >= min_d: out.append((a, t))
            a = None
    if a is not None and T[-1] - a >= min_d: out.append((a, T[-1]))
    return out


def planche(rows, out):
    tiles = []
    for t, m in rows:
        tile = np.zeros((90, 260, 3), np.uint8)
        if m:
            for j, p in enumerate(m["eyes"]):
                if p is not None: tile[0:70, j * 130:j * 130 + 128] = cv2.cvtColor(cv2.resize(p, (128, 70)), cv2.COLOR_GRAY2BGR)
            col = (60, 60, 255) if abs(m["dx"]) >= SEUIL else (90, 220, 90)
            cv2.putText(tile, f"{t:6.2f}s dx {m['dx']:+.2f}", (4, 86), cv2.FONT_HERSHEY_SIMPLEX, 0.45, col, 1)
        else: cv2.putText(tile, f"{t:6.2f}s ?", (4, 86), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
        tiles.append(tile)
    while len(tiles) % 6: tiles.append(np.zeros((90, 260, 3), np.uint8))
    grid = np.vstack([np.hstack(tiles[i:i + 6]) for i in range(0, len(tiles), 6)])
    cv2.imwrite(out, grid); print("planche :", out)


if args and args[0] == "--rush":
    sys.path.insert(0, f"{ROOT}/kit"); import paths as P
    src = P.rush_file(args[1]); t0, t1 = float(args[2]), float(args[3]); name = f"rush_{args[1]}_{t0:.0f}"; outdir = f"{ROOT}/work"
    it = frames(src, t0, t1)
else:
    A = args[0].rstrip("/"); src = f"{A}/assets/cam.mp4"; name = os.path.basename(A); outdir = A; it = frames(src)
T, DX, rows = [], [], []
for t, im in it:
    m = mesure(im); T.append(round(t, 3)); DX.append(None if m is None else round(m["dx"], 3))
    if PL and PL[0] <= t <= PL[1]: rows.append((t, m))
BASE = float(np.median([x for x in DX if x is not None])) if any(x is not None for x in DX) else 0.0
DXr = [None if x is None else round(x - BASE, 3) for x in DX]               # par rapport à son regard habituel (objectif) dans cette pub
json.dump(dict(pas=PAS, t=T, dx=DXr, base=BASE), open(f"{outdir}/regard_{name}.json", "w"))
DX = DXr; P_ = passages(T, DX, SEUIL, min_d=0.06)
print(f"== {name} : {len(T)} images, visage trouvé sur {sum(x is not None for x in DX)} ; {len(P_)} passage(s) où les yeux partent "
      f"(|dx| ≥ {SEUIL} autour du regard habituel {BASE:+.3f}, ≥ 2 images) :")
for a, b in P_:
    seg = [abs(x) for t, x in zip(T, DX) if a <= t <= b and x is not None]
    sgn = np.mean([x for t, x in zip(T, DX) if a <= t <= b and x is not None])
    print(f"   {a:7.2f} - {b:7.2f} s  ({b - a:.2f} s)  max |dx| {max(seg):.2f}  vers {'la droite' if sgn > 0 else 'la gauche'} de l'image")
if rows: planche(rows, f"{outdir}/regard_{name}_planche.jpg")
