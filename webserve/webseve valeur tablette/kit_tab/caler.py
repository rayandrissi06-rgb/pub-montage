"""Synchronisation à l'image près caméra <-> tablette, par la luminosité de l'écran de l'iPad.
   La tablette (enregistrement d'écran) passe du gris au blanc quand il ferme le centre de contrôle (début) et du blanc au gris
   quand il l'ouvre pour arrêter (fin) ; la caméra voit l'écran (et la lumière qu'il projette) changer au même instant.
   On cherche le décalage L (temps caméra = temps tablette + L) qui aligne au mieux la dérivée de la luminosité de la tablette
   avec celle des cases de la caméra (grille 48×27) — les cases de l'écran ressortent seules.
   work/.venv/bin/python kit_tab/caler.py <cam 0011> <tablette sr211407> [L_approx]"""
import sys, numpy as np
D = "travail/sync/"
cam, tab = sys.argv[1], sys.argv[2]
c = np.load(D + "L_" + cam + ".npy").astype(np.float32)          # (n, 27, 48)
t = np.load(D + "L_" + tab + ".npy").astype(np.float32).mean(axis=(1, 2))
dc = np.diff(c, axis=0).reshape(len(c) - 1, -1); dt = np.diff(t)
# événements tablette : grands sauts (centre de contrôle, menus)
ev = np.where(np.abs(dt) > 20)[0]
# corrélation par FFT, chaque case
n = len(dc) + len(dt)
F = np.fft.rfft(dc, n=n, axis=0); G = np.fft.rfft(dt[::-1], n=n)
xc = np.fft.irfft(F * G[:, None], n=n, axis=0)                  # xc[k] = sum dc[i] * dt[i - k + len(dt) - 1]
lags = np.arange(n) - (len(dt) - 1)                            # lag en images : cam[i] <-> tab[i - lag]
norm = np.sqrt((dc ** 2).sum(axis=0)) * np.sqrt((dt ** 2).sum()) + 1e-9
xc = xc / norm
ok = (lags > -20 * 30) & (lags < 40 * 30)
best_per_lag = np.sort(xc[ok], axis=1)[:, -6:].mean(axis=1)   # moyenne des 6 meilleures cases
k = int(best_per_lag.argmax()); L = lags[ok][k]
order = np.argsort(best_per_lag)[::-1]
print(f"{cam} <- {tab} : L = {L} images = {L / 30:.3f} s  (score {best_per_lag[k]:.3f})")
seen = []
for j in order:
    if all(abs(lags[ok][j] - s) > 15 for s in seen): seen.append(lags[ok][j]); print(f"   autre pic : {lags[ok][j] / 30:7.3f} s  score {best_per_lag[j]:.3f}")
    if len(seen) >= 4: break
cells = np.argsort(xc[ok][k])[::-1][:6]
print("   cases de l'écran (ligne, colonne) :", [(int(q // 48), int(q % 48)) for q in cells])
# vérification événement par événement : saut de la tablette à te -> saut de ces cases à te + L ?
sig = dc[:, cells].mean(axis=1)
for e in ev:
    j = e + L
    if 0 <= j < len(sig):
        w = sig[max(0, j - 6): j + 7]; pk = int(np.abs(w).argmax()) - min(6, j)
        print(f"   tablette {e / 30:7.2f} s saut {dt[e]:+5.0f} -> caméra {j / 30:7.2f} s : pic à {pk:+d} image(s), {w[np.abs(w).argmax()]:+.1f}")
np.save(D + f"cale_{cam}.npy", np.array([L]))
