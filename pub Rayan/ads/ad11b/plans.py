#!/usr/bin/env python3
"""Plans (cadres) de la pub 11 B, posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad11b"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 51, 1.22), (51, 126, 1.0), (126, 212, 1.12), (212, 280, 1.15), (280, 340, 1.0), (340, 403, 1.25),
      (403, 437, 1.06), (437, 477, 1.22), (477, 540, 1.15), (540, 582, 1.2), (582, 645, 0.82),      # = pub 11 jusqu'à « …actuellement »
      (645, 679, 1.05), (679, 752, 1.15), (752, 794, 1.0), (794, 828, 1.25),     # Infiniment Bleu (porche) : nom ; carte ; signé ; 2 semaines
      (828, 885, 1.18), (885, 930, 1.0), (930, 974, 1.22), (974, 1072, 0.9),     # New Home (terrasse, prise du 21/10)
      (1072, 1099, 1.0), (1099, 1286, 1.12), (1286, 1360, 1.25),                 # T&T (couloir) : logo ; carte ; 400 euros
      (1360, 1398, 1.0), (1398, 1486, 1.2)]                                      # bouton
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
