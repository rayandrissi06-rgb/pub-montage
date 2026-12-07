#!/usr/bin/env python3
"""Ajuste le début / la fin de morceaux d'un montage DÉJÀ resserré (edl.json + words.json), sans tout refaire : le morceau est
   trouvé par son rush et son instant d'entrée approximatif ; les mots qui suivent sont décalés d'autant, ceux du morceau le sont
   par son nouveau début. Sert quand kit/tighten.py a rogné une fin de mot faible (son seuil prend la queue du mot pour du silence)
   ou quand kit_ws/controle_coupes.py signale une coupe dans la voix (2026-10-20).
   usage (racine) : python3 webserve/kit_ws/ajuster_bornes.py <vidéo> 0011:975.30:fin=981.82 0007:4.54:debut=4.30 …
   puis kit/bake_voice.py, plan.py (et bake_band --only des plans touchés)."""
import json, sys
V = sys.argv[1].rstrip("/"); e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json")); FPS = e["fps"]
for arg in sys.argv[2:]:
    n, t, *ops = arg.split(":"); t = float(t); ops = dict(o.split("=") for o in ops)
    B = [0]
    for s in e["segments"]: B.append(B[-1] + s["frames"])
    k = min((i for i, s in enumerate(e["segments"]) if f"_{n}_" in s["src"]), key=lambda i: abs(e["segments"][i]["in"] - t))
    s = e["segments"][k]; t0, t1 = B[k] / FPS, B[k + 1] / FPS
    d0 = d1 = 0
    if "debut" in ops:
        nin = float(ops["debut"]); d0 = round((s["in"] - nin) * FPS); s["in"] = round(nin, 3); s["frames"] += d0
    if "fin" in ops:
        fin = float(ops["fin"]); d1 = round((fin - (s["in"] + s["frames"] / FPS)) * FPS); s["frames"] += d1
    for w in W:
        if w["s"] >= t1 - 0.005: w["s"] = round(w["s"] + (d0 + d1) / FPS, 3); w["e"] = round(w["e"] + (d0 + d1) / FPS, 3)
        elif w["s"] >= t0 - 0.005: w["s"] = round(w["s"] + d0 / FPS, 3); w["e"] = round(w["e"] + d0 / FPS, 3)
    print(f"{s['id']} ({n}) {t0:.2f}-{t1:.2f} s du montage : début {d0:+d} images, fin {d1:+d} images -> {s['in']:.2f}-{s['in'] + s['frames'] / FPS:.2f} s du rush")
W.sort(key=lambda w: w["s"])
for i in range(1, len(W)):
    if W[i]["s"] <= W[i - 1]["s"]: W[i]["s"] = round(W[i - 1]["s"] + 0.03, 3)
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"durée {sum(x['frames'] for x in e['segments']) / FPS:.2f} s")
