"""Contrôle visuel des décalages candidats : N moments d'écriture répartis sur l'enregistrement (au cœur d'une rafale d'encre
   d'au moins 1 s) ; ligne = [tablette | caméra à t+L1 | t+L2 …] ; le bon L montre le stylo posé sur l'iPad à chaque ligne.
   work/.venv/bin/python kit_tab/verifier.py 0007 sr203559 sortie.jpg L1 L2 …"""
import sys, glob, subprocess, cv2, numpy as np
cam, tab, out = sys.argv[1], sys.argv[2], sys.argv[3]; Ls = [float(v) for v in sys.argv[4:] if v != "--debuts" and not v.startswith("N=")]
N = int(next((a[2:] for a in sys.argv if a.startswith('N=')), 8))
lrf = glob.glob(f"rush/**/DJI_*_{cam}_D.LRF", recursive=True); src_cam = lrf[0] if lrf else glob.glob(f"rush/**/DJI_*_{cam}_D*.MP4", recursive=True)[0]
hh, mm, ss = tab[2:4], tab[4:6], tab[6:8]; src_tab = glob.glob(f"rush/**/ScreenRecording_*{hh}-{mm}-{ss}_1.[Mm][Pp]4", recursive=True)[0]   # (webserve : rangé à la racine de rush/)
e = np.load(f"travail/sync/E_{tab}.npy").astype(np.float32); d = np.diff(e, prepend=e[0])
act = ((d > 8) & (d < 3000)).astype(np.float32); env = np.convolve(act, np.ones(31) / 31, "same")
# rafales : dans chaque N-ième de l'enregistrement, l'instant où l'encre arrive le plus (s'il y en a)
picks = []
if "--debuts" in sys.argv:            # débuts de mots écrits après au moins 1,5 s sans encre (+0,2 s) : le stylo vient de se poser
    on = [i for i in range(45, len(act)) if act[i] and not act[i - 45:i].any()]
    sel = [on[int(q)] for q in np.linspace(0, len(on) - 1, min(N, len(on)))] if on else []
    picks = [i / 30 + 0.2 for i in sel]
for k in range(N if not picks else 0):
    a, b = int(len(env) * k / N), int(len(env) * (k + 1) / N); i = a + int(env[a:b].argmax())
    if env[i] > 0.08: picks.append(i / 30)
W, H = 300, 210
def grab(src, t, vf):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", src, "-frames:v", "1", "-vf", f"{vf}scale={W}:{H},format=bgr24",
                        "-f", "rawvideo", "-"], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8)
    return a.reshape(H, W, 3).copy() if a.size == W * H * 3 else np.zeros((H, W, 3), np.uint8)
rows = []
for t in picks:
    r = [grab(src_tab, t, "")]; cv2.putText(r[0], f"tab {t:.1f}", (5, 20), 0, 0.6, (0, 0, 255), 2)
    for L in Ls:
        im = grab(src_cam, t + L, "crop=iw*0.6:ih*0.65:iw*0.1:ih*0.35,"); cv2.putText(im, f"L={L}", (5, 20), 0, 0.6, (0, 0, 255), 2); r.append(im)
    rows.append(np.hstack(r))
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 72]); print(out, [round(p, 1) for p in picks])
