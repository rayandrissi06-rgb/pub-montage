"""Décalage caméra <-> tablette par l'écriture : global (cases de la main trouvées sur tout l'enregistrement), puis tranche par
   tranche avec ces seules cases (dérive éventuelle).  temps caméra = temps tablette + L
   work/.venv/bin/python kit_tab/caler_tranches.py 0005 sr202103 L_min L_max [largeur_tranche]"""
import sys, json, os, numpy as np
D = "travail/sync/"
cam, tab, lo, hi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
step = float(sys.argv[5]) if len(sys.argv) > 5 else 60
c = np.load(D + "L_" + cam + ".npy").astype(np.float32)
mot = np.log1p(np.abs(np.diff(c, axis=0)).reshape(len(c) - 1, -1))
e = np.load(D + "E_" + tab + ".npy").astype(np.float32); d = np.diff(e)
w = np.convolve(((d > 8) & (d < 3000)).astype(np.float32), np.ones(5) / 5, "same")
mz = (mot - mot.mean(0)) / (mot.std(0) + 1e-6)
def score(a, b, L, cells=None):
    ww = w[a:b]; wz = (ww - ww.mean()) / (ww.std() + 1e-6)
    m = mz[a + L:b + L] if cells is None else mz[a + L:b + L][:, cells]
    cc = (m * wz[:, None]).mean(0)
    return cc
a, b = 0, len(w)
res = []
for L in range(int(lo * 30), int(hi * 30) + 1):
    aa, bb = max(a, -L), min(b, len(mz) - L)
    cc = score(aa, bb, L); res.append((np.sort(cc)[-8:].mean(), L, np.argsort(cc)[-8:]))
res.sort(key=lambda r: -r[0]); s0, L0, cells = res[0]
second = next(r for r in res if abs(r[1] - L0) > 9)
print(f"{cam} <- {tab} : L = {L0 / 30:.3f} s (score {s0:.3f} ; meilleur pic ailleurs {second[1] / 30:.2f} s : {second[0]:.3f})")
pts = []
for t0 in np.arange(0, len(w) / 30, step):
    aa, bb = int(t0 * 30), int(min(len(w), (t0 + step) * 30))
    if w[aa:bb].sum() < 5 or bb - aa < 300: continue
    best = max(((score(max(aa, -L), min(bb, len(mz) - L), L, cells).mean(), L) for L in range(L0 - 45, L0 + 46)
                if min(bb, len(mz) - L) - max(aa, -L) > 200), default=None)
    if best: pts.append((t0 + step / 2, best[1] / 30)); print(f"   tablette {t0:5.0f}-{t0 + step:4.0f} s : L = {best[1] / 30:.3f} s ({best[0]:.3f})")
if len(pts) >= 2:
    A = np.polyfit([p[0] for p in pts], [p[1] for p in pts], 1); print(f"   pente {A[0] * 1000:+.2f} ms/s")
cal = json.load(open(D + "calage.json")) if os.path.exists(D + "calage.json") else {}
cal[cam] = {"tab": tab, "L": round(L0 / 30, 4), "score": round(float(s0), 3), "tranches": pts}
json.dump(cal, open(D + "calage.json", "w"), indent=1)
