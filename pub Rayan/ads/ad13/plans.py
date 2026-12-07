#!/usr/bin/env python3
"""Plans (cadres) de la pub 13, posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad13"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 41, 1.25), (41, 102, 1.05),                      # accroche : le million ; « de rénovation haut de gamme »
      (102, 128, 1.12), (128, 244, 1.15),                 # « c'est ce qu'on a apporté » ; sous la carte New Home
      (244, 302, 1.0), (302, 363, 1.12),                  # « si vous dirigez… » ; « 500 000 euros… »
      (363, 436, 1.2),                                    # « et que vos chantiers dépendent du bouche-à-oreille »
      (436, 497, 1.0), (497, 546, 1.25),                  # « on installe un système… » ; « …change radicalement »
      (546, 591, 1.25), (591, 759, 1.15), (759, 850, 1.4),     # T&T (dehors) : logo ; carte ; 400 euros
      (850, 912, 1.05), (912, 984, 1.15), (984, 1027, 1.0), (1027, 1061, 1.25),   # Infiniment Bleu (porche)
      (1061, 1107, 1.1), (1107, 1214, 1.15),              # pas de la chance ; carte méthode
      (1214, 1252, 1.0), (1252, 1340, 1.2)]               # bouton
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
