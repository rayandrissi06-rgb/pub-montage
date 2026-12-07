#!/usr/bin/env python3
"""AUDIT DES COUPES d'une pub Signé (19/11, retour « y a plein de mauvais cuts ») : pour chaque changement de plan de la bande caméra
   (assets/cam.mp4), le visage juste avant / juste après (YuNet) -> saut de position et rapport de taille, le genre de coupe
   (PRISE = autre prise ou autre endroit du rush ; ZOOM = même prise continue), si une carte plein écran la cache, et le son au raccord
   (voix montée : niveau des 40 ms de part et d'autre, blanc entre les mots).
   Un raccord de PRISE visible doit changer franchement de cadre (taille du visage ×1,15 au moins) ; sinon la tête « saute ».
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/audit_coupes.py" <pub> [<pub> …]"""
import json, os, re, subprocess, sys
import numpy as np, cv2

SAUT_TAILLE = 1.15            # en dessous : même cadre ou presque -> saut visible entre deux prises
SAUT_POS = 40                 # px (sortie 1080×1920) : la tête bouge d'au moins ça

def frames_at(path, idx, W=540, H=960):
    """images EXACTES par numéro (select sur n, une seule passe) — le -ss d'entrée tombait deux fois sur la même image"""
    idx = sorted(idx); sel = "+".join(f"eq(n\\,{f})" for f in idx)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"select='{sel}',scale={W}:{H}", "-fps_mode", "passthrough",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    n = W * H * 3; ims = [np.frombuffer(r.stdout[k * n:(k + 1) * n], np.uint8).reshape(H, W, 3) for k in range(len(r.stdout) // n)]
    return dict(zip(idx, ims))

def face(det, im):
    _, f = det.detect(im)
    if f is None or not len(f): return None
    x, y, w, h = max(f, key=lambda r: r[2] * r[3])[:4]
    return (2 * (x + w / 2), 2 * (y + h / 2), 2 * w)       # en px de la sortie 1080×1920

def niveaux(wav, t, d=0.04):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t - d):.3f}", "-t", f"{2 * d:.3f}", "-i", wav, "-ac", "1", "-ar", "16000",
                        "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32)
    if len(x) < 100: return None, None
    m = len(x) // 2; db = lambda v: 10 * np.log10((v ** 2).mean() + 1e-12)
    return db(x[:m]), db(x[m:])

def silence_autour(wav, t, ref):
    """durée du VRAI silence (sous la voix − 22 dB = au-dessus du fond de pièce, par 10 ms) qui contient la coupe t : (avant, après) en s"""
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t - 1.0):.3f}", "-t", "2.0", "-i", wav, "-ac", "1", "-ar", "16000",
                        "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32); n = 160; m = len(x) // n
    if m < 20: return None
    L = 10 * np.log10((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12); q = L < ref - 22; c = min(int(round(min(t, 1.0) / 0.01)), m - 1)
    a = c
    while a > 0 and q[a - 1]: a -= 1
    b = c
    while b < m and q[b]: b += 1
    return (c - a) * 0.01, (b - c) * 0.01

def cartes(A):
    h = open(f"{A}/index.html").read() if os.path.exists(f"{A}/index.html") else ""
    t0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
    t1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
    return [(t0[k], t1[k]) for k in t0 if k in t1]

def audit(A):
    e = json.load(open(f"{A}/edl.json")); S = e["segments"]; B = [0]
    for s in S: B.append(B[-1] + s["frames"])
    W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
    shots = e.get("shots", []); cuts = [sh["f"][0] for sh in shots[1:]]
    zoom = {sh["f"][0]: sh.get("zoom") for sh in shots}; zprev = {shots[k + 1]["f"][0]: shots[k].get("zoom") for k in range(len(shots) - 1)}
    C = cartes(A); cam = f"{A}/assets/cam.mp4"
    fr = frames_at(cam, sorted({f - 1 for f in cuts} | set(cuts)))
    det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (540, 960), 0.6, 0.3, 50)
    print(f"== {A} : {len(cuts)} coupes de plan, {len(S)} morceaux, {len(C)} cartes")
    n_bad = 0; SIL = []
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{A}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32); m = len(x) // 160
    REF = float(np.percentile(10 * np.log10((x[:m * 160].reshape(m, 160) ** 2).mean(1) + 1e-12), 95))
    for f in cuts:
        t = f / 30
        if f in B:
            k = B.index(f); a, b = S[k - 1], S[k]
            cont = a["src"] == b["src"] and abs(a["in"] + a["frames"] / 30 - b["in"]) < 0.02
            genre = "ZOOM " if cont else ("RACCORD" if a["src"] == b["src"] and 0 < b["in"] - (a["in"] + a["frames"] / 30) < 1.5 else "PRISE ")
        else: genre = "ZOOM "
        cache = any(c0 - 0.05 <= t <= c1 + 0.05 for c0, c1 in C)
        f0, f1 = (face(det, fr[f - 1]) if f - 1 in fr else None), (face(det, fr[f]) if f in fr else None)
        if f0 and f1:
            dx, dy, r = f1[0] - f0[0], f1[1] - f0[1], f1[2] / f0[2]
            vis = f"visage Δx {dx:+5.0f} Δy {dy:+5.0f} px, taille ×{r:4.2f}"
        else: dx = dy = 0; r = 1; vis = "visage non trouvé"
        prev = [w for w in W if w["e"] <= t + 0.02]; nxt = [w for w in W if w["s"] >= t - 0.02]
        ctx = f"« {prev[-1]['w'] if prev else ''} | {nxt[0]['w'] if nxt else ''} »"
        son = ""
        if genre != "ZOOM ":
            l0, l1 = niveaux(f"{A}/assets/voice.wav", t)
            sil = silence_autour(f"{A}/assets/voice.wav", t, REF)
            son = f" | son {l0:4.0f}/{l1:4.0f} dB, silence {sil[0]:.2f}+{sil[1]:.2f} s" if l0 is not None and sil else ""
            if sil: SIL.append(sum(sil))
        mauvais = ""
        if not cache and genre != "ZOOM " and (max(r, 1 / r) < SAUT_TAILLE) and (abs(dx) > SAUT_POS or abs(dy) > SAUT_POS or max(r, 1 / r) < 1.06):
            mauvais = "  <-- SAUT VISIBLE"; n_bad += 1
        if not cache and genre == "ZOOM " and max(r, 1 / r) < 1.06 and f0 and f1:
            mauvais = "  <-- zoom trop faible (coupe pour rien)"; n_bad += 1
        print(f"  {t:6.2f} s {genre} z {zprev.get(f)}->{zoom.get(f)} {'(sous carte)' if cache else '            '} {vis}{son} {ctx}{mauvais}")
    print(f"-> {n_bad} coupe(s) à reprendre ; silence aux raccords de prise : moyenne {np.mean(SIL) if SIL else 0:.2f} s, "
          f"max {max(SIL) if SIL else 0:.2f} s")

for A in sys.argv[1:]:
    audit(A.rstrip("/"))
