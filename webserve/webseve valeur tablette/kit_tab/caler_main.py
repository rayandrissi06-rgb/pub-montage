"""Synchronisation fine par l'écriture : l'encre qui apparaît sur la tablette (kit_tab/encre.py) <-> le mouvement de la main dans
   la caméra (grille 48×27 de luminosités, kit_tab/lum.py). Pour chaque décalage L (temps caméra = temps tablette + L) dans une
   fenêtre, corrélation entre « la tablette reçoit de l'encre » et le mouvement de chaque case ; on garde les cases les plus
   corrélées (la main qui écrit).  work/.venv/bin/python kit_tab/caler_main.py 0007 sr203559 -3 8"""
import sys, numpy as np
D = "travail/sync/"
cam, tab, lo, hi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
c = np.load(D + "L_" + cam + ".npy").astype(np.float32)
mot = np.abs(np.diff(c, axis=0)).reshape(len(c) - 1, -1)                    # mouvement par case
mot = np.log1p(mot)
e = np.load(D + "E_" + tab + ".npy").astype(np.float32)
d = np.diff(e)
w = ((d > 8) & (d < 3000)).astype(np.float32)                                # « de l'encre arrive » (pas un déplacement du tableau)
k = np.ones(5) / 5; w = np.convolve(w, k, "same")
def z(x): return (x - x.mean(0)) / (x.std(0) + 1e-6)
mz, wz = z(mot), z(w)
res = []
for L in range(int(lo * 30), int(hi * 30) + 1):
    i0 = max(0, -L); i1 = min(len(wz), len(mz) - L)
    cc = (mz[i0 + L:i1 + L] * wz[i0:i1, None]).mean(0)
    res.append((L, np.sort(cc)[-8:].mean(), np.argsort(cc)[-8:]))
best = max(res, key=lambda r: r[1])
sc = np.array([r[1] for r in res])
print(f"{cam} <- {tab} : L = {best[0]} images = {best[0] / 30:.3f} s (score {best[1]:.3f} ; médiane {np.median(sc):.3f})")
order = np.argsort(sc)[::-1][:5]
print("   meilleurs :", ", ".join(f"{res[j][0] / 30:.3f} s ({sc[j]:.3f})" for j in order))
print("   cases :", [(int(q // 48), int(q % 48)) for q in best[2]])
