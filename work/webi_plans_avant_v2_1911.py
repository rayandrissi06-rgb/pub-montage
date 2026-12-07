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


if __name__ == "__main__":
    A = sys.argv[1]
    sys.path.insert(0, A); import importlib.util
    spec = importlib.util.spec_from_file_location("p", f"{A}/plans.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
