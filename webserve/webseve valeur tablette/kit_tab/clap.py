"""Claps de synchro : attaque très sèche (montée de > 25 dB en 15 ms jusqu'au niveau de la voix) suivie d'une décroissance lisse
   vers le silence (> 25 dB en 0,6 s, sans nouvelle attaque) — à ne jamais entendre ni voir au début d'une vidéo (règle du 2026-10-20).
   python3 kit_tab/clap.py 0007                      -> liste des claps du rush (début, fin de la résonance)
   python3 kit_tab/clap.py --video videos/v03_…      -> contrôle des débuts de morceaux de coupes.py / edl.json (ALERTE si un clap
                                                       sonne dans les 0,8 s avant un début de morceau ou dedans)"""
import sys, json, wave, re, numpy as np


def env(n):
    w = wave.open(f"travail/audio/{n}.wav"); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = sr // 200                                                      # 5 ms
    e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
    return e, np.percentile(e, 99.5)


def claps(n):
    """attaque : +25 dB en 15 ms jusqu'au niveau de la voix ; puis décroissance d'impulsion : -12 dB à +100 ms, -20 dB à +200 ms,
       jamais au-dessus de pic-6 dB entre +60 et +250 ms (une syllabe, elle, tient sa voyelle). Fin de la résonance : pic-35 dB ou
       nouvelle attaque (la parole qui suit)."""
    e, ref = env(n); out = []; i = 3
    while i < len(e) - 80:
        if e[i] - ref > -12 and e[i] - e[i - 3] > 25:
            pk = i + int(e[i:i + 4].argmax()); top = e[pk]
            if e[pk + 20] <= top - 12 and e[pk + 40] <= top - 20 and e[pk + 12:pk + 50].max() <= top - 6:
                end = pk
                while end < min(len(e) - 4, pk + 160) and e[end] > top - 35 and not (e[end + 3] - e[end] > 10): end += 1
                out.append((round(pk * 0.005, 3), round(end * 0.005, 3))); i = pk + 40; continue
        i += 1
    return out


if sys.argv[1] == "--video":
    vid = sys.argv[2].rstrip("/"); src = open(f"{vid}/coupes.py").read()
    starts = [(m.group(1), float(m.group(2))) for m in re.finditer(r'(?m)^\s*\("(\d{4})", ([\d.]+), [\d.]+', src)]
    cache = {}; bad = 0
    for k, (n, t) in enumerate(starts):
        cl = cache.setdefault(n, claps(n))
        hit = [c for c in cl if c[0] - 0.05 <= t + 0.15 and c[1] >= t - 0.8 and c[0] <= t + 0.15]
        hit = [c for c in hit if c[1] > t - 0.05]                        # résonance encore audible au début du morceau
        if hit: bad += 1; print(f"  ALERTE morceau {k} ({n} à {t:.2f} s) : clap {hit[0][0]:.2f} s, résonance jusqu'à {hit[0][1]:.2f} s -> commencer après")
    print(f"{vid} : {len(starts)} morceaux, {bad} alerte(s) clap")
else:
    for a, b in claps(sys.argv[1]): print(f"clap {a:7.2f} s, résonance jusqu'à {b:.2f} s")
