#!/usr/bin/env python3
"""Plans (cadres) des pubs WEBINAIRE (18/11), posés APRÈS le resserrage et les fins de mots : un plan par morceau, plus un changement de
   cadre au début des phrases listées (ZOOM = [(indice du 1er mot, zoom), …] dans <pub>/plans.py). Un plan ne chevauche jamais une
   coupe ; deux plans de suite au même zoom sont alternés (±0,07) pour cacher le raccord.
   Villa de nuit (0033-0035, caméra fixe, visage à ~52 % de la hauteur du rush) : zoom 0,8 = yeux vers 34 % et place libre au-dessus
   de la tête (bandeaux, pastilles) ; 0,9-1,12 = yeux à 31,5 % (bake_video FACE_Y) ; jamais < 0,9 sous un écran partagé (le visage
   y descend de 500 px)."""
import json, sys


def poser(A, ZOOM, gel=None):
    e = json.load(open(f"{A}/edl.json")); W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
    B = [0]
    for s in e["segments"]: B.append(B[-1] + s["frames"])
    keys = sorted(ZOOM)
    brk = set(B)
    for i, z in keys:
        f = round(W[i]["s"] * 30) - 2
        if all(abs(f - b) > 8 for b in B) and 0 < f < B[-1]: brk.add(f)
    brk = sorted(brk)
    def zoom_at(f):
        z = keys[0][1]
        for i, zz in keys:
            if round(W[i]["s"] * 30) - 3 <= f: z = zz
        return z
    SH = []
    for a, b in zip(brk, brk[1:]):
        if b - a < 1: continue
        z = zoom_at(a)
        if SH and abs(SH[-1][2] - z) < 0.03: z = round(z + 0.07 if z < 1.0 else z - 0.07, 3)
        SH.append((a, b, z))
    for a, b, z in SH:
        assert not any(a < x < b for x in B), f"le plan {a}-{b} chevauche une coupe"
    e["shots"] = [dict(type="cam", f=[a, b], zoom=z) for a, b, z in SH]
    if e.get("gel_fin"): e["shots"][-1]["gel"] = e["gel_fin"]
    e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap"); e["timemap"] = [[0.0, B[-1] / 30, 0.0]]
    e["cut_eps"] = 0.004
    json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
    print(len(SH), "plans ; durée", B[-1] / 30)


def _zones(A):
    """cartes plein écran et écrans partagés lus dans la composition existante (index.html) : (cartes, partages) en secondes"""
    import os, re
    h = open(f"{A}/index.html").read() if os.path.exists(f"{A}/index.html") else ""
    c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
    c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
    s0 = [float(m.group(1)) + 0.08 for m in re.finditer(r'tl\.fromTo\("#cam",\{y:0\},\{y:\d+[^;]*?,([\d.]+)\);', h)]
    s1 = [float(m.group(1)) + 0.34 for m in re.finditer(r'tl\.to\("#cam",\{y:0,[^;]*?,([\d.]+)\);', h)]
    return [(c0[k], c1[k]) for k in c0 if k in c1], list(zip(s0, s1))


