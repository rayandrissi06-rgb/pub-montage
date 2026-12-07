#!/usr/bin/env python3
"""Retouches de la voix montée SANS refaire tout le montage (edl.json déjà resserré, words.json corrigé à la main) :
     --retirer t0 t1    retire [t0, t1[ (secondes du montage) : une reprise, un faux départ ; le morceau est coupé en deux
     --allonger t d     le morceau qui FINIT vers t continue d secondes de plus dans le rush (fin de mot rognée : « process »)
     --avancer t d      le morceau qui COMMENCE vers t démarre d secondes plus tôt dans le rush (début de mot coupé : « La plupart »)
   Tout ce qui suit est décalé : words.json (mots retirés supprimés), timemap, et les numéros de mots des plans de coupe de plan.py
   (BR(i, j, …)). Sauvegarde avant : build/avant_retouche_<n>/. Ensuite : bake_voice.py, plan.py, bake_band.py, reprises.py.
   usage (racine) : work/.venv/bin/python webserve/kit_ws/retoucher.py <dossier vidéo> --retirer 112.62 113.30 --allonger 66.97 0.12 …"""
import json, os, re, shutil, sys
V = sys.argv[1].rstrip("/"); args = sys.argv[2:]
FPS = 30
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json")); plan = open(f"{V}/plan.py").read()
k = 1
while os.path.exists(f"{V}/build/avant_retouche_{k}"): k += 1
bk = f"{V}/build/avant_retouche_{k}"; os.makedirs(bk)
for f in ("edl.json", "words.json", "plan.py"): shutil.copy(f"{V}/{f}", bk)
ops = []
i = 0
while i < len(args):
    ops.append((args[i], float(args[i + 1]), float(args[i + 2]))); i += 3
idx = list(range(len(W)))                                  # idx[n] = position actuelle du mot d'origine n (None = retiré)
done = []                                                  # (instant, décalage, mots retirés) pour situer chaque coupe dans le nouveau montage


def bounds():
    B = [0]
    for s in e["segments"]: B.append(B[-1] + s["frames"])
    return B


def shift_after(tf, dt, inclusive=True, by_mid=False):
    """décale de dt les mots qui commencent à partir de tf (secondes) — ou dont le MILIEU est après tf (by_mid : même critère que
       le retrait, sinon un mot à cheval sur la borne n'était ni retiré ni décalé) — et la timemap"""
    for w in W:
        if by_mid and (w["s"] + w["e"]) / 2 >= tf - 1e-3 or not by_mid and ((w["s"] >= tf - 1e-3) if inclusive else (w["s"] > tf + 1e-3)):
            w["s"] = round(w["s"] + dt, 3); w["e"] = round(w["e"] + dt, 3)
    if "timemap" in e: e["timemap"] = [[a, b, round(c + dt, 4) if c >= tf - 1e-3 else c] for a, b, c in e["timemap"]]


# on applique de la fin vers le début : les instants donnés restent valables
for op, a, b in sorted(ops, key=lambda o: -o[1]):
    B = bounds()
    if op == "--retirer":
        r0, r1 = round(a * FPS), round(b * FPS); segs = []
        for s, b0, b1 in zip(e["segments"], B, B[1:]):
            if b1 <= r0 or b0 >= r1: segs.append(s); continue
            if b0 < r0: segs.append(dict(s, frames=r0 - b0))
            if b1 > r1: segs.append(dict(s, id=s["id"] + "'", **{"in": round(s["in"] + (r1 - b0) / FPS, 4)}, frames=b1 - r1))
        e["segments"] = segs
        t0, t1 = r0 / FPS, r1 / FPS
        gone = [n for n, w in enumerate(W) if t0 - 1e-3 <= (w["s"] + w["e"]) / 2 < t1]
        print(f"retiré {t0:.3f}-{t1:.3f} s ({(r1 - r0) / FPS:.2f} s) : « {' '.join(W[n]['w'] for n in gone)} »")
        keep = [n for n in range(len(W)) if n not in gone]
        # numérotation : un mot retiré renvoie au mot suivant gardé
        new_pos = {}; p = 0
        for n in range(len(W)):
            new_pos[n] = p
            if n not in gone: p += 1
        idx = [None if n is None else new_pos[n] for n in idx]
        done.append((t0, -(t1 - t0), [W[n]["w"] for n in gone]))
        W = [W[n] for n in keep]
        shift_after(t1, -(t1 - t0), by_mid=True)
        for w in W:                                        # un mot gardé qui commençait dans la partie retirée : début à la coupe
            if t0 - 1e-3 <= w["s"] < t0 + 0.02 and w["e"] > t0: pass
    elif op in ("--allonger", "--avancer"):
        tf = round(a * FPS); df = round(b * FPS)
        if op == "--allonger":
            j = min(range(1, len(B)), key=lambda j: abs(B[j] - tf))
            assert abs(B[j] - tf) <= 4, f"aucun morceau ne finit vers {a} s"
            e["segments"][j - 1]["frames"] += df
            last = max((w for w in W if w["s"] < B[j] / FPS - 0.02), key=lambda w: w["s"])
            shift_after(B[j] / FPS - 0.02, df / FPS); last["e"] = round(last["e"] + df / FPS, 3)
            done.append((B[j] / FPS, df / FPS, []))
            print(f"allongé le morceau {e['segments'][j - 1]['id']} de {df / FPS:.2f} s (fin de « {last['w']} »)")
        else:
            j = min(range(len(B) - 1), key=lambda j: abs(B[j] - tf))
            assert abs(B[j] - tf) <= 4, f"aucun morceau ne commence vers {a} s"
            s = e["segments"][j]; s["in"] = round(s["in"] - df / FPS, 4); s["frames"] += df
            shift_after(B[j] / FPS - 0.02, df / FPS)
            first = min((w for w in W if w["s"] >= B[j] / FPS + df / FPS - 0.03), key=lambda w: w["s"])
            first["s"] = round(first["s"] - min(df / FPS, 0.15), 3)
            done.append((B[j] / FPS, df / FPS, []))
            print(f"avancé le début du morceau {s['id']} de {df / FPS:.2f} s (début de « {first['w']} »)")

# plan.py : BR(i, j, …) -> nouveaux numéros
def remap(m):
    a_, b_ = int(m.group(1)), int(m.group(2))
    na = idx[a_] if a_ < len(idx) else a_; nb = idx[b_] if b_ < len(idx) else b_
    return f"BR({na}, {nb},"
plan2 = re.sub(r"BR\((\d+), (\d+),", remap, plan)
if plan2 != plan: print("plan.py : numéros de mots des plans de coupe recalés")
open(f"{V}/plan.py", "w").write(plan2)
# où tombe chaque coupe dans le NOUVEAU montage (pour recaler_mots.py : les mots retirés sont souvent redits juste après)
for t, d, gone_w in done:
    if gone_w is not None and d < 0:
        pos = round(t + sum(d2 for t2, d2, _ in done if t2 < t - 1e-6), 3)
        e.setdefault("retouches", []).append({"coupe": pos, "mots_retires": gone_w, "recale": False})
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=1)
B = bounds(); print(f"durée {B[-1] / FPS:.2f} s, {len(e['segments'])} morceaux, {len(W)} mots ; sauvegarde : {bk}")
