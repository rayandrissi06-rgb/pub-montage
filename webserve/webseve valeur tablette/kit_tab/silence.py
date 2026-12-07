"""Vrai silence le plus proche d'une coupe : pour une FIN, cherche après t (jusqu'à +0,8 s) puis avant (jusqu'à -0,3 s) le 1er point
   où le niveau reste ≤ -36 dB sous la voix pendant 25 ms ; pour un DÉBUT, cherche avant t puis après. Affiche le profil (5 ms) et
   la quantité de voix (> -20 dB) qu'on ajoute ou retire en déplaçant la coupe (= un mot de plus / de moins à vérifier).
   python3 kit_tab/silence.py 0011 fin 58.20     |     python3 kit_tab/silence.py 0011 debut 48.66"""
import sys, wave, numpy as np
n, kind, t = sys.argv[1], sys.argv[2], float(sys.argv[3])
w = wave.open(f"travail/audio/{n}.wav"); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 200; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9); e -= np.percentile(e, 99.5)
i = int(t / 0.005); quiet = lambda k: k >= 0 and k + 5 <= len(e) and e[k:k + 5].max() <= -36
order = (list(range(i, i + 160)) + list(range(i - 1, i - 60, -1))) if kind == "fin" else (list(range(i - 5, i - 160, -1)) + list(range(i, i + 60)))
k = next((k for k in order if quiet(k)), None)
if k is None: print(f"{n} {kind} {t:.2f} : AUCUN vrai silence proche -> retirer ou garder la phrase entière"); sys.exit()
tk = (k + 2) * 0.005 if kind == "fin" else (k + 3) * 0.005
lo, hi = sorted((i, k)); voix = float((e[lo:hi] > -20).sum() * 0.005)
print(f"{n} {kind} {t:.2f} -> {tk:.3f} ({tk - t:+.2f} s, {voix:.2f} s de voix {'ajoutée' if (tk > t) == (kind == 'fin') else 'retirée'})")
a, b = min(i, k) - 20, max(i, k) + 25
print("   profil :", " ".join(f"{(j * 0.005):.2f}:{e[j]:.0f}" for j in range(max(a, 0), min(b, len(e)), 3)))
