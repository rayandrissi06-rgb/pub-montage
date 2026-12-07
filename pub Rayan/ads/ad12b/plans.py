#!/usr/bin/env python3
"""Plans (cadres) de la pub 12 B, posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad12b"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 45, 1.24), (45, 133, 1.02), (133, 219, 1.15), (219, 275, 1.0), (275, 364, 1.05),
      (364, 419, 1.08), (419, 463, 1.22), (463, 571, 1.15), (571, 614, 1.22), (614, 674, 0.82),     # = pub 12 jusqu'à « …actuellement »
      (674, 731, 1.15), (731, 776, 1.0), (776, 824, 1.22), (824, 918, 0.9),      # New Home (terrasse, prise du 21/10) : le million
      (918, 980, 1.05), (980, 1052, 1.15), (1052, 1095, 1.0), (1095, 1129, 1.25),  # Infiniment Bleu (porche)
      (1129, 1155, 1.0), (1155, 1325, 1.12), (1325, 1417, 1.25),                 # T&T (couloir) : logo ; carte ; 400 euros
      (1417, 1455, 1.0), (1455, 1543, 1.2)]                                      # bouton
b = [0]
for s in e["segments"]: b.append(b[-1] + s["frames"])
assert SH[-1][1] == b[-1], (SH[-1][1], b[-1])
for f0, f1, z in SH:
    assert not any(f0 < x < f1 for x in b), f"le plan {f0}-{f1} chevauche une coupe {b}"
e["shots"] = [{"f": [f0, f1], "type": "cam", "zoom": z} for f0, f1, z in SH]
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap")
e["timemap"] = [[0.0, b[-1] / 30, 0.0]]                   # plan.py écrit sur le montage actuel : f2t(n) = n / 30
e["cut_eps"] = 0.004                                      # instants posés sur une coupe avancés de 4 ms (voir kit/compose.py)
e["timemap_note"] = "identité : plan.py est écrit après kit/tighten.py et les retouches (ancienne table dans timemap_resserrage)"
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(SH), "plans ; durée", b[-1] / 30)
