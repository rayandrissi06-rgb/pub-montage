#!/usr/bin/env python3
"""Anti-plosives v2 (13/11, M.Y : « on entend des pff… » puis, après la v1 : « on entend encore des pops sur les T, les P, plein
   d'endroits ») — sur la voix MONTÉE d'une pub (<pub>/assets/voice.wav), sans rien déplacer (filtres à phase nulle, même nombre
   d'échantillons : words.json, sous-titres et coupes restent valables).
   Mesures (p01) : un pop = souffle GRAVE de 20-40 ms collé au début de la voyelle (« p » de « pas » : 20-80 Hz +14 dB au-dessus du
   profil de la voix, jusqu'à +19 dB sur « tuiles ») ; la v1 (grave < 250 Hz limité par rapport au médium) laissait passer tout pop
   qui chevauche une voyelle.
     1. coupe-bas raide 90 Hz (Butterworth 3, aller-retour : −10 dB à 80 Hz, −22 dB à 60 Hz ; voix à 110-130 Hz : −1 à −2 dB) ;
     2. DÉTECTION des pops par la bande 20-100 Hz du signal d'origine, où la voix n'a presque rien : niveau au-dessus de
        (médium 300-3000 Hz + écart médian de la voix + 6 dB) ET du niveau médian de cette bande + 6 dB ;
     3. sur chaque pop (de 10 ms avant à 60 ms après), le grave < 300 Hz est baissé de (1,5 × excès + 3 dB), au plus −24 dB, enveloppe
        lissée ; ailleurs, garde-fou de la v1 : grave < 250 Hz jamais au-dessus de max(médium + écart médian + 3 dB, grave médian).
        Le médium et les aigus (attaque du p / t, consonnes, fins de mots) ne sont jamais touchés.
   L'original est gardé une fois pour toutes dans assets/voice_avant_plosives.wav (on repart toujours de lui : relançable).
   Puis : plan.py (bandes-son) et kit_motion/export.py (sans nouveau rendu).
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/outils/anti_plosives.py" <dossier pub> […]"""
import os, shutil, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt
from scipy.ndimage import maximum_filter1d, minimum_filter1d, uniform_filter1d

SR = 48000; HOP = 120; WIN = 480            # pas 2,5 ms, fenêtre 10 ms
MAXDB = 24.0
bp = lambda y, a, b: sosfiltfilt(butter(4, [a, b], "band", fs=SR, output="sos"), y)
hp = lambda y, f, o=4: sosfiltfilt(butter(o, f, "high", fs=SR, output="sos"), y)

def lire(f):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.float32).astype(np.float64)

def env(s):
    n = len(s) // HOP
    p = np.pad(s ** 2, (WIN // 2, WIN // 2)); c = np.cumsum(np.concatenate([[0], p])); idx = np.arange(n) * HOP
    return 10 * np.log10((c[idx + WIN] - c[idx]) / WIN + 1e-12)

def mesures(y):
    S, M = env(bp(y, 20, 100)), env(bp(y, 300, 3000))
    L = env(y - hp(y, 250))
    voix = M > M.max() - 30
    return S, M, L, voix

def pops(S, M, voix, ref=None):
    """excès (dB) du souffle 20-100 Hz au-dessus de ce que la voix y met ; ref = (écart médian, médiane) de la voix d'origine"""
    bs, sm = ref if ref else (np.median((S - M)[voix]), np.median(S[voix]))
    return np.minimum(S - (M + bs + 6), S - (sm + 6)), (bs, sm)

def traite(y):
    S, M, L, voix = mesures(y)
    ex, ref = pops(S, M, voix)
    # 3. baisse du grave < 300 Hz sur chaque pop, de 10 ms avant à 60 ms après
    g_pop = -np.clip(1.5 * ex + 3, 0, MAXDB) * (ex > 0)              # dosé : pop faible (+1 dB) −4,5 dB ; fort (+14 dB et plus) −24 dB
    g_pop = minimum_filter1d(g_pop, size=29, origin=10)             # de 4 pas (10 ms) avant à 24 pas (60 ms) après le pop (vérifié)
    g_pop = uniform_filter1d(g_pop, size=5)
    # garde-fou v1 (grave < 250 Hz par rapport au médium)
    base, Lmed = np.median((L - M)[voix]), np.median(L[voix])
    g_v1 = uniform_filter1d(minimum_filter1d(np.clip(np.maximum(M + base + 3, Lmed) - L, -MAXDB, 0), size=9), size=9)
    t = np.arange(len(S)) * HOP + HOP / 2; n = np.arange(len(y))
    y1 = hp(y, 90, 3)                                                # 1. coupe-bas raide
    h300 = hp(y1, 300); lo300 = y1 - h300
    g1 = 10 ** (np.interp(n, t, g_pop) / 20)
    y2 = h300 + g1 * lo300
    h250 = hp(y2, 250); lo250 = y2 - h250
    g2 = 10 ** (np.interp(n, t, g_v1) / 20)
    return h250 + g2 * lo250, ref, ex, g_pop

for pub in sys.argv[1:]:
    pub = pub.rstrip("/"); v = f"{pub}/assets/voice.wav"; o = f"{pub}/assets/voice_avant_plosives.wav"
    if not os.path.exists(o): shutil.copy2(v, o)
    y = lire(o)
    out, ref, ex, g = traite(y)
    pk = np.abs(out).max()
    if pk > 0.999: out *= 0.999 / pk
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", v],
                   input=out.astype(np.float64).tobytes(), check=True)
    y2 = lire(v)
    S2, M2, L2, voix2 = mesures(y2); ex2, _ = pops(S2, M2, voix2, ref)
    S1, M1, _, voix1 = mesures(y)
    def evs(e):
        idx = np.where(e > 0)[0]; k = 0; last = -99
        for i in idx:
            if i - last > 8: k += 1
            last = i
        return k
    print(f"== {pub} : {len(y) / SR:.3f} s -> {len(y2) / SR:.3f} s (même longueur)")
    print(f"   pops (souffle 20-100 Hz au-dessus de la voix) : {evs(ex)} -> {evs(ex2)} ; excès max {ex.max():+.1f} -> {ex2.max():+.1f} dB ; "
          f"baisse du grave : max {-g.min():.0f} dB, sur {(g < -3).mean() * 100:.1f} % du temps")
    print(f"   médium 300-3000 Hz (voix) : écart médian {np.median((M2 - M1)[voix1]):+.2f} dB, p99 {np.percentile(np.abs(M2 - M1)[voix1], 99):.2f} dB")
