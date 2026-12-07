#!/usr/bin/env python3
"""Plans (cadres) de la pub 14, posés APRÈS le resserrage et les retouches de fins de mots (numéros d'image du montage actuel).
   Accroche selfie (0239, tenu à la main) : « cam » 0.72 quand le visage est là, « broll » plein cadre quand Rayan tourne le téléphone
   vers le chantier. Rush 0237 = copie basse définition (.LRF 720×1280) : zooms ≤ 1.0 (0.68-0.9 surtout) pour rester net ;
   un plan ne chevauche jamais deux morceaux (bake_video lit le rush d'un seul tenant)."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad14"
e = json.load(open(f"{A}/edl.json"))
b = [0]
for s in e["segments"]: b.append(b[-1] + s["frames"])
SEL = e["segments"][0]["src"]; SEL_IN = e["segments"][0]["in"]
BR = lambda f0, f1: {"f": [f0, f1], "type": "broll", "src": SEL, "in": round(SEL_IN + f0 / 30, 3)}
SH = [BR(0, 66), BR(66, 105), BR(105, 190), BR(190, 270), BR(270, 339),                 # accroche selfie : plein cadre (tenu à la main)
      (339, 438, 0.75),                                   # « je suis sur le chantier de Benjamin » (bandeau)
      (438, 537, 0.9),                                    # « Benjamin préfère rester discret »
      (537, 587, 0.78), (587, 675, 0.95),                 # l'invitation ; la Côte d'Azur
      (675, 729, 0.7), (729, 840, 0.85),                  # « ce type de chantier » (plan d'ensemble) ; carte 100 000 €
      (840, 898, 0.9), (898, 981, 0.78),                  # le dossier confidentiel
      (981, 1014, 0.85), (1014, 1092, 1.0), (1092, 1153, 0.82),   # « son premier rendez-vous… 32 euros »
      (1153, 1201, 0.9), (1201, 1315, 0.85), (1315, 1404, 0.85),  # « le plus intéressant » ; carte chronologie (2 morceaux)
      (1404, 1458, 0.8), (1458, 1552, 0.95),              # « imaginez… se répète plusieurs fois par mois »
      (1552, 1569, 0.85), (1569, 1673, 0.85), (1673, 1741, 1.0), (1741, 1789, 0.68),   # « découvrir quel système » ; prospects ; « comme celui-ci »
      (1789, 1838, 0.9), (1838, 1908, 0.78)]              # le formulaire
shots = []
for s in SH:
    if isinstance(s, dict): shots.append(s); f0, f1 = s["f"]
    else: f0, f1, z = s; shots.append({"f": [f0, f1], "type": "cam", "zoom": z})
    assert not any(f0 < x < f1 for x in b), f"le plan {f0}-{f1} chevauche une coupe {b}"
assert shots[-1]["f"][1] == b[-1] and all(shots[i]["f"][1] == shots[i + 1]["f"][0] for i in range(len(shots) - 1))
e["shots"] = shots
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap")
e["timemap"] = [[0.0, b[-1] / 30, 0.0]]                   # plan.py écrit sur le montage actuel : f2t(n) = n / 30
e["cut_eps"] = 0.004                                      # instants posés sur une coupe avancés de 4 ms (voir kit/compose.py)
e["timemap_note"] = "identité : plan.py est écrit après kit/tighten.py et les retouches (ancienne table dans timemap_resserrage)"
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(shots), "plans ; durée", b[-1] / 30)
