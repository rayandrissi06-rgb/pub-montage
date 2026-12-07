#!/usr/bin/env python3
"""Synchronisation par le SON : où une source (reel « réagi » joué par le téléphone, enregistrement d'écran de l'iPad qui a capté la
   voix…) se trouve dans un rush. Corrélation des enveloppes (10 ms, passe-haut 2 s : on compare les syllabes, pas le niveau moyen),
   puis affinage sur le signal (1 ms). Donne : temps rush = temps source + D, et la qualité (pic / 2e pic).
   Vérifier ensuite à l'oreille ou à l'image : une source jouée en boucle donne plusieurs pics (prendre la bonne boucle).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/synchro_son.py <source (vidéo ou wav)> <rush NNNN> [t0 t1 : plage du rush]"""
import os, subprocess, sys
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit"))
import paths as P

SR = 16000


def pcm(path):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32)


def env(x, hop=160):
    n = len(x) // hop
    e = np.log(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-5)
    k = 200                                                          # passe-haut 2 s
    return e - np.convolve(e, np.ones(k) / k, "same")


src, n = sys.argv[1], sys.argv[2]
t0, t1 = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else (0.0, None)
a = pcm(src); r = pcm(P.audio(n))
r = r[int(t0 * SR):int(t1 * SR) if t1 else None]
ea, er = env(a), env(r)
ea = (ea - ea.mean()) / (ea.std() + 1e-9); er = (er - er.mean()) / (er.std() + 1e-9)
c = np.correlate(np.pad(er, (len(ea), len(ea))), ea, "valid") / len(ea)     # décalages de -len(ea) à len(er)
lags = np.arange(len(c)) - len(ea)
i = int(np.argmax(c)); best = c[i]
masked = c.copy(); masked[max(0, i - 100):i + 100] = -9                      # 2e pic à plus d'1 s
j = int(np.argmax(masked))
D = lags[i] * 0.01
# affinage sur le signal : ±30 ms autour de D, pas de 1 ms
s0 = int(max(0, D) * SR); s1 = s0 + min(len(a), len(r) - s0)
best_f, Df = -9, D
for d in np.arange(D - 0.03, D + 0.0305, 0.001):
    o = int(round(d * SR)); ia = max(0, -o); ir = max(0, o); m = min(len(a) - ia, len(r) - ir)
    if m < SR: continue
    x, y = a[ia:ia + m], r[ir:ir + m]
    v = float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-9))
    if v > best_f: best_f, Df = v, d
print(f"{os.path.basename(src)} dans {n} : temps rush = temps source + {Df + t0:.3f} s   (enveloppe {best:.2f}, 2e pic {c[j]:.2f} à "
      f"{lags[j] * 0.01 + t0:+.2f} s ; signal {best_f:.2f})")
