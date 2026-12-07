#!/usr/bin/env python3
"""Floute des zones (noms de prospects…) qui SUIVENT l'image : plan filmé à la main, doigt qui passe devant — TOUS LES PROJETS.
   Pourquoi (Signé, 07/11, retour de l'utilisateur : « floute les noms, prénoms des prospects ») : la liste des demandes est un écran
   d'ordinateur filmé à la main ; un rectangle fixe glisse hors des noms. Méthode : une image de référence + les zones dessinées dessus
   (<client>/flous/flous.json) ; pour chaque image du plan, points SIFT appariés à la référence -> homographie (RANSAC : le doigt et le
   reflet qui bougent sont écartés) lissée sur 5 images ; flou gaussien fort dans les zones (bords adoucis). Le recadrage du plan est
   indifférent (l'homographie le contient).
   usage : flouter(chemin_plan.mp4, spec, dossier_spec)  — appelé par kit/bake_video.py ; en test :
           python kit/flou_noms.py <entrée.mp4> <sortie.mp4> <flous.json> <rush>"""
import json, os, subprocess, sys
import numpy as np, cv2

SIGMA = 16


def _homographies(frames_small, ref_small, k):
    sift = cv2.SIFT_create(nfeatures=3000)
    kr, dr = sift.detectAndCompute(ref_small, None)
    bf = cv2.BFMatcher(cv2.NORM_L2)
    Hs, prev = [], None
    for g in frames_small:
        kf, df = sift.detectAndCompute(g, None); H = None
        if df is not None and len(kf) > 20:
            m = [a for a, b in (p for p in bf.knnMatch(dr, df, k=2) if len(p) == 2) if a.distance < 0.75 * b.distance]
            if len(m) >= 25:
                src = np.float32([kr[a.queryIdx].pt for a in m]); dst = np.float32([kf[a.trainIdx].pt for a in m])
                H, inl = cv2.findHomography(src, dst, cv2.RANSAC, 3.0)
                if H is None or inl.sum() < 20: H = None
        if H is None: H = prev
        Hs.append(H); prev = H
    first = next((h for h in Hs if h is not None), None)
    if first is None: raise SystemExit("flou_noms : aucun recalage possible sur la référence")
    Hs = [h if h is not None else first for h in Hs]
    S = np.diag([k, k, 1.0]); Si = np.diag([1 / k, 1 / k, 1.0])
    return [S @ h @ Si for h in Hs]          # repassé en pleine résolution


def _coins(zones, H):
    out = []
    for x0, y0, x1, y1 in zones:
        p = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]).reshape(-1, 1, 2)
        out.append(cv2.perspectiveTransform(p, H).reshape(-1, 2))
    return np.array(out)


def _petit(im, k):
    return cv2.cvtColor(cv2.resize(im, (round(im.shape[1] / k), round(im.shape[0] / k)), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)


def _images(path):
    cap = cv2.VideoCapture(path)
    while True:
        ok, f = cap.read()
        if not ok: break
        yield f


def flouter(path, spec, spec_dir, fps=30, sortie=None):
    """deux lectures du plan (mémoire : jamais toutes les images en pleine résolution) : recalage, puis flou écrit au fil de l'eau"""
    k = 2.0; ref = cv2.imread(os.path.join(spec_dir, spec["ref"]))
    Hs = _homographies([_petit(f, k) for f in _images(path)], _petit(ref, k), k)
    C = np.array([_coins(spec["zones"], H) for H in Hs])                                 # images × zones × 4 × 2
    Cl = np.array([np.median(C[max(0, i - 2):i + 3], axis=0) for i in range(len(C))])   # lissage : pas de tremblement du flou
    tmp = sortie or path[:-4] + "_flou.mp4"; p = None
    for f, c in zip(_images(path), Cl):
        h, w = f.shape[:2]
        if p is None:
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
                                  "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p",
                                  "-video_track_timescale", "30000", tmp], stdin=subprocess.PIPE)
        m = np.zeros((h, w), np.uint8)
        for q in c: cv2.fillConvexPoly(m, np.round(q).astype(np.int32), 255)
        m = cv2.dilate(m, np.ones((7, 7), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32) / 255
        b = None
        if m.max() > 0:                  # le doigt qui passe sur un nom reste net (le nom est caché par le doigt de toute façon)
            ycc = cv2.cvtColor(f, cv2.COLOR_BGR2YCrCb)
            peau = ((ycc[..., 0] > 70) & (ycc[..., 1] > 138) & (ycc[..., 1] < 180) & (ycc[..., 2] > 80) & (ycc[..., 2] < 130)).astype(np.uint8)
            peau = cv2.morphologyEx(peau, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)).astype(np.float32)
            if peau.any():               # flou « normalisé » : la couleur du doigt ne bave pas dans la zone floutée
                wgt = cv2.GaussianBlur(1 - peau, (0, 0), SIGMA * 1.4)[..., None]
                b = cv2.GaussianBlur(f.astype(np.float32) * (1 - peau)[..., None], (0, 0), SIGMA * 1.4) / np.maximum(wgt, 1e-3)
                m = m * (1 - cv2.GaussianBlur(peau, (0, 0), 1.5))
        m = m[..., None]
        if b is None: b = cv2.GaussianBlur(cv2.GaussianBlur(f, (0, 0), SIGMA), (0, 0), SIGMA)
        p.stdin.write(np.clip(f * (1 - m) + b * m, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode: raise SystemExit(f"flou_noms : ffmpeg a échoué sur {path}")
    if not sortie: os.replace(tmp, path)
    print(f"   flou des noms : {len(spec['zones'])} zones suivies sur {len(Cl)} images", flush=True)


def spec_pour(src):
    """-> (spec, dossier) si le rush a des zones à flouter (<client>/flous/flous.json), sinon None"""
    d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(src))), "flous"); f = os.path.join(d, "flous.json")
    if not os.path.exists(f): return None
    import re
    m = re.search(r"_(\d{4})_D\.", os.path.basename(src)); s = json.load(open(f)).get(m.group(1) if m else "")
    return (s, d) if s else None


if __name__ == "__main__":
    a, b, sj, rush = sys.argv[1:5]
    flouter(a, json.load(open(sj))[rush], os.path.dirname(os.path.abspath(sj)), sortie=b)
