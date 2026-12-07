#!/usr/bin/env python3
"""Fabrique la BANDE TABLETTE (assets/tab.mp4, 1080×750, 30 i/s) d'après edl.json : pour chaque morceau du montage, le même
   passage de l'enregistrement d'écran (temps tablette = temps caméra - L, edl["tablettes"]), donc synchronisé avec la voix et
   la caméra, coupe pour coupe.
   Image : kit_tab/tablette.py (interface Miro masquée, quadrillage blanchi, encre épaissie, fond papier).
   Cadrage : un « cadreur » virtuel qui ne bouge que s'il le faut — le cadre contient toute l'encre visible avec une marge ;
   quand de l'encre va en sortir (il écrit plus loin, il déplace le tableau) ou que le cadre est devenu trop large pour ce qui
   reste (tableau effacé), il se recadre en douceur (0,6 s) sur ce qui sera écrit dans les 3 s suivantes ; zoom max 1,6.
   Écrans parasites (centre de contrôle, menu grisé, rotation) : la dernière image propre reste affichée.
   usage (racine du projet) : work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_tab.py" <dossier vidéo> [--apercu]
   --apercu : n'encode pas la vidéo, écrit build/tab_info.json (1re encre, cadres) et une planche build/apercu_tab.jpg"""
import json, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablette as TB

OW, OH, FPS = 1080, 750, 30
AR = OW / OH                               # 1,44 = format de l'écran de l'iPad
MIN_W = TB.SW / 1.6                        # zoom max 1,6
LOOK = 3 * FPS                             # anticipation du cadreur
TRANS = 18                                 # durée d'un recadrage (images)

vid = sys.argv[1].rstrip("/"); apercu = "--apercu" in sys.argv
edl = json.load(open(f"{vid}/edl.json")); tabs = edl["tablettes"]
import re
rnum = lambda p: re.search(r"_(\d{4})_D", os.path.basename(p)).group(1)


def frames(src, t0, n, w, h):
    """n images (gris w×h) de src à partir de t0 (temps tablette, peut être < 0 : images vides avant le début)"""
    pre = min(n, max(0, int(round(-t0 * FPS)))); t0 = max(0.0, t0); m = n - pre   # morceau tout entier avant l'enregistrement (accroche v12) : n images vides, pas plus
    out = [None] * pre
    if m > 0:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.4f}", "-i", src, "-vf", f"fps={FPS},scale={w}:{h}:flags=area,format=gray",
                              "-frames:v", str(m), "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
        last = None
        for _ in range(m):
            b = p.stdout.read(w * h)
            if len(b) < w * h: break
            last = np.frombuffer(b, np.uint8).reshape(h, w); out.append(last)
        p.wait()
    while len(out) < n: out.append(out[-1] if out else None)       # fin de l'enregistrement : dernière image
    return out


def fit(box):
    """cadre (cx, cy, w) au format 1,44 qui contient box avec une marge, zoom limité, dans l'image"""
    if box is None: return np.array([TB.SW / 2, TB.SH / 2, TB.SW], np.float32)
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    w = max(MIN_W, (bw + 0.16 * bw + 140), (bh + 0.16 * bh + 140) * AR); w = min(w, TB.SW)
    h = w / AR; cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
    cx = min(max(cx, w / 2), TB.SW - w / 2); cy = min(max(cy, h / 2), TB.SH - h / 2)
    return np.array([cx, cy, w], np.float32)


def inside(box, c, tol=0.0):
    if box is None: return True
    cx, cy, w = c; h = w / AR
    return box[0] >= cx - w / 2 - tol and box[2] <= cx + w / 2 + tol and box[1] >= cy - h / 2 - tol and box[3] <= cy + h / 2 + tol


def union(bs):
    bs = [b for b in bs if b is not None]
    if not bs: return None
    a = np.array(bs); return np.array([a[:, 0].min(), a[:, 1].min(), a[:, 2].max(), a[:, 3].max()], np.float32)


