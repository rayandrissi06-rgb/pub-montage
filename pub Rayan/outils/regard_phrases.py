#!/usr/bin/env python3
"""Regards hors caméra PAR PHRASE (morceau) d'une pub, à partir de <pub>/regard_mp.json (work/outils/regard/regard_mp.py, MediaPipe) —
   19/11, Signé. Hors caméra : indice « regarde à droite / à gauche » ≥ 0,28, ou « en bas » ≥ 0,40 hors clignement (étalonné sur les
   captures de l'utilisateur : 0,31-0,74 ; face caméra 0,05-0,18). Images sous une carte plein écran ignorées (invisibles).
   usage : regard_phrases.py <pub> [--seuil 0.28]  -> une ligne par morceau visible : part du temps hors caméra, plus longue suite, mots"""
import json, os, re, sys
A = sys.argv[1].rstrip("/"); S_LAT = float(sys.argv[sys.argv.index("--seuil") + 1]) if "--seuil" in sys.argv else 0.28
R = json.load(open(f"{A}/regard_mp.json")); e = json.load(open(f"{A}/edl.json")); S = e["segments"]; B = [0]
for s in S: B.append(B[-1] + s["frames"])
W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
C = [(c0[k], c1[k]) for k in c0 if k in c1]
import statistics
_ok = [r for r in R if "droite" in r]
MED = {k: statistics.median(r[k] for r in _ok) for k in ("droite", "gauche", "bas")} if _ok else {"droite": 0, "gauche": 0, "bas": 0}
# seuils PAR PUB (19/11 : au bureau de jour, paupières basses -> « en bas » 0,4-0,6 même face caméra) : écart au regard habituel
SD, SG, SB = max(S_LAT, MED["droite"] + 0.15), max(S_LAT, MED["gauche"] + 0.15), max(0.40, MED["bas"] + 0.25)
def hors(r):
    if "droite" not in r: return None
    return r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45)
out = []
for j, s in enumerate(S):
    a, b = B[j] / 30, B[j + 1] / 30
    rs = [r for r in R if a <= r["t"] < b and not any(x0 - 0.05 <= r["t"] <= x1 + 0.05 for x0, x1 in C)]
    if not rs: continue
    fl = [hors(r) for r in rs]; n_off = sum(1 for x in fl if x)
    run = best = 0; t_best = None; t_run = None
    for r, x in zip(rs, fl):
        if x: run += 1; t_run = t_run if run > 1 else r["t"]
        else: run = 0
        if run > best: best, t_best = run, t_run
    ws = " ".join(w["w"] for w in W if a - 0.02 <= (w["s"] + w["e"]) / 2 < b)
    pics = [f"{r['t']:.1f}" for r, x in zip(rs, fl) if x]
    out.append(dict(morceau=s["id"], t0=round(a, 2), t1=round(b, 2), rush=os.path.basename(s["src"])[-10:-6], rush_in=s["in"],
                    part=round(n_off / len(rs), 2), plus_longue=round(best / 10, 1), t_plus_longue=t_best, instants=pics, texte=ws))
json.dump(out, open(f"{A}/regard_phrases.json", "w"), ensure_ascii=False, indent=1)
mauvais = [o for o in out if o["plus_longue"] >= 0.2 or o["part"] >= 0.15]
print(f"== {A} : regard habituel d {MED['droite']:.2f} g {MED['gauche']:.2f} b {MED['bas']:.2f} -> seuils {SD:.2f}/{SG:.2f}/{SB:.2f} ; {len(out)} morceaux visibles, {len(mauvais)} avec un regard hors caméra (≥ 0,2 s d'affilée ou ≥ 15 % du temps)")
for o in out:
    flag = "  <--" if o in mauvais else ""
    print(f"  {o['morceau']:5s} {o['t0']:6.2f}-{o['t1']:6.2f} hors caméra {int(o['part'] * 100):3d} %  plus longue {o['plus_longue']:.1f} s"
          f"{' à ' + format(o['t_plus_longue'], '.1f') if o['t_plus_longue'] else ''}{flag}  « {o['texte'][:70]} »")
