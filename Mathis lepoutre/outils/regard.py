"""Quelle caméra Mathis regarde-t-il ? (consigne : « joue avec le peu de moments où je regarde la deuxième caméra »)
   Pour chaque plage (temps du MICRO BRUT, comme le dérush), les deux caméras sont lues en continu à 5 i/s ; sur chaque image, YuNet
   donne le nez et les yeux -> lacet = (nez - milieu des yeux) / écart des yeux (~0 = il regarde CETTE caméra, mesuré sur kit/gaze.py).
   Il regarde la caméra dont le lacet est le plus proche de 0 ; un passage d'au moins 0,6 s vers la caméra 1 (trois-quarts) est listé.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/regard.py" t0-t1 [t0-t1 …]  -> travail/regard.txt (ajout)"""
import os, subprocess, sys
import cv2, numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(D, "kit_mathis"))
import sources as S
ROOT = os.path.dirname(D)
W, H, FR = 960, 540, 5
det = cv2.FaceDetectorYN_create(os.path.join(ROOT, "work/models/yunet.onnx"), "", (W, H), 0.6, 0.3, 50)


def lacets(cam, t0, dur):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", S.CAM[cam], "-t", f"{dur:.3f}", "-vf", f"fps={FR},scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    out = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        _, f = det.detect(np.frombuffer(b, np.uint8).reshape(H, W, 3))
        if f is None: out.append(np.nan); continue
        r = max(f, key=lambda r: r[2] * r[3]); ex, nx = (r[4] + r[6]) / 2, r[8]; d = abs(r[6] - r[4]) + 1e-6
        out.append((nx - ex) / d)
    p.wait()
    return np.array(out)


lignes = []
for spec in sys.argv[1:]:
    a, b = map(float, spec.split("-")); ta = a + S.calage(a)
    y2, y1 = lacets(2, ta, b - a), lacets(1, ta, b - a); n = min(len(y1), len(y2))
    vers1 = np.abs(y1[:n]) + 0.05 < np.abs(y2[:n])                         # plus de face pour la caméra 1 que pour la 2
    lignes.append(f"== {spec} (micro brut) : caméra 1 regardée {100 * np.nanmean(vers1):.0f} % du temps")
    i = 0
    while i < n:
        if vers1[i]:
            j = i
            while j < n and vers1[j]: j += 1
            if (j - i) / FR >= 0.6:
                lignes.append(f"   -> caméra 1 : {a + i / FR:8.2f}-{a + j / FR:8.2f} ({(j - i) / FR:.1f} s)  lacet c1 {np.nanmedian(y1[i:j]):+.2f} / c2 {np.nanmedian(y2[i:j]):+.2f}")
            i = j
        else: i += 1
    print("\n".join(lignes[-1:]), flush=True)
open(os.path.join(D, "travail", "regard.txt"), "a").write("\n".join(lignes) + "\n")
print("\n".join(lignes))
