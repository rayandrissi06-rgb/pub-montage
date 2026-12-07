#!/usr/bin/env python3
"""Plans (cadres) de la pub 12, posés APRÈS le resserrage et les retouches de fins de mots : les numéros d'image de plan.py
   sont ceux du montage actuel (timemap remise à l'identité). Rush 0236 / 0082 : zoom 1.0-1.28 ; 0093 (dehors) : 1.2-1.45 ;
   0.82 = plan d'ensemble sur la terrasse (visage au tiers haut, le chantier autour)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad12"
e = json.load(open(f"{A}/edl.json"))
SH = [(0, 45, 1.24), (45, 133, 1.02),                      # accroche ; « qui fait déjà au minimum 500 000 euros »
      (133, 219, 1.15),                                   # sous la carte « plafond »
      (219, 275, 1.0), (275, 364, 1.05),                  # « c'est bien… » ; marches du niveau supérieur
      (364, 419, 1.08), (419, 463, 1.22), (463, 571, 1.15),   # Chez Signé ; votre entreprise ; carte du mois
      (571, 614, 1.22), (614, 674, 0.82),                 # croire sur parole ; plan d'ensemble « regarder où on est »
      (674, 734, 1.25), (734, 777, 1.45),                 # New Home (dehors) ; le million
      (777, 803, 1.0), (803, 973, 1.12), (973, 1065, 1.25),    # T&T (couloir) : logo ; carte ; 400 euros
      (1065, 1127, 1.05), (1127, 1199, 1.15), (1199, 1242, 1.0), (1242, 1276, 1.25),   # Infiniment Bleu (porche)
      (1276, 1314, 1.0), (1314, 1402, 1.2)]               # bouton (terrasse)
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
