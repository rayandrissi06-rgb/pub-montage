#!/usr/bin/env python3
"""Contrôle des coupes AVANT tout rendu — version webserve de `webseve valeur tablette/kit_tab/controle_coupes.py` (règle « coupes au
   vrai silence », 2026-10-20, tous projets).
   1. COUPE DANS LA VOIX : chaque début / fin de morceau doit tomber dans un vrai silence, mesuré sur ~20 ms au point de coupe :
      ≤ -30 dB sous la voix (99,5e centile du rush) — ou, quand le fond est plus fort que ça (restaurant, rue : le Nobu ne descend
      jamais à -30), ≤ fond + 5 dB (fond = 10e centile de la plage ±3 s).
   2. MOT COLLÉ : la voix reprend moins de 60 ms après une fin de morceau = coupe au ras du mot suivant.
   3. MOT ÉTIRÉ : un mot que Whisper fait durer anormalement (> 0,85 s, ou > 0,16 s par lettre + 0,25) cache souvent une reprise.
   Les découpages internes du resserrage (deux morceaux contigus du même rush) ne sont pas des coupes.
   usage (racine) : python3 webserve/kit_ws/controle_coupes.py webserve/videos/<vidéo>"""
import json, os, re, sys, wave
import numpy as np
SEUIL = -30.0
vid = sys.argv[1].rstrip("/"); _aud = {}


def lev(n):
    if n not in _aud:
        w = wave.open(f"webserve/travail/audio/{n}.wav"); sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        hop = sr // 200; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
        _aud[n] = (e, np.percentile(e, 99.5))
    return _aud[n]


def at(n, t0, t1):
    e, ref = lev(n); a = min(len(e) - 1, max(0, int(t0 / 0.005))); b = min(len(e), max(a + 1, int(t1 / 0.005)))   # (reel : début à 0 s, fin = fin du fichier)
    return float(e[a:b].max() - ref)


def seuil(n, t):
    e, ref = lev(n); a, b = max(0, int((t - 3) / 0.005)), int((t + 3) / 0.005)
    return max(SEUIL, float(np.percentile(e[a:b], 10) - ref) + 5)


E = json.load(open(f"{vid}/edl.json"))
# un morceau qui n'est pas un rush DJI (le reel « réagi » d'une vidéo react) a son propre son : son nom de fichier sert de numéro
# (travail/audio/<nom>.wav, comme kit/paths.rush_num)
rn = lambda src: (re.search(r"_(\d{4})_D", src) or re.search(r"([a-z0-9_]+)\.[a-z0-9]+$", src.lower())).group(1)
segs = [(rn(s["src"]), s["in"], s["in"] + s["frames"] / 30, s["id"]) for s in E["segments"]]
alertes = []; t = 0.0
for k, (n, a, b, sid) in enumerate(segs):
    prev = segs[k - 1] if k else None; nxt = segs[k + 1] if k + 1 < len(segs) else None
    if not (prev and prev[0] == n and abs(prev[2] - a) < 0.02):
        la, s = at(n, a - 0.005, a + 0.015), seuil(n, a)
        if la > s: alertes.append(f"{sid} ({n}) DÉBUT {a:.2f} s (montage {t:.2f}) dans la voix ({la:+.0f} dB, seuil {s:+.0f}) : début rogné ou reste du mot d'avant")
    if not (nxt and nxt[0] == n and abs(nxt[1] - b) < 0.02):
        lb, s = at(n, b - 0.015, b + 0.005), seuil(n, b); la2 = at(n, b, b + 0.06)
        if lb > s: alertes.append(f"{sid} ({n}) FIN {b:.2f} s (montage {t + b - a:.2f}) dans la voix ({lb:+.0f} dB, seuil {s:+.0f}) : fin de mot rognée")
        elif la2 > s + 6 and nxt is not None: alertes.append(f"{sid} ({n}) FIN {b:.2f} s : la voix reprend ({la2:+.0f} dB) moins de 60 ms après — mot collé, coupe au ras")
    t += b - a
if os.path.exists(f"{vid}/words.json"):
    for w in json.load(open(f"{vid}/words.json")):
        d = w["e"] - w["s"]; L = len(re.sub(r"[^\wÀ-ÿ]", "", w["w"]))
        if d > 0.85 or (L and d > 0.16 * L + 0.25):
            alertes.append(f"mot étiré « {w['w']} » {d:.2f} s à {w['s']:.2f} s du montage : reprise cachée possible, à écouter")
for a in alertes: print("  ALERTE", a)
print(f"{vid} : {len(segs)} morceaux, {len(alertes)} alerte(s)")
