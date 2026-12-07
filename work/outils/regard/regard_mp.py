#!/usr/bin/env python3
"""REGARD (MediaPipe Face Landmarker, iris + coins de l'œil + indices de regard) — 19/11, Signé : « regarde toutes les images où il ne
   regarde pas la caméra » (l'ancienne mesure par l'iris dans une fenêtre YuNet ne voyait presque rien). Environnement à part :
   work/outils/regard/venv (mediapipe 1.2.3). Par image :
     h  = position horizontale de l'iris entre les deux coins de l'œil (0,5 = au milieu ; moyenne des deux yeux, « image » : + = vers la
          droite de l'image) ; v = position verticale de l'iris entre les paupières (+ = vers le bas) ;
     look_* = indices de regard du modèle (eyeLookIn/Out/Down/Up, 0-1, moyenne des deux yeux), blink = paupières fermées.
   usage : venv/bin/python regard_mp.py <vidéo> [--fps 10] [--debut t0 --fin t1] [--json sortie.json]
           venv/bin/python regard_mp.py --images a.png b.png …   (une image par fichier)"""
import json, os, subprocess, sys
import numpy as np, cv2
import mediapipe as mp
from mediapipe.tasks import python as mpt
from mediapipe.tasks.python import vision

HERE = os.path.dirname(os.path.abspath(__file__))
opts = vision.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=f"{HERE}/face_landmarker.task"),
                                    output_face_blendshapes=True, num_faces=1, running_mode=vision.RunningMode.IMAGE)
LM = vision.FaceLandmarker.create_from_options(opts)
R_OUT, R_IN, R_UP, R_DN, R_IRIS = 33, 133, 159, 145, 468       # œil droit du sujet (à gauche de l'image)
L_IN, L_OUT, L_UP, L_DN, L_IRIS = 362, 263, 386, 374, 473      # œil gauche du sujet (à droite de l'image)


def mesure(bgr):
    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    res = LM.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(rgb)))
    if not res.face_landmarks: return None
    p = res.face_landmarks[0]; P = lambda i: np.array([p[i].x * bgr.shape[1], p[i].y * bgr.shape[0]])
    def oeil(a, b, up, dn, iris):
        A, Bc, I = P(a), P(b), P(iris); lo, hi = (A, Bc) if A[0] < Bc[0] else (Bc, A)
        h = (I[0] - lo[0]) / max(1e-6, hi[0] - lo[0])
        U, D = P(up), P(dn); v = (I[1] - U[1]) / max(1e-6, D[1] - U[1])
        ouv = np.linalg.norm(D - U) / max(1e-6, np.linalg.norm(hi - lo))
        return h, v, ouv
    hr, vr, orr = oeil(R_OUT, R_IN, R_UP, R_DN, R_IRIS); hl, vl, ol = oeil(L_IN, L_OUT, L_UP, L_DN, L_IRIS)
    bs = {c.category_name: c.score for c in res.face_blendshapes[0]} if res.face_blendshapes else {}
    g = lambda k: bs.get(k, 0.0)
    # regard vers la droite de l'IMAGE = l'œil gauche du sujet regarde « dehors », l'œil droit « dedans » (et inversement)
    look_droite = (g("eyeLookOutLeft") + g("eyeLookInRight")) / 2
    look_gauche = (g("eyeLookInLeft") + g("eyeLookOutRight")) / 2
    return dict(h=round(float((hr + hl) / 2 - 0.5), 3), v=round(float((vr + vl) / 2 - 0.5), 3), ouv=round(float((orr + ol) / 2), 3),
                droite=round(look_droite, 3), gauche=round(look_gauche, 3),
                bas=round((g("eyeLookDownLeft") + g("eyeLookDownRight")) / 2, 3), haut=round((g("eyeLookUpLeft") + g("eyeLookUpRight")) / 2, 3),
                blink=round((g("eyeBlinkLeft") + g("eyeBlinkRight")) / 2, 3))


def frames(path, fps, t0, t1, W=720, H=1280):
    hw = ["-hwaccel", "videotoolbox"] if path.lower().endswith(".mp4") and "Rush" in path else []   # rushes 4K : décodage matériel
    cmd = ["ffmpeg", "-v", "error", *hw, "-ss", f"{t0:.3f}"] + (["-to", f"{t1:.3f}"] if t1 else []) + ["-i", path, "-vf",
           f"fps={fps},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    pr = subprocess.Popen(cmd, stdout=subprocess.PIPE); n = W * H * 3; k = 0
    while True:
        b = pr.stdout.read(n)
        if len(b) < n: break
        yield t0 + k / fps, np.frombuffer(b, np.uint8).reshape(H, W, 3); k += 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "--images":
        for f in a[1:]:
            m = mesure(cv2.imread(f)); print(os.path.basename(f), m)
        sys.exit()
    def opt(k, d):
        if k in a: i = a.index(k); v = a[i + 1]; del a[i:i + 2]; return v
        return d
    fps = float(opt("--fps", 10)); t0 = float(opt("--debut", 0)); t1 = opt("--fin", None); t1 = float(t1) if t1 else None
    out = opt("--json", None); src = a[0]
    T = []
    for t, im in frames(src, fps, t0, t1):
        T.append(dict(t=round(t, 3), **(mesure(im) or {})))
    if out: json.dump(T, open(out, "w"))
    print(f"{len(T)} images mesurées ({src})")
