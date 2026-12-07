#!/usr/bin/env python3
"""Resserre les blancs entre les phrases d'une pub montée (retour de l'utilisateur, 2026-10-13 : « des fois il y a un blanc à la fin
   des phrases, ça coupe le dynamisme ; fais un entre-deux »).
   usage: tighten.py ads/adNN          (une seule fois par pub ; sauvegarde edl_avant_resserrage.json et words_avant_resserrage.json)
   - à chaque raccord : 0,07 s avant le début de la parole, 0,11 s après sa fin (≈ 0,2 s de souffle entre deux phrases) ;
     la dernière prise garde 0,45 s après le dernier mot ;
   - à l'intérieur d'une prise : une pause de plus de 0,40 s est ramenée à ~0,24 s (le plan est alors coupé avec un léger zoom) ;
   - les mots (words.json) et les plans (edl.json) sont recalés ; edl["timemap"] permet à plan.py de garder ses numéros d'image
     d'avant (f2t() les convertit), donc plan.py n'a pas à être réécrit. Ensuite : bake_voice, bake_video, plan.py, audit."""
import sys, json, shutil
sys.path.insert(0, "work")
from vad import load, blocks
import paths as P

import os
LEAD, TAIL, END_TAIL = 0.07, 0.11, float(os.environ.get("KIT_END_TAIL", 0.45))   # KIT_END_TAIL : fin plus longue si le sujet tient la pose
MAXP, KEEP_AFTER, KEEP_BEFORE = 0.40, 0.13, 0.11
FPS = 30


def mapper(pieces, total):
    """-> fonction temps d'avant -> temps d'après (calé sur l'image), identique à compose.f2t"""
    def m(t):
        for o0, o1, n0 in pieces:
            if t < o0 - 1e-6: return round(n0 * FPS) / FPS
            if t <= o1 + 1e-6: return round((n0 + t - o0) * FPS) / FPS
        return total
    return m


ad = sys.argv[1].rstrip("/")
e = json.load(open(f"{ad}/edl.json"))
if "timemap" in e: sys.exit(f"{ad} est déjà resserrée (repartir de edl_avant_resserrage.json si besoin)")
w = json.load(open(f"{ad}/words.json"))
shutil.copyfile(f"{ad}/edl.json", f"{ad}/edl_avant_resserrage.json"); shutil.copyfile(f"{ad}/words.json", f"{ad}/words_avant_resserrage.json")

cache = {}; segs = []; pieces = []; old0 = 0.0; nf = 0; n = len(e["segments"]); report = []
for k, s in enumerate(e["segments"]):
    src = s.get("src", e.get("source")); rush = P.rush_num(src)
    if rush not in cache: cache[rush] = load(P.audio(rush))
    x, sr = cache[rush]; a = s["in"]; b = a + s["frames"] / FPS
    bl, _ = blocks(x, sr, a, b)
    if not bl or s.get("reel"): keep = [(a, b)]      # vidéo « réagie » (webserve) : jamais resserrée, sinon sauts d'image dans le reel
    else:
        st = max(a, bl[0][0] - LEAD); en = min(b, bl[-1][1] + (END_TAIL if k == n - 1 else TAIL))
        keep = []; c0 = st
        for (p0, p1, _), (q0, q1, _) in zip(bl, bl[1:]):
            if q0 - p1 > MAXP:
                keep.append((c0, p1 + KEEP_AFTER)); c0 = q0 - KEEP_BEFORE
                report.append(f"  pause de {q0 - p1:.2f} s dans la prise {s['id']} ({rush} {p1:.2f}) ramenée à {KEEP_AFTER + KEEP_BEFORE:.2f} s")
        keep.append((c0, en))
        cut = (st - a) + (b - en)
        if cut > 0.03: report.append(f"  {s['id']} ({rush}) : {cut:.2f} s de blanc retirées aux bords")
    for i0, i1 in keep:
        fr = round((i1 - i0) * FPS)
        if fr <= 0: continue
        seg = dict(s); seg.update({"id": f"S{len(segs) + 1}", "in": round(i0, 3), "frames": fr})
        segs.append(seg); pieces.append((round(old0 + i0 - a, 4), round(old0 + i0 - a + fr / FPS, 4), round(nf / FPS, 4))); nf += fr
    old0 += s["frames"] / FPS

total = nf / FPS; m = mapper(pieces, total)
# mots : recalés ; un mot qui tomberait dans un blanc retiré = problème (on aurait coupé de la parole)
lost = []
for q in w:
    inside = any(o0 - 0.04 <= q["s"] <= o1 + 0.04 for o0, o1, _ in pieces)
    if not inside:      # Whisper place parfois le début d'un mot 0,1-0,4 s trop tôt, dans la pause : on le recale sur la reprise réelle
        nxt = min((o0 for o0, o1, _ in pieces if 0 < o0 - q["s"] <= 0.5), default=None)   # 0,5 (était 0,4) : webserve v22, « tu » placé 0,42 s trop tôt
        if nxt is not None: q["s"] = round(nxt, 3); q["e"] = max(q["e"], q["s"] + 0.05); inside = True
    if not inside: lost.append(q["w"])
    q["s"], q["e"] = round(m(q["s"]), 3), round(max(m(q["e"]), m(q["s"]) + 0.02), 3)
if lost: sys.exit(f"ARRÊT : des mots tomberaient dans un blanc retiré ({lost}) — rien n'a été écrit")

# plans : recalés, puis coupés à chaque nouveau raccord qui tombe au milieu d'un plan face caméra (léger changement de zoom)
bounds = []; f = 0
for s in segs: f += s["frames"]; bounds.append(f)
shots = []
for sh in e["shots"]:
    a2, b2 = round(m(sh["f"][0] / FPS) * FPS), round(m(sh["f"][1] / FPS) * FPS)
    if sh is e["shots"][-1]: b2 = nf
    if b2 <= a2: continue
    sh = {kk: vv for kk, vv in sh.items() if kk != "crop"}; sh["f"] = [a2, b2]
    if sh["type"] != "cam": shots.append(sh); continue
    cuts = [x for x in bounds[:-1] if a2 < x < b2]; start = a2; z = sh["zoom"]; alt = False
    for x in cuts + [b2]:
        part = dict(sh); part["f"] = [start, x]
        if alt: part["zoom"] = 1.0 if z == "wide" else (round(z * 1.12, 2) if z * 1.12 <= 1.45 else round(z / 1.12, 2))
        shots.append(part); start = x; alt = not alt
e["segments"] = segs; e["shots"] = shots
e["timemap"] = [list(p) for p in pieces]
e["timemap_note"] = "kit/tighten.py : [début avant, fin avant, début après] de chaque morceau gardé ; f2t() de plan.py s'en sert"
json.dump(e, open(f"{ad}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(w, open(f"{ad}/words.json", "w"), ensure_ascii=False, indent=1)
old_total = sum(s["frames"] for s in json.load(open(f"{ad}/edl_avant_resserrage.json"))["segments"]) / FPS
print(f"{ad} : {old_total:.2f} s -> {total:.2f} s ({old_total - total:.2f} s de blanc en moins, {len(segs)} morceaux)")
for r in report: print(r)
