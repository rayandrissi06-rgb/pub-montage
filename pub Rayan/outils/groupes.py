#!/usr/bin/env python3
"""Morceaux d'origine et coupes internes (Signé 15-17, 07/11 : petits blancs resserrés par serrer_blancs.py -> retoucher.py coupe un
   morceau en S7, S7', S7''…). Les plans.py / plan.py comptent les morceaux d'ORIGINE (bornes()), et decouper() redécoupe les plans aux
   coupes internes : face caméra -> cadre alterné (on cache la coupe par un léger zoom) ; plan d'écran pris dans le morceau lui-même
   (Rayan lit la liste filmée : même rush, même instant) -> chaque bout repart de son propre instant du rush, un bout sur deux zoomé."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
import paths as P


def base(s): return s["id"].rstrip("'")


def coupes(e):
    b = [0]
    for s in e["segments"]: b.append(b[-1] + s["frames"])
    return b


def bornes(e):
    """bornes (images) des morceaux d'origine : S7, S7', S7''… = un seul morceau"""
    b = [0]; k = None
    for s in e["segments"]:
        if base(s) == k: b[-1] += s["frames"]
        else: b.append(b[-1] + s["frames"]); k = base(s)
    return b


def decouper(SH, e, zoom_cam=0.07, zoom_ecran=1.08):
    C = coupes(e); S = e["segments"]
    internes = [C[i] for i in range(1, len(S)) if base(S[i]) == base(S[i - 1])]
    out = []
    for typ, f0, f1, z in SH:
        cuts = [x for x in internes if f0 < x < f1]
        if not cuts: out.append((typ, f0, f1, z)); continue
        bords = [f0] + cuts + [f1]
        if typ == "cam":
            for n, (a, b) in enumerate(zip(bords, bords[1:])):
                out.append(("cam", a, b, z if n % 2 == 0 else round(z + zoom_cam if z < 0.8 else z - zoom_cam, 3)))
            continue
        i0 = next(i for i in range(len(S)) if C[i] <= f0 < C[i + 1])
        if S[i0].get("src") != z.get("src"):          # plan de coupe indépendant de la voix : on ne le coupe pas
            out.append((typ, f0, f1, z)); continue
        W, H = P.dims(z["src"]); x0, y0, w0, h0 = z.get("broll_crop") or [0, 0, W, H]
        for n, (a, b) in enumerate(zip(bords, bords[1:])):
            i = next(i for i in range(len(S)) if C[i] <= a < C[i + 1])
            d = dict(z, **{"in": round(S[i]["in"] + (a - C[i]) / 30, 4)})
            if n % 2:
                w = round(w0 / zoom_ecran) // 2 * 2; h = round(h0 / zoom_ecran) // 2 * 2
                d["broll_crop"] = [x0 + (w0 - w) // 2, y0 + (h0 - h) // 2, w, h]
            out.append(("broll", a, b, d))
    return out
