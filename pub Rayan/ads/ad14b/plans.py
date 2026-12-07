#!/usr/bin/env python3
"""Plans (cadres) de la pub 14 B (= pub 14 sans l'accroche selfie, plans décalés de 339 images), posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad14b"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 99, 0.75), (99, 198, 0.9), (198, 248, 0.78), (248, 336, 0.95), (336, 390, 0.7), (390, 501, 0.85), (501, 559, 0.9), (559, 642, 0.78), (642, 675, 0.85), (675, 753, 1.0), (753, 814, 0.82), (814, 862, 0.9), (862, 976, 0.85), (976, 1065, 0.85), (1065, 1119, 0.8), (1119, 1213, 0.95), (1213, 1230, 0.85), (1230, 1334, 0.85), (1334, 1402, 1.0), (1402, 1450, 0.68), (1450, 1499, 0.9), (1499, 1569, 0.78)]
b = [0]
for s in e["segments"]: b.append(b[-1] + s["frames"])
assert SH[-1][1] == b[-1], (SH[-1][1], b[-1])
for f0, f1, z in SH:
    assert not any(f0 < x < f1 for x in b), f"le plan {f0}-{f1} chevauche une coupe {b}"
e["shots"] = [{"f": [f0, f1], "type": "cam", "zoom": z} for f0, f1, z in SH]
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap")
e["timemap"] = [[339 / 30, 339 / 30 + b[-1] / 30, 0.0]]  # plan.py = celui de la pub 14 : ses numéros d'image (accroche comprise) -> f2t(n) = (n - 339) / 30
e["cut_eps"] = 0.004                                      # instants posés sur une coupe avancés de 4 ms (voir kit/compose.py)
e["timemap_note"] = "pub 14 B : plan.py reprend les numéros d'image et de mot de la pub 14 (accroche selfie de 339 images et 45 mots retirée)"
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(SH), "plans ; durée", b[-1] / 30)
