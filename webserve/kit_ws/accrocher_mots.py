#!/usr/bin/env python3
"""Après une retouche : le 1er mot après chaque COUPE est accroché sur la reprise réelle de la voix.
   Whisper place souvent ce mot dans la pause (avant la coupe, ou dans le silence qui la suit) : le sous-titre apparaîtrait avant
   que le mot soit dit. On ne touche QUE ce mot-là (une première version qui recalait tous les mots était trop agressive :
   avec du bruit de fond, les consonnes faibles passaient pour du silence et des mots se retrouvaient 0,3 s en retard).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/accrocher_mots.py <dossier vidéo> [--essai]"""
import json, subprocess, sys, numpy as np
V = sys.argv[1].rstrip("/"); W = json.load(open(f"{V}/words.json")); e = json.load(open(f"{V}/edl.json")); SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
ref = np.sqrt((y ** 2).mean())
lv = lambda t: 20 * np.log10(np.sqrt((y[int(t * SR):int((t + 0.02) * SR)] ** 2).mean()) / ref + 1e-9)
L = np.array([lv(t) for t in np.arange(0, len(y) / SR - 0.02, 0.02)])
p10, p90 = np.percentile(L, 10), np.percentile(L, 90); THR = p10 + 0.3 * (p90 - p10)      # seuil bas : une consonne compte
B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
n = 0
for b in [x / 30 for x in B[1:-1]]:
    k = next((i for i, w in enumerate(W) if (w["s"] + w["e"]) / 2 >= b), None)
    if k is None: continue
    if W[k]["s"] < b - 0.05:      # 11/11 (v20) : mot qui COMMENCE avant la coupe (sa fin déborde par-dessus) = dernier mot du morceau
        print(f"  ATTENTION coupe {b:7.2f} : « {W[k]['w']} » ({W[k]['s']:.2f}-{W[k]['e']:.2f}) déborde sur la coupe : non touché (corriger sa fin)")
        continue                  # d'avant, pas le 1er du suivant (l'« étaler » décalait tout le morceau suivant de 0,44 s)
    t = b
    while t < b + 0.8 and not (lv(t) > THR and lv(t + 0.02) > THR): t += 0.02     # reprise de la voix après la coupe
    if t >= b + 0.8: continue
    nxt = W[k + 1]["s"] if k + 1 < len(W) else 1e9
    if W[k]["s"] < t - 0.06 and t < nxt - 0.04:
        print(f"  coupe {b:7.2f} : « {W[k]['w']} » {W[k]['s']:.2f} -> {t:.2f}")
        W[k]["s"] = round(t, 3); W[k]["e"] = max(W[k]["e"], W[k]["s"] + 0.06); n += 1
    elif W[k]["s"] < t - 0.12:
        # plusieurs mots en avance (v07, 2026-10-21 : morceau qui commence par 0,5 s de silence, make_words colle le 1er mot à la
        # coupe et tasse les suivants) : on étale les mots du morceau entre la reprise de la voix et la fin du dernier mot du morceau
        fin = next((x / 30 for x in B if x / 30 > b + 0.01), 1e9)
        ks = [i for i in range(k, len(W)) if W[i]["s"] < fin - 0.02]
        s0, E = W[k]["s"], W[ks[-1]]["e"]
        if E - t > 0.3 and E > s0:
            f = (E - t) / (E - s0)
            for i in ks: W[i]["s"] = round(t + (W[i]["s"] - s0) * f, 3); W[i]["e"] = round(t + (W[i]["e"] - s0) * f, 3)
            print(f"  coupe {b:7.2f} : {len(ks)} mots étalés, « {W[k]['w']} » {s0:.2f} -> {t:.2f}"); n += 1
if "--essai" in sys.argv: print(f"{n} changement(s) (essai : rien d'écrit)"); sys.exit()
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=1)
print(f"{n} mot(s) accroché(s) après une coupe (seuil {THR:.0f} dB)")
