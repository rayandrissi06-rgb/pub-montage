"""Décalage micro <-> image, mesuré sur la bouche (caméra 1, de face) : pour plusieurs fenêtres de parole continue, l'ouverture de
   la bouche (zone sombre entre les lèvres, suivie image par image) est corrélée à l'enveloppe du micro ; les corrélations des
   fenêtres sont additionnées. Résultat : décalage en images de 40 ms (< 0 : le micro est EN AVANCE sur l'image).
   usage : work/.venv/bin/python "client jordan webserve/outils/synchro_levres.py" t1 t2 …   (débuts des fenêtres, 30 s chacune)"""
import subprocess, sys, wave
import cv2, numpy as np
sys.path.insert(0, __file__.rsplit("/outils/", 1)[0] + "/kit_jordan")
import sources as S

W, H, D = 540, 960, 30
det = cv2.FaceDetectorYN_create("work/models/yunet.onnx", "", (W, H), 0.6, 0.3, 50)
wv = wave.open(S.MIC); sr = wv.getframerate(); sw = wv.getsampwidth()
LAGS = range(-10, 11); tot = np.zeros(len(LAGS))
for T0 in map(float, sys.argv[1:]):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0), "-i", S.CAM[1], "-t", str(D), "-vf", f"{S.ROT},scale={W}:{H}",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3); op = []
    for im in fr:
        _, f = det.detect(im.copy())
        if f is None: op.append(np.nan); continue
        lm = f[0][4:14].reshape(5, 2); cx, cy = (lm[3] + lm[4]) / 2; mw = abs(lm[4][0] - lm[3][0])
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
        box = g[max(0, int(cy - 0.25 * mw)):int(cy + 0.45 * mw), max(0, int(cx - 0.3 * mw)):int(cx + 0.3 * mw)]
        op.append(-np.percentile(box, 15) if box.size else np.nan)
    op = np.array(op, float)
    if np.isnan(op).all(): print(T0, "pas de visage"); continue
    op = np.where(np.isnan(op), np.nanmean(op), op)
    wv.setpos(int(T0 * sr)); raw = wv.readframes(int(D * sr))
    a = np.frombuffer(raw, np.uint8).reshape(-1, 3)
    a = (a[:, 0].astype(np.int32) | (a[:, 1].astype(np.int32) << 8) | (a[:, 2].astype(np.int32) << 16)); a = np.where(a >= 1 << 23, a - (1 << 24), a).astype(np.float32)
    hop = sr // 25; env = np.log(np.sqrt((a[:len(a) // hop * hop].reshape(-1, hop) ** 2).mean(1)) + 1)
    n = min(len(op), len(env)); m = (op[:n] - op[:n].mean()) / op[:n].std(); e = (env[:n] - env[:n].mean()) / env[:n].std()
    cs = np.array([np.corrcoef(m[:n - l], e[l:])[0, 1] if l >= 0 else np.corrcoef(m[-l:], e[:n + l])[0, 1] for l in LAGS])
    tot += cs; print(f"{T0:7.1f}  meilleur {LAGS[int(np.argmax(cs))]:+d}  " + " ".join(f"{l:+d}:{c:.2f}" for l, c in zip(LAGS, cs)), flush=True)
print("TOTAL meilleur décalage :", LAGS[int(np.argmax(tot))], "images  (" + " ".join(f"{l:+d}:{c:.2f}" for l, c in zip(LAGS, tot)) + ")")
