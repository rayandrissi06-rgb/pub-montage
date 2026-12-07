#!/usr/bin/env python3
"""Plans (cadres) de la pub 16, posés APRÈS le resserrage et les fins de mots, calculés sur les mots (words.json). Bureau du 06/11 :
   zooms LARGES (0,62 plein cadre … 0,85 serré). Le morceau 0017 (liste des demandes lue par Rayan) = plan d'écran plein cadre."""
import json, sys
A = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad16"
e = json.load(open(f"{A}/edl.json")); W = json.load(open(f"{A}/words.json"))
F = lambda s: round(s * 30); f = lambda i: F(W[i]["s"]) - 1
sys.path.insert(0, "pub Rayan/outils"); import groupes as G
b = G.bornes(e)                                                   # morceaux d'ORIGINE (07/11 : blancs resserrés -> S7, S7', S7''…)
L = next(s for s in e["segments"] if "_0017_" in s["src"])
SH = [("cam", 0, f(11), 0.66), ("cam", f(11), b[1], 0.78),             # Je parlais récemment avec Benjamin… / que j'accompagne…
      ("cam", b[1], b[2], 0.85),                                       # Et il m'a dit quelque chose de très intéressant.
      ("cam", b[2], f(47), 0.68), ("cam", f(47), b[3], 0.78),          # Il m'a dit : Rayan… / je dors beaucoup mieux la nuit… (carte dès « j'ai »)
      ("cam", b[3], b[4], 0.7),                                        # (carte) moins de stress… prévisibles
      ("cam", b[4], f(82), 0.72), ("cam", f(82), b[5], 0.7),           # Et franchement… / (carte iceberg) que le service…
      ("cam", b[5], f(107), 0.66), ("cam", f(107), b[6], 0.8),         # Bon, je vais quand même vous montrer / quelques projets…
      ("broll", b[6], b[7], dict(src=L["src"], **{"in": L["in"]})),    # la liste des demandes (Rayan la lit)
      ("cam", b[7], f(175), 0.7), ("cam", f(175), b[8], 0.62),         # Et du coup, si vous… / que vous ne voulez pas simplement survivre
      ("cam", b[8], b[9], 0.76),                                       # mais que vous cherchez réellement à faire grandir votre entreprise
      ("cam", b[9], b[10], 0.68),                                      # (carte cible) il vous manque peut-être simplement un vrai système…
      ("cam", b[10], f(211), 0.62), ("cam", f(211), b[11], 0.62)]       # Remplissez le formulaire… / je vous appellerai personnellement…
SH = G.decouper(SH, e)                                             # coupes internes : cadre alterné / bouts d'écran recalés
assert SH[-1][2] == b[-1], (SH[-1], b[-1])
bc = G.coupes(e)
for typ, f0, f1, z in SH:
    assert f0 < f1, (typ, f0, f1)
    assert not any(f0 < x < f1 for x in bc), f"le plan {f0}-{f1} chevauche une coupe {bc}"
e["shots"] = [dict(type="cam", f=[f0, f1], zoom=z) if typ == "cam" else dict(type="broll", f=[f0, f1], **z) for typ, f0, f1, z in SH]
if e.get("gel_fin"): e["shots"][-1]["gel"] = e["gel_fin"]          # fin tenue : dernière image figée (voir pub Rayan/outils/fin_tenue.py)
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap"); e["timemap"] = [[0.0, b[-1] / 30, 0.0]]
e["cut_eps"] = 0.004
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(SH), "plans ; durée", b[-1] / 30)
