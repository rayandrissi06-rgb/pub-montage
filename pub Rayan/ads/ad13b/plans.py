#!/usr/bin/env python3
"""Plans (cadres) de la pub 13 B, posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad13b"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 41, 1.25), (41, 102, 1.05), (102, 128, 1.12), (128, 244, 1.15), (244, 302, 1.0), (302, 363, 1.12),
      (363, 436, 1.2), (436, 497, 1.0), (497, 546, 1.25),                        # = pub 13 jusqu'à « …radicalement »
      (546, 580, 1.05), (580, 652, 1.15), (652, 695, 1.0), (695, 729, 1.25),     # Infiniment Bleu (porche)
      (729, 755, 1.0), (755, 943, 1.12), (943, 1017, 1.25),                      # T&T (couloir) : logo ; carte ; 400 euros
      (1017, 1063, 1.1), (1063, 1170, 1.15),                                     # pas de la chance ; carte méthode
      (1170, 1208, 1.0), (1208, 1296, 1.2)]                                      # bouton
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
