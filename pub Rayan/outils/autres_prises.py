#!/usr/bin/env python3
"""AUTRES PRISES d'une phrase, classées par REGARD (19/11, Signé : « mets les moments où il ne guette pas sur le côté ») — pour chaque
   morceau d'une pub (prises.py : rush, début, fin, texte), cherche dans la transcription mot à mot du rush (work/derush/NNNN_mots.txt)
   toutes les fenêtres qui disent la même phrase (ressemblance des mots ≥ 0,75), puis mesure le regard sur chaque fenêtre
   (work/outils/regard/rush_NNNN.json, MediaPipe 10 i/s ; seuils par rush = regard habituel + 0,15). La prise utilisée est marquée *.
   usage : autres_prises.py <pub> [--morceaux S4,S8] [--seuil-ressemblance 0.75]"""
import difflib, json, os, re, statistics, sys, unicodedata
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A = sys.argv[1].rstrip("/"); args = sys.argv[2:]
ONLY = set(args[args.index("--morceaux") + 1].split(",")) if "--morceaux" in args else None
SIM = float(args[args.index("--seuil-ressemblance") + 1]) if "--seuil-ressemblance" in args else 0.75
norm = lambda w: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", w.lower()).encode("ascii", "ignore").decode())

def mots_rush(n):
    W = []
    for line in open(f"{ROOT}/work/derush/{n}_mots.txt"):
        if "@" not in line: continue
        for tok in line.split():
            if "@" in tok:
                w, t = tok.rsplit("@", 1)
                try: W.append((norm(w), float(t), w))
                except ValueError: pass
    return [x for x in W if x[0]]

_cache = {}
def regard(n):
    if n not in _cache:
        p = f"{ROOT}/work/outils/regard/rush_{n}.json"
        R = [r for r in json.load(open(p)) if "droite" in r] if os.path.exists(p) else []
        med = {k: statistics.median(r[k] for r in R) for k in ("droite", "gauche", "bas")} if R else {}
        _cache[n] = (R, med)
    return _cache[n]

def score(n, t0, t1):
    R, med = regard(n)
    if not R: return None
    SD, SG, SB = max(0.28, med["droite"] + 0.15), max(0.28, med["gauche"] + 0.15), max(0.40, med["bas"] + 0.25)
    rs = [r for r in R if t0 <= r["t"] <= t1]
    if not rs: return None
    off = [r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45) for r in rs]
    run = best = 0
    for x in off:
        run = run + 1 if x else 0; best = max(best, run)
    return sum(off) / len(off), best / 10

# prises.py : lignes ("NNNN", début, fin, "texte"…)
P = []
for m in re.finditer(r'\(\s*"(\d{4})",\s*([\d.]+),\s*([\d.]+),\s*"((?:[^"\\]|\\.)*)"', open(f"{A}/prises.py").read()):
    P.append((m.group(1), float(m.group(2)), float(m.group(3)), m.group(4)))
e = json.load(open(f"{A}/edl.json"))
ids = {}
for s in e["segments"]:
    n = os.path.basename(s["src"]).split("_")[-2]
    for k, (pn, a, b, txt) in enumerate(P):
        if pn == n and a - 1.5 <= s["in"] <= b: ids.setdefault(k, s["id"])
for k, (n, a, b, txt) in enumerate(P):
    sid = ids.get(k, f"P{k + 1}")
    if ONLY and sid not in ONLY: continue
    cible = [norm(w) for w in txt.split() if norm(w)]
    W = mots_rush(n); L = len(cible); cands = []
    for i in range(len(W)):
        if W[i][0] != cible[0] and difflib.SequenceMatcher(None, W[i][0], cible[0]).ratio() < 0.8: continue
        for L2 in range(max(1, L - 3), L + 4):
            seg = W[i:i + L2]
            if len(seg) < L2: break
            r = difflib.SequenceMatcher(None, [x[0] for x in seg], cible).ratio()
            if r >= SIM: cands.append((r, seg[0][1], seg[-1][1] + 0.5, " ".join(x[2] for x in seg)))
    # une fenêtre par départ (la plus ressemblante), pas de doublons qui se chevauchent
    cands.sort(key=lambda c: (-c[0], c[1])); keep = []
    for c in cands:
        if all(abs(c[1] - k2[1]) > 1.0 for k2 in keep): keep.append(c)
    keep.sort(key=lambda c: c[1])
    print(f"== {sid} « {txt[:80]} » (prise utilisée : {n} {a:.2f}-{b:.2f})")
    for r, t0, t1, said in keep:
        sc = score(n, t0, t1); used = "*" if abs(t0 - a) < 1.2 else " "
        g = f"hors caméra {int(sc[0] * 100):3d} %, plus longue {sc[1]:.1f} s" if sc else "regard non mesuré"
        print(f"   {used} {n} {t0:7.2f}-{t1:7.2f}  ressemblance {r:.2f}  {g}  « {said[:90]} »")
