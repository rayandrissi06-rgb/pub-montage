#!/usr/bin/env python3
"""Détail des REGARDS HORS CAMÉRA visibles d'une pub (regard_mp.json, 10 i/s, seuils par pub comme regard_phrases.py) : chaque suite
   ≥ 0,2 s (trous d'une image comblés), avec les mots dits pendant, et si elle tombe dans un SILENCE (aucun mot) -> retirable avec la
   pause, sinon EN PAROLE -> à cacher. Ignore ce qui est sous une carte plein écran.
   usage : regards_detail.py <pub> [--min 0.2]"""
import json, re, statistics, sys
A = sys.argv[1].rstrip("/"); MIN = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 0.2
R = [r for r in json.load(open(f"{A}/regard_mp.json"))]
W = json.load(open(f"{A}/words.json")); W = W["words"] if isinstance(W, dict) else W
e = json.load(open(f"{A}/edl.json")); B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
C = [(c0[k], c1[k]) for k in c0 if k in c1]
ok = [r for r in R if "droite" in r]
med = {k: statistics.median(r[k] for r in ok) for k in ("droite", "gauche", "bas")}
# 19/11 v3 : regard habituel + 0,15 (les captures de l'utilisateur : 0,31-0,74) ; une image seule compte si elle est franche (+0,10) ;
# en dessous, ce sont les petits mouvements d'yeux normaux quand on parle (les couvrir floutait 43 % de la face caméra de la 22)
SD, SG, SB = max(0.28, med["droite"] + 0.15), max(0.28, med["gauche"] + 0.15), max(0.40, med["bas"] + 0.25)
# plus strict AUX COUPES (±0,5 s) et APRÈS LE DERNIER MOT (tenue finale) : c'est là que l'utilisateur voit « cette image à chaque fois »
SD2, SG2, SB2 = med["droite"] + 0.08, med["gauche"] + 0.08, med["bas"] + 0.15
coupes = [b / 30 for b in B[1:-1]]; fin_parole = W[-1]["e"] if W else 1e9
def bord(t): return any(abs(t - c) <= 0.35 for c in coupes) or t >= fin_parole - 0.1
def hors(r):
    if "droite" not in r: return False
    if bord(r["t"]): return r["droite"] >= SD2 or r["gauche"] >= SG2 or (r["bas"] >= SB2 and r["blink"] < 0.45)
    return r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45)
fl = [hors(r) for r in R]
for k in range(1, len(fl) - 1):                      # une image isolée entre deux images hors caméra : comblée
    if not fl[k] and fl[k - 1] and fl[k + 1]: fl[k] = True
runs = []; k = 0
while k < len(fl):
    if fl[k]:
        j = k
        while j + 1 < len(fl) and fl[j + 1]: j += 1
        runs.append((R[k]["t"], R[j]["t"] + 0.1)); k = j + 1
    else: k += 1
out = []
for t0, t1 in runs:
    fort = max(max(r["droite"] - SD, r["gauche"] - SG) for r in R if t0 <= r["t"] < t1 and "droite" in r)
    if t1 - t0 < MIN - 1e-6 and fort < 0.10 and not t0 >= fin_parole - 0.1: continue   # une image seule : seulement si le regard est franc (même aux coupes)
    if any(c0_ - 0.05 <= t0 and t1 <= c1_ + 0.05 for c0_, c1_ in C): continue
    ws = [w for w in W if w["e"] > t0 + 0.03 and w["s"] < t1 - 0.03]
    seg = max(j for j in range(len(B) - 1) if B[j] / 30 <= t0)
    _r = [r for r in R if t0 <= r["t"] < t1 and "droite" in r]
    sens = "droite" if statistics.mean(r["droite"] for r in _r) >= SD2 else ("gauche" if statistics.mean(r["gauche"] for r in _r) >= SG2 else "bas")
    out.append(dict(t0=round(t0, 2), t1=round(t1, 2), morceau=e["segments"][seg]["id"], sens=sens, silence=not ws,
                    mots=" ".join(w["w"] for w in ws), i0=W.index(ws[0]) if ws else None, i1=W.index(ws[-1]) if ws else None))
json.dump(out, open(f"{A}/regards_detail.json", "w"), ensure_ascii=False, indent=1)
print(f"== {A} : {len(out)} regards hors caméra visibles ≥ {MIN} s (seuils {SD:.2f}/{SG:.2f}/{SB:.2f})")
for o in out:
    print(f"  {o['t0']:6.2f}-{o['t1']:6.2f} ({o['t1'] - o['t0']:.1f} s) {o['morceau']:5s} {o['sens']:6s} "
          f"{'SILENCE' if o['silence'] else 'parole '} mots {o['i0']}-{o['i1']} « {o['mots']} »")
