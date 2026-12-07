"""Décalage caméra <-> tablette par corrélation des signaux d'activité (kit_tab/signaux.py).
   Renvoie L tel que : temps caméra = temps tablette + L."""
import sys, numpy as np
def prep(x, hp=30):
    x = np.log1p(np.asarray(x, float))
    k = np.ones(hp) / hp
    x = x - np.convolve(x, k, "same")
    return (x - x.mean()) / (x.std() + 1e-9)
def xcorr(cam, tab, lo=-60, hi=60, fps=10):
    c, t = prep(cam), prep(tab); best = []
    for lag in range(lo * fps, hi * fps + 1):
        # cam[i + lag] <-> tab[i]
        i0 = max(0, -lag); i1 = min(len(t), len(c) - lag)
        if i1 - i0 < 300: best.append(-1); continue
        best.append(float(np.mean(c[i0 + lag:i1 + lag] * t[i0:i1])))
    best = np.array(best); k = int(best.argmax())
    srt = np.sort(best)[::-1]
    return (k + lo * fps) / fps, best[k], best
if __name__ == "__main__":
    D = "travail/sync/"
    cams = ["0005", "0006", "0007", "0008", "0009", "0010", "0011"]
    tabs = ["sr202103", "sr202835", "sr203559", "sr203932", "sr205101", "sr205924", "sr211407"]
    print("tablette   " + "  ".join("%14s" % c for c in cams))
    for tb in tabs:
        row = []
        for cm in cams:
            L, v, _ = xcorr(np.load(D + cm + ".npy"), np.load(D + tb + ".npy"))
            row.append("%6.1fs r=%.2f" % (L, v))
        print(tb, "  ".join(row))
