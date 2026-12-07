#!/usr/bin/env python3
"""Relecture d'un passage du montage : les TROIS transcriptions côte à côte — sous-titres (words.json), contrôle de la voix finale
   (build/voice_final.json, fait par kit/texte_attendu.py) et rush d'origine (travail/tr/<n°>.json, sur la prise complète, donc AVEC ce
   que le montage a retiré) — plus les coupes du passage (rush in/out). Pour trancher à 2 contre 1 un écart signalé, et voir si un
   petit mot (« et », « et bien ») a été mangé par le resserrage : il est dans le rush, entre deux morceaux, mais plus dans le montage.
   usage (racine) : python3 webserve/kit_ws/trois_versions.py <dossier vidéo> t0 t1 [t0 t1 …]   (secondes du montage)"""
import json, os, re, sys
V = sys.argv[1].rstrip("/"); T = [float(x) for x in sys.argv[2:]]
W = json.load(open(f"{V}/words.json")); e = json.load(open(f"{V}/edl.json"))
H = json.load(open(f"{V}/build/voice_final.json")) if os.path.exists(f"{V}/build/voice_final.json") else []
segs, t = [], 0.0
for s in e["segments"]:
    d = s["frames"] / e.get("fps", 30); segs.append((t, t + d, s)); t += d
tr = {}
def rush_words(src, a, b):
    m = re.search(r"_(\d{4})_D", src)
    if not m: return []
    n = m.group(1)
    if n not in tr:
        p = f"webserve/travail/tr/{n}.json"
        tr[n] = [w for sg in json.load(open(p))["segments"] for w in sg.get("words", [])] if os.path.exists(p) else []
    return [w for w in tr[n] if a - 0.05 <= w["start"] <= b + 0.05]
for k in range(0, len(T), 2):
    a, b = T[k], T[k + 1]
    print(f"===== {a:.2f}-{b:.2f} s")
    print("  sous-titres :", " ".join(f"{w['w']}@{w['s']:.2f}" for w in W if a <= w["s"] <= b))
    print("  contrôle    :", " ".join(f"{w['w']}@{w['s']:.2f}" for w in H if a <= w["s"] <= b))
    inside = [(x0, x1, s) for x0, x1, s in segs if x1 > a and x0 < b]
    for j, (x0, x1, s) in enumerate(inside):
        r0, r1 = s["in"] + max(0, a - x0), s["in"] + min(x1, b) - x0
        print(f"  morceau {x0:.2f}-{x1:.2f} = rush {s['in']:.2f}-{s['in'] + x1 - x0:.2f} :",
              " ".join(f"{w['word'].strip()}@{w['start']:.2f}" for w in rush_words(s.get("src", ""), r0, r1)))
        if j + 1 < len(inside):
            g0, g1 = s["in"] + x1 - x0, inside[j + 1][2]["in"]
            if inside[j + 1][2].get("src") == s.get("src") and 0 < g1 - g0 < 3:
                gone = rush_words(s.get("src", ""), g0 + 0.05, g1 - 0.05)
                print(f"    coupe : rush {g0:.2f} -> {g1:.2f} ({g1 - g0:.2f} s retirées)", ("RETIRÉ : " + " ".join(w["word"].strip() for w in gone)) if gone else "")
