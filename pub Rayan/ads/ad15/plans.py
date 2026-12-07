#!/usr/bin/env python3
"""Plans (cadres) des pubs 15 et 15 B, posés APRÈS le resserrage et les fins de mots, calculés sur les mots (words.json) : un changement
   de cadre tombe toujours au début d'un mot. Rush du bureau (06/11) : Rayan très près de la caméra -> zooms LARGES (0,62 = plein
   cadre ; 0,75 = plan moyen ; 0,85 = serré). Accroche : plan d'origine (la caméra part du devis, recadré sur le total, puis pivote vers
   Rayan) jusqu'à la fin du panoramique, puis cadre sur le visage. usage : plans.py <dossier pub>"""
import json, sys
sys.path.insert(0, "kit"); import paths as P
A = sys.argv[1]
e = json.load(open(f"{A}/edl.json")); W = json.load(open(f"{A}/words.json"))
w = [x["w"] for x in W]; T = lambda i: W[i]["s"]; F = lambda s: round(s * 30)
b = [0]
for s in e["segments"]: b.append(b[-1] + s["frames"])
H = w.index("Quand")                                     # 1er mot du corps (l'accroche de 15 B a un mot de moins)
f = lambda j: F(T(H + j)) - 1                            # image de coupe juste avant le mot j du corps (souffle compris)
seg = lambda txt: next(k for k, s in enumerate(e["segments"]) if s["text"].startswith(txt))
s0 = e["segments"][0]; src0 = s0["src"]
L17 = P.rush_file("0017")
SH = []
if "_0016_" in src0:      # pub 15 : un seul morceau d'accroche, panoramique du devis vers Rayan de 4,0 à 5,5 s (rush)
    fw = F(5.55 - s0["in"]); k_et = w.index("Et")
    SH += [("broll", 0, fw, dict(src=src0, **{"in": s0["in"]}, broll_crop=[314, 1116, 1100, 1956])), ("cam", fw, F(T(k_et)) - 1, 0.62), ("cam", F(T(k_et)) - 1, b[1], 0.74)]
else:                     # pub 15 B : 3 morceaux (0014) ; le 1er = devis + panoramique (6,6-7,7 s du rush)
    SH += [("broll", 0, b[1], dict(src=src0, **{"in": s0["in"]}, broll_crop=[314, 949, 1100, 1956])), ("cam", b[1], b[2], 0.62), ("cam", b[2], b[3], 0.74)]   # 0014 : total plus haut -> recadrage plus haut
k = seg("Quand")
SH += [("cam", b[k], f(6), 0.66), ("cam", f(6), b[k + 1], 0.8),                      # Quand j'ai fondé Signé… / …c'était de ramener des prospects
       ("cam", b[k + 1], b[k + 2], 0.64),                                              # Mais au bout de quelques mois…
       ("cam", b[k + 2], f(42), 0.7),                                                 # (carte) Il fallait ramener de vraies consultations…
       ("broll", f(42), b[k + 3], dict(src=L17, **{"in": 5.2})),                       # …comme on l'a fait pour tous nos partenaires : la liste des demandes
       ("cam", b[k + 3], f(53), 0.66), ("cam", f(53), b[k + 4], 0.7),                # Alors mes amis du BTP, / (carte) je vous annonce…
       ("cam", b[k + 4], b[k + 5], 0.76),                                              # Mais attention…
       ("cam", b[k + 5], b[k + 6], 0.66),                                              # (carte) que vous avez les équipes…
       ("cam", b[k + 6], f(113), 0.72), ("cam", f(113), f(125), 0.62), ("cam", f(125), b[k + 7], 0.62)]   # Donc si… / bouton + formulaire / appel
assert SH[-1][2] == b[-1], (SH[-1], b[-1])
cuts = set(b)
for typ, f0, f1, z in SH:
    assert f0 < f1, (typ, f0, f1)
    assert not any(f0 < x < f1 for x in b if typ == "cam"), f"le plan {f0}-{f1} chevauche une coupe {b}"
e["shots"] = [dict(type="cam", f=[f0, f1], zoom=z) if typ == "cam" else dict(type="broll", f=[f0, f1], **z) for typ, f0, f1, z in SH]
if e.get("gel_fin"): e["shots"][-1]["gel"] = e["gel_fin"]          # fin tenue : dernière image figée (voir pub Rayan/outils/fin_tenue.py)
e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap"); e["timemap"] = [[0.0, b[-1] / 30, 0.0]]
e["cut_eps"] = 0.004
json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
print(len(SH), "plans ; durée", b[-1] / 30)