def path(boxes):
    """trajectoire du cadre pour un morceau : recadrages rares et doux"""
    n = len(boxes); cur = fit(union(boxes[:LOOK])); P = [cur.copy() for _ in range(n)]
    loose = 0; t = 0
    while t < n:
        b = boxes[t]
        need = not inside(b, cur, tol=10)
        if b is not None:
            area_need = fit(b)[2] ** 2; loose = loose + 1 if cur[2] ** 2 > 2.2 * area_need else 0
        if need or loose > 45:
            new = fit(union(boxes[t:t + LOOK]))
            s = max(0, t - (TRANS * 2 // 3) if need else t)            # le recadrage commence un peu avant que l'encre sorte
            for k in range(TRANS):
                if s + k >= n: break
                u = (k + 1) / TRANS; u = u * u * (3 - 2 * u)            # ease in-out
                P[s + k] = cur + (new - cur) * u
            for k in range(s + TRANS, n): P[k] = new.copy()
            cur = new; loose = 0; t = s + TRANS; continue
        P[t] = cur.copy(); t += 1
    return P


# ---- passe 1 : encre visible (quart de résolution), écrans parasites ----------------------------------------------------------
QW, QH = TB.SW // 4, TB.SH // 4
UIq = [(a // 4, b // 4, c // 4, d // 4) for a, b, c, d in TB.UI]
plan = []; f0 = 0; first_ink = None; first_write = None
for k, s in enumerate(edl["segments"]):
    r = rnum(s["src"]); tab = tabs[r]; t0 = s["in"] - tab["L"]; n = s["frames"]
    fr = frames(tab["src"], t0, n, QW, QH)
    boxes, bad, amt = [], [], []
    for g in fr:
        if g is None: boxes.append(None); bad.append(True); amt.append(None); continue
        m = float(g[50:375:4, 50:575:4].mean())
        if m < 222: boxes.append(None); bad.append(True); amt.append(None); continue        # gris / noir : centre de contrôle, menu, rotation
        q = g < 205
        if TB.banniere(g, 4): x0, y0, x1, y1 = [v // 4 for v in TB.BANNER]; q[y0:y1, x0:x1] = False      # notification iOS
        for a, b, c, d in UIq: q[b:d, a:c] = False
        boxes.append(TB.ink_box(q)); bad.append(False); amt.append(int(q.sum()))
    # image propre la plus proche pour les écrans parasites
    good = [i for i, x in enumerate(bad) if not x]
    src_idx = [min(good, key=lambda j: (j > i, abs(j - i))) if good else None for i in range(n)] if good else [None] * n
    bx = [boxes[j] if j is not None else None for j in src_idx]
    if first_ink is None:
        hit = next((i for i, b in enumerate(bx) if b is not None), None)
        if hit is not None: first_ink = (f0 + hit) / FPS
    if first_write is None:                       # 1er instant où il ÉCRIT (l'encre augmente), pas seulement de l'encre déjà là
        ok = [i for i in range(1, n) if amt[i] is not None and amt[i - 1] is not None and 15 < amt[i] - amt[i - 1] < 4000]
        if ok: first_write = (f0 + ok[0]) / FPS
    plan.append(dict(seg=k, t0=t0, n=n, src=tab["src"], idx=src_idx, path=[c.tolist() for c in path(bx)],
                     parasites=int(sum(bad)), vide=int(sum(b is None for b in bx))))
    print(f"morceau {k:2d} : tablette {t0:7.2f} s, {n} images, {sum(bad)} parasites, {sum(b is None for b in bx)} sans encre", flush=True)
    f0 += n
os.makedirs(f"{vid}/build", exist_ok=True); os.makedirs(f"{vid}/assets", exist_ok=True)
json.dump({"first_ink": first_ink, "first_write": first_write, "morceaux": [{k: v for k, v in p.items() if k not in ("idx", "path")} for p in plan]},
          open(f"{vid}/build/tab_info.json", "w"), indent=1)
print("1re encre à", first_ink, "s ; il commence à écrire à", first_write, "s")

# ---- passe 2 : image finale -----------------------------------------------------------------------------------------------------
def render_frame(g_full, c):
    v, _ = TB.clean(g_full); cx, cy, w = c; h = w / AR
    return TB.colorize(v, (cx - w / 2, cy - h / 2, w, h), OW, OH)


if apercu:
    shots = []
    for p in plan:
        for i in np.linspace(0, p["n"] - 1, 2).astype(int):
            j = p["idx"][i]
            if j is None: continue
            g = frames(p["src"], p["t0"] + j / FPS, 1, TB.SW, TB.SH)[0]
            if g is not None: shots.append(cv2.resize(render_frame(g, p["path"][i]), (360, 250)))
    rows = [np.hstack(shots[r:r + 6] + [np.zeros((250, 360, 3), np.uint8)] * (6 - len(shots[r:r + 6]))) for r in range(0, len(shots), 6)]
    cv2.imwrite(f"{vid}/build/apercu_tab.jpg", np.vstack(rows)); print("->", f"{vid}/build/apercu_tab.jpg")
    sys.exit()

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", "15", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        "-video_track_timescale", "30000", f"{vid}/assets/tab.mp4"], stdin=subprocess.PIPE)
blank = np.empty((OH, OW, 3), np.uint8); blank[:] = TB.PAPER.astype(np.uint8)


def stream(src, t0, n):
    """images pleine résolution une à une (None avant le début de l'enregistrement ; la dernière répétée après la fin)"""
    pre = min(n, max(0, int(round(-t0 * FPS)))); m = n - pre; sz = TB.SW * TB.SH
    for _ in range(pre): yield None
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{max(0.0, t0):.4f}", "-i", src, "-vf", f"fps={FPS},format=gray",
                           "-frames:v", str(max(m, 0)), "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    last = None
    for _ in range(max(m, 0)):
        b = pr.stdout.read(sz)
        if len(b) == sz: last = np.frombuffer(b, np.uint8).reshape(TB.SH, TB.SW)
        yield last
    pr.stdout.close(); pr.wait()


prev = None                                               # dernière image propre du morceau précédent
for p in plan:
    last = None; pending = 0
    for i, g in enumerate(stream(p["src"], p["t0"], p["n"])):
        if g is None or p["idx"][i] != i:                 # pas d'image, ou écran parasite : la dernière image propre
            if last is None: pending += 1
            else: enc.stdin.write(last.tobytes())
            continue
        img = render_frame(g, p["path"][i])
        for _ in range(pending): enc.stdin.write(img.tobytes())   # parasites en début de morceau : la 1re image propre
        pending = 0; enc.stdin.write(img.tobytes()); last = img
    # morceau SANS aucune image propre (iPad verrouillé / grisé jusqu'à la fin — V06, dernière phrase) : la dernière image propre du
    # morceau précédent (le schéma), pas une page blanche
    for _ in range(pending): enc.stdin.write((prev if prev is not None else blank).tobytes())
    if last is not None: prev = last
    print(f"morceau {p['seg']:2d} fait", flush=True)
enc.stdin.close(); enc.wait()
print("->", f"{vid}/assets/tab.mp4")