def poser2(A, ZOOM, lo, hi, face_y, room=(), lo_split=None, hi_split=None, lmax=3.0, figer=False):
    """Plans v2 (19/11, « rends le tout plus dynamique, y a plein de mauvais cuts ») :
       - deux cadres seulement, LARGE (lo) et SERRÉ (hi, ×1,25 au moins) : à CHAQUE coupe visible on passe de l'un à l'autre
         (deux prises au même cadre = la tête saute : c'était le mauvais cut) ; choix optimal sur toute la pub (Viterbi) ;
       - plan LARGE imposé pendant un élément posé au-dessus de la tête (room = [(1er mot, dernier mot)], jusqu'à la fin de son morceau) ;
       - sous un écran partagé : lo_split / hi_split (jamais trop petit, le visage y descend de 500 px) ; sous une carte : sans importance ;
       - un plan visible de plus de lmax s est recoupé au plus grand creux de parole (changement de cadre dans la même prise) ;
       - edl["face_y"] : hauteur du visage FIXE (bake_video) -> d'un cadre à l'autre la tête grossit sans monter ni descendre.
       Les débuts de phrase de ZOOM restent des coupes possibles (leur valeur de zoom n'est plus utilisée)."""
    e = json.load(open(f"{A}/edl.json")); W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
    B = [0]
    for s in e["segments"]: B.append(B[-1] + s["frames"])
    cartes, partages = _zones(A)
    lo_split = lo_split or lo; hi_split = hi_split or hi
    sous = lambda a, b, Z: any(z0 - 0.05 <= (a + b) / 60 <= z1 + 0.05 for z0, z1 in Z)
    brk = set(B)
    for i, _z in ZOOM:
        f = round(W[i]["s"] * 30) - 2
        if all(abs(f - b) > 8 for b in B) and 0 < f < B[-1]: brk.add(f)
    def fin_morceau(t):
        f = round(t * 30)
        return next((b for b in B if b > f), B[-1]) / 30
    # (i0, i1[, "t"]) : "t" = jusqu'au mot i1 (+0,35 s), sinon fin de son morceau ; début 0,05 s avant le 1er mot
    R = [(W[r[0]]["s"] - 0.05, W[r[1]]["s"] + 0.35 if len(r) > 2 and r[2] == "t" else fin_morceau(W[r[1]]["s"])) for r in room]
    for r0, r1 in R:                                   # un passage « large imposé » = un plan à lui : les plans voisins restent libres
        for x in (round(r0 * 30) - 1, round(r1 * 30)):
            if 0 < x < B[-1] and all(abs(x - b) > 20 for b in brk) and not sous(x, x, cartes): brk.add(x)
    while True:                                        # plans visibles trop longs -> recoupe au plus grand creux de parole
        brk = sorted(brk); ajout = False
        for a, b in zip(brk, brk[1:]):
            if (b - a) / 30 <= lmax or sous(a, b, cartes): continue
            cand = [(W[k]["s"] - W[k - 1]["e"], k) for k in range(1, len(W)) if a / 30 + 1.0 < W[k]["s"] < b / 30 - 1.0]
            if not cand: continue
            f = round(W[max(cand)[1]]["s"] * 30) - 2
            if all(abs(f - x) > 8 for x in brk): brk.append(f); ajout = True
        if not ajout: break
    brk = sorted(set(brk))
    SH = [(a, b) for a, b in zip(brk, brk[1:]) if b > a]
    force = [any(min(b / 30, r1) - max(a / 30, r0) > 0.1 for r0, r1 in R) for a, b in SH]
    cache = [sous(a, b, cartes) for a, b in SH]
    prise = [a in B for a, b in SH]                    # la coupe d'entrée de ce plan est un raccord de prise
    INF = 10 ** 6; cost = {"L": 0, "H": 0 if not force[0] else INF}; back = []
    for k in range(1, len(SH)):
        nc, bk = {}, {}
        for lv in "LH":
            if lv == "H" and force[k]: nc[lv] = INF; bk[lv] = "L"; continue
            best = None
            for pv in "LH":
                pen = 0 if (cache[k] or cache[k - 1] or pv != lv) else (10 if prise[k] else 1)
                c = cost[pv] + pen
                if best is None or c < best[0]: best = (c, pv)
            nc[lv], bk[lv] = best
        cost = nc; back.append(bk)
    lv = min(cost, key=cost.get); LV = [lv]
    for bk in reversed(back): lv = bk[lv]; LV.append(lv)
    LV.reverse()
    out = []
    for (a, b), lv, cc, pr in zip(SH, LV, cache, prise):
        if out and out[-1][3] == lv and not pr and not cc:   # même cadre dans la même prise : coupe inutile -> on fusionne
            out[-1] = (out[-1][0], b, out[-1][2], lv); continue
        sp = sous(a, b, partages)
        z = (hi_split if sp else hi) if lv == "H" else (lo_split if sp else lo)
        out.append((a, b, z, lv))
    conflits = [a / 30 for (a, b, z, lv), (pa, pb, pz, plv) in zip(out[1:], out)
                if lv == plv and a in B and not sous(a, b, cartes) and not sous(pa, pb, cartes)]
    for a, b, z, lv in out:
        assert not any(a < x < b for x in B), f"le plan {a}-{b} chevauche une coupe"
    e["shots"] = [dict(type="cam", f=[a, b], zoom=z) for a, b, z, lv in out]
    # 19/11 v3 : PLUS D'IMAGE FIGÉE (« des fois tu figes l'image, il reste carrément figé au moment où il ne regarde pas la caméra ») —
    # les regards hors caméra sont cachés par un voile flou (compose.voiles_auto) ; figer=True garde l'ancien comportement.
    import os
    nfig = 0
    if figer and e.get("gel_fin"): e["shots"][-1]["gel"] = e["gel_fin"]
    if figer and os.path.exists(f"{A}/regards.json"):
        RG = json.load(open(f"{A}/regards.json"))
        cle = lambda s: (os.path.basename(s["src"]), round(s["in"], 3))
        idx = {cle(s): j for j, s in enumerate(e["segments"])}
        for x in RG.get("fins", []):
            j = idx.get((x["src"], round(x["rush_in"], 3)))
            if j is None: continue
            sh = next((s for s in e["shots"] if s["f"][1] == B[j + 1]), None)
            if sh and x["gel"] < sh["f"][1] - sh["f"][0] - 1: sh["gel"] = max(sh.get("gel", 0), x["gel"]); nfig += 1
        for x in RG.get("debuts", []):
            j = idx.get((x["src"], round(x["rush_in"], 3)))
            if j is None: continue
            sh = next((s for s in e["shots"] if s["f"][0] == B[j]), None)
            if sh and x["gel_debut"] + sh.get("gel", 0) < sh["f"][1] - sh["f"][0] - 1: sh["gel_debut"] = x["gel_debut"]; nfig += 1
    e["timemap_resserrage"] = e.get("timemap_resserrage") or e.get("timemap"); e["timemap"] = [[0.0, B[-1] / 30, 0.0]]
    e["cut_eps"] = 0.004; e["face_y"] = face_y
    json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
    longs = [f"{a / 30:.1f}+{(b - a) / 30:.1f}{' (large imposé)' if any(min(b / 30, r1) - max(a / 30, r0) > 0.1 for r0, r1 in R) else ''}"
             for a, b, z, lv in out if (b - a) / 30 > lmax and not sous(a, b, cartes)]
    print(f"{len(out)} plans ; durée {B[-1] / 30:.2f} s ; {len(cartes)} cartes, {len(partages)} écrans partagés ; "
          f"{nfig} bords de prise figés (regards) ; raccords de prise au même cadre : {', '.join(f'{x:.2f}' for x in conflits) or 'aucun'} ; plans visibles > {lmax} s : {longs or 'aucun'}")


if __name__ == "__main__":
    A = sys.argv[1]
    sys.path.insert(0, A); import importlib.util
    spec = importlib.util.spec_from_file_location("p", f"{A}/plans.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
