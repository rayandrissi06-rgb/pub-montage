#!/usr/bin/env python3
"""BLANC RÉEL À CHAQUE RACCORD DE PRISE (19/11, Signé : « il y a un blanc ») — dans la voix montée : de la fin de la parole avant la coupe
   (dernier son > voix − 30 dB sur ≥ 30 ms) au retour de la parole après (1er son > voix − 30 dB sur ≥ 30 ms). Cible ~0,25 s (règle
   « pause après fin de phrase ») ; au-delà de 0,35 s on propose de retirer le trop-plein au DÉBUT de la prise suivante (silence pur,
   jusqu'à 0,07 s avant l'attaque) puis à la fin de la précédente (jusqu'à 0,12 s après la fin du mot).
   usage : blancs_raccords.py <pub> [--appliquer]  (--appliquer : retoucher.py --retirer, mots recalés d'abord)"""
import json, subprocess, sys
import numpy as np
A = sys.argv[1].rstrip("/"); APP = "--appliquer" in sys.argv
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{A}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
x = np.frombuffer(r.stdout, np.float32); n = 80; m = len(x) // n                    # pas de 5 ms
L = 10 * np.log10((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12); ref = np.percentile(L, 95); on = L > ref - 26
e = json.load(open(f"{A}/edl.json")); B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
def parole_avant(k):
    run = 0
    while k > 0:
        run = run + 1 if on[k] else 0
        if run >= 8: return k + 8
        k -= 1
    return 0
def parole_apres(k):
    run = 0; k0 = k
    while k < len(on):
        run = run + 1 if on[k] else 0
        if run >= 8: return k - 7
        k += 1
    return len(on)
ops = []
print(f"== {A} (voix {ref:.0f} dB, silence < {ref - 26:.0f} dB)")
for j in range(1, len(B) - 1):
    c = int(round(B[j] / 30 * 200)); fin = parole_avant(c); deb = parole_apres(c)
    gap = (deb - fin) / 200
    flag = ""
    if gap > 0.35:
        trop = gap - 0.25
        # d'abord le début de la prise suivante (jusqu'à 0,07 s avant l'attaque), puis la fin de la précédente (jusqu'à 0,12 s après le mot)
        dispo_deb = max(0.0, (deb - c) / 200 - 0.07); dispo_fin = max(0.0, (c - fin) / 200 - 0.12)
        r_deb = min(trop, dispo_deb); r_fin = min(trop - r_deb, dispo_fin)
        t_cut = B[j] / 30
        if r_deb >= 0.034: ops.append((t_cut, t_cut + r_deb))
        if r_fin >= 0.034: ops.append((t_cut - r_fin, t_cut))
        flag = f"  <-- trop long : retirer {r_deb:.2f} s au début de la prise suivante, {r_fin:.2f} s à la fin de la précédente"
    print(f"  coupe {B[j] / 30:6.2f} ({e['segments'][j]['id']}) : fin de parole {fin / 200:6.2f}, reprise {deb / 200:6.2f} -> blanc {gap:.2f} s{flag}")
print(f"-> {len(ops)} retouche(s) proposée(s)")
if APP and ops:
    W = json.load(open(f"{A}/words.json")); WW = W["words"] if isinstance(W, dict) else W
    for a, b in ops:                      # un mot dont le début (Whisper) tombe dans le silence retiré : recalé après la zone
        for w in WW:
            if a - 0.01 <= w["s"] < b and w["e"] > b: w["s"] = round(b + 0.01, 3)
            if a < w["e"] <= b + 0.01 and w["s"] < a: w["e"] = round(a - 0.01, 3)
    json.dump(W, open(f"{A}/words.json", "w"), ensure_ascii=False, indent=1)
    for a, b in sorted(ops, reverse=True):          # de la fin vers le début : les temps des retouches suivantes ne bougent pas
        subprocess.run(["work/.venv/bin/python", "webserve/kit_ws/retoucher.py", A, "--retirer", f"{a:.3f}", f"{b:.3f}"], check=True)
