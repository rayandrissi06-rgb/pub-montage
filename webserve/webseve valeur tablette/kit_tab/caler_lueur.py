"""Synchronisation par la main éclairée : quand il écrit, sa main est posée sur l'iPad et éclairée en blanc par l'écran (vu dans
   la caméra) ; quand il gesticule, elle est en l'air, plus sombre. On corrèle la luminosité de chaque case de la caméra (grille
   48×27, passe-haut 8 s) avec « la tablette reçoit de l'encre » (lissé sur 0,7 s), pour chaque décalage L (caméra = tablette + L).
   work/.venv/bin/python kit_tab/caler_lueur.py 0005 sr202103 [L_min L_max]"""
import sys, json, os, numpy as np
D = "travail/sync/"
cam, tab = sys.argv[1], sys.argv[2]
lo, hi = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (-12, 15)
c = np.load(D + "L_" + cam + ".npy").astype(np.float32); c[:, :12, :] = c[:, :12, :].mean(axis=(1, 2), keepdims=True); c = c.reshape(-1, 27 * 48)   # moitié haute neutralisée (tête, mur) : la main écrit sur l iPad, en bas
k = np.ones(240) / 240
hp = c - np.apply_along_axis(lambda x: np.convolve(np.pad(x, 120, mode="edge"), k, "valid")[:len(x)], 0, c)
e = np.load(D + "E_" + tab + ".npy").astype(np.float32); d = np.diff(e, prepend=e[0])
w = np.convolve(((d > 8) & (d < 3000)).astype(np.float32), np.ones(21) / 21, "same")
hz = (hp - hp.mean(0)) / (hp.std(0) + 1e-6); wz = (w - w.mean()) / (w.std() + 1e-6)
res = []
for L in range(int(lo * 30), int(hi * 30) + 1):
    a, b = max(0, -L), min(len(wz), len(hz) - L)
    cc = (hz[a + L:b + L] * wz[a:b, None]).mean(0)
    res.append((np.sort(cc)[-6:].mean(), L, np.argsort(cc)[-6:]))
srt = sorted(res, key=lambda r: -r[0]); s0, L0, cells = srt[0]
second = next(r for r in srt if abs(r[1] - L0) > 15)
print(f"{cam} <- {tab} : L = {L0 / 30:.3f} s  score {s0:.3f}  (pic suivant {second[1] / 30:.2f} s : {second[0]:.3f})  cases {[(int(q // 48), int(q % 48)) for q in cells]}")
# tranches de 60 s avec ces cases
for t0 in np.arange(0, len(w) / 30, 60):
    a0, b0 = int(t0 * 30), int(min(len(w), (t0 + 60) * 30))
    if w[a0:b0].sum() < 3: continue
    sc = []
    for L in range(L0 - 30, L0 + 31):
        a, b = max(a0, -L), min(b0, len(hz) - L)
        if b - a < 300: continue
        ww = w[a:b]; z = (ww - ww.mean()) / (ww.std() + 1e-6)
        sc.append(((hz[a + L:b + L][:, cells] * z[:, None]).mean(), L))
    if sc: s, L = max(sc); print(f"   tablette {t0:4.0f}-{t0 + 60:4.0f} s : L = {L / 30:.3f} s ({s:.3f})")
cal = json.load(open(D + "calage.json")) if os.path.exists(D + "calage.json") else {}
cal[cam] = {"tab": tab, "L": round(L0 / 30, 4), "score": round(float(s0), 3), "methode": "main éclairée"}
json.dump(cal, open(D + "calage.json", "w"), indent=1)
