"""Cadrage des plans face caméra des vidéos de réf (autre monteur) : pour chaque plan entre deux coupes, échelle et décalage par rapport
   à la caméra 2 brute (retournée, 1080x1920), estimés sur les points fixes du décor (ORB + similitude).
   usage (racine) : work/.venv/bin/python "agence avocats/outils/cadrage_ref.py" <ref.mp4> <t_rush> t1 t2 …"""
import sys, subprocess, numpy as np, cv2
CAM2 = "agence avocats/rush/2_CAMERA 2.mp4"

def image(src, t, vf=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1"] + (["-vf", vf] if vf else []) + \
          ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"]
    b = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(b, np.uint8).reshape(1920, 1080, 3)

def similitude(ref, brut):
    orb = cv2.ORB_create(6000)
    g1, g2 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), cv2.cvtColor(brut, cv2.COLOR_BGR2GRAY)
    m = np.zeros_like(g1); m[300:1000] = 255; m[:, :] = 255; m[150:260] = 0; m[1020:1300] = 0   # sans incrustations
    k1, d1 = orb.detectAndCompute(g1, m); k2, d2 = orb.detectAndCompute(g2, None)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    mm = sorted(bf.match(d1, d2), key=lambda x: x.distance)[:800]
    p1 = np.float32([k1[x.queryIdx].pt for x in mm]); p2 = np.float32([k2[x.trainIdx].pt for x in mm])
    M, inl = cv2.estimateAffinePartial2D(p2, p1, ransacReprojThreshold=3, maxIters=5000)
    return M, int(inl.sum()) if inl is not None else 0

if __name__ == "__main__":
    ref, tr = sys.argv[1], float(sys.argv[2])
    brut = image(CAM2, tr, "transpose=2")
    for t in sys.argv[3:]:
        M, n = similitude(image(ref, float(t)), brut)
        if M is None: print(t, "échec"); continue
        s = float(np.hypot(M[0, 0], M[1, 0]))
        # centre du cadre de la réf ramené dans l'image brute
        inv = cv2.invertAffineTransform(M); cx, cy = inv @ np.array([540, 960, 1.0])
        print(f"t={t:>6}  échelle ×{s:.3f}  centre brut ({cx:.0f}, {cy:.0f})  rotation {np.degrees(np.arctan2(M[1,0], M[0,0])):.2f}°  points {n}")
