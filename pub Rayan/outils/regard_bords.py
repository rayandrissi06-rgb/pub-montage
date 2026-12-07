#!/usr/bin/env python3
"""Regards hors caméra AUX BORDS DES PRISES et EN PLEINE PHRASE (19/11, Signé : « on le voit regarder de côté sur toutes les créas, tu
   vois exactement cette image à chaque fois ») — à partir de regard_<pub>.json (regard.py, 30 i/s, dx par rapport au regard habituel).
   - FIN de prise : après le dernier mot du morceau, la 1re image d'une suite d'images « hors caméra » (|dx| ≥ seuil, ou yeux non
     mesurables entre deux images hors caméra) qui va jusqu'à la coupe -> on FIGE l'image juste avant (gel = n images) ;
   - DÉBUT de prise : avant le 1er mot, les images hors caméra depuis la coupe -> la 1re bonne image remplace les précédentes (gel_debut) ;
   - MILIEU : suites ≥ 0,2 s pendant la parole (pas un clignement : yeux ouverts, mesurés) -> à couvrir (carte) ou prise à changer.
   Les temps sont ceux du montage ; un morceau est repéré par son début dans le rush (survit aux nouveaux plans).
   usage : regard_bords.py <pub> [--seuil 0.15]  -> <pub>/regards.json"""
import json, os, sys
A = sys.argv[1].rstrip("/"); SEUIL = float(sys.argv[sys.argv.index("--seuil") + 1]) if "--seuil" in sys.argv else 0.15
R = json.load(open(f"{A}/regard_{os.path.basename(A)}.json")); T, DX = R["t"], R["dx"]
e = json.load(open(f"{A}/edl.json")); S = e["segments"]; B = [0]
for s in S: B.append(B[-1] + s["frames"])
W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
off = [dx is not None and abs(dx) >= SEUIL for dx in DX]
nan = [dx is None for dx in DX]
fr = {round(t * 30): k for k, t in enumerate(T)}
def est_off(f):
    k = fr.get(f)
    return k is not None and off[k]
def est_off_ou_nan(f):
    k = fr.get(f)
    return k is not None and (off[k] or nan[k])
out = dict(fins=[], debuts=[], milieux=[])
for j, s in enumerate(S):
    a, b = B[j], B[j + 1]
    ws = [w for w in W if a / 30 - 0.02 <= (w["s"] + w["e"]) / 2 < b / 30]
    if not ws: continue
    f_last = round((ws[-1]["e"] + 0.02) * 30); f_first = round((ws[0]["s"] - 0.02) * 30)
    # FIN : entre la fin du dernier mot (−0,2 s : un regard qui part sur la dernière syllabe) et la coupe, la 1re image hors caméra ->
    # on fige depuis là jusqu'à la coupe (un coup d'œil suivi d'un retour à l'objectif se voit aussi).
    f0 = max(a, round((ws[-1]["e"] - 0.20) * 30))
    hors = [f for f in range(f0, b) if est_off(f)]
    if hors:
        g = b - hors[0]
        out["fins"].append(dict(morceau=s["id"], rush_in=s["in"], src=os.path.basename(s["src"]), gel=g, t=round(hors[0] / 30, 3),
                                coupe=round(b / 30, 3), dernier_mot=ws[-1]["w"], pendant_mot=bool(hors[0] / 30 < ws[-1]["e"])))
    # DÉBUT : de la coupe au 1er mot (+0,1 s), la dernière image hors caméra -> la 1re bonne image d'après la remplace depuis la coupe
    f1 = min(b - 1, round((ws[0]["s"] + 0.10) * 30))
    hors = [f for f in range(a, f1 + 1) if est_off(f)]
    if hors:
        out["debuts"].append(dict(morceau=s["id"], rush_in=s["in"], src=os.path.basename(s["src"]), gel_debut=hors[-1] + 1 - a, t=round(a / 30, 3),
                                  premier_mot=ws[0]["w"], pendant_mot=bool(hors[-1] / 30 > ws[0]["s"])))
# MILIEU : suites hors caméra (yeux ouverts) ≥ 0,2 s pendant la parole
k = 0
while k < len(T):
    if not off[k]: k += 1; continue
    j = k
    while j + 1 < len(T) and (off[j + 1] or (nan[j + 1] and j + 2 < len(T) and off[j + 2])): j += 1
    t0, t1 = T[k], T[j] + 1 / 30
    parle = any(w["s"] <= (t0 + t1) / 2 <= w["e"] + 0.05 for w in W)
    mesurees = sum(1 for q in range(k, j + 1) if off[q])
    if t1 - t0 >= 0.2 and mesurees >= 5 and parle:
        out["milieux"].append(dict(t0=round(t0, 3), t1=round(t1, 3), dx_moy=round(sum(DX[q] for q in range(k, j + 1) if DX[q] is not None) / mesurees, 2),
                                   mots=" ".join(w["w"] for w in W if w["e"] > t0 and w["s"] < t1)))
    k = j + 1
# on COMPLÈTE regards.json (une 2e analyse, faite sur une bande déjà figée, ne doit pas effacer les gels de la 1re) : gel max par morceau
if os.path.exists(f"{A}/regards.json"):
    old = json.load(open(f"{A}/regards.json"))
    for cle, champ in (("fins", "gel"), ("debuts", "gel_debut")):
        par = {(x["src"], round(x["rush_in"], 3)): x for x in old.get(cle, [])}
        for x in out[cle]:
            k = (x["src"], round(x["rush_in"], 3))
            if k not in par or x[champ] > par[k][champ]: par[k] = x
        out[cle] = list(par.values())
json.dump(out, open(f"{A}/regards.json", "w"), ensure_ascii=False, indent=1)
print(f"== {A} : {len(out['fins'])} fins de prise à figer, {len(out['debuts'])} débuts, {len(out['milieux'])} regards ≥ 0,2 s en pleine phrase")
for x in out["fins"]: print(f"   FIN   {x['morceau']:5s} gel {x['gel']:2d} images depuis {x['t']:6.2f} (coupe {x['coupe']:.2f}, après « {x['dernier_mot']} »){' PENDANT LE MOT' if x['pendant_mot'] else ''}")
for x in out["debuts"]: print(f"   DÉBUT {x['morceau']:5s} gel_debut {x['gel_debut']:2d} images à {x['t']:6.2f} (avant « {x['premier_mot']} »){' PENDANT LE MOT' if x['pendant_mot'] else ''}")
for x in out["milieux"]: print(f"   MILIEU {x['t0']:6.2f}-{x['t1']:6.2f} ({x['t1'] - x['t0']:.2f} s) dx {x['dx_moy']:+.2f} « {x['mots']} »")
