"""Vidéo 14 — replace les mots (words.json) après une retouche des coupes, SANS retranscrire : chaque mot garde son instant dans le
   RUSH et se replace dans chaque nouveau morceau qui couvre cet instant (un passage utilisé deux fois, ex. l'accroche, reçoit ses
   mots deux fois ; les mots d'un ancien morceau à la même coupe passent en premier). Un morceau dont aucun mot n'est connu est signalé : relancer alors mots.py.
   usage (racine) : work/.venv/bin/python webserve/videos/v14_vlog_ryan/remap_mots.py <ancien edl.json> <anciens words.json>"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
old_e, old_w = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); e = json.load(open(f"{VID}/edl.json"))
def spans(ed):
    f = 0; out = []
    for s in ed["segments"]: out.append((f / 30, (f + s["frames"]) / 30, s["in"], s["src"], s["text"])); f += s["frames"]
    return out
OS, NS = spans(old_e), spans(e)
rush = []                                            # (instant de début dans le rush, durée, texte, source)
for w in old_w:
    sp = next((x for x in OS if x[0] - 1e-6 <= w["s"] < x[1]), None)
    if sp: rush.append((sp[2] + w["s"] - sp[0], w["e"] - w["s"], w["w"], sp[3], sp[2]))     # … + début de l'ancien morceau
out = []
for m0, m1, a, src, text in NS:
    b = a + (m1 - m0)
    # priorité aux mots d'un ancien morceau qui commence au même endroit (même coupe) ; sinon tout ancien morceau qui couvre l'instant
    # (sans ça, deux anciens morceaux sur le même passage — l'accroche v1 et « total… 13 000 » — doublaient les mots)
    same = [r for r in rush if r[3] == src and abs(r[4] - a) < 0.005]
    pool = same if same else [r for r in rush if r[3] == src]
    ws = sorted({(t, d, x) for t, d, x, s_, i_ in pool if a - 0.03 <= t < b - 0.03})
    if not ws: print(f"  ATTENTION aucun mot connu pour « {text[:50]} » -> relancer mots.py"); continue
    ded = []
    for t, d, x in ws:                               # même mot à moins de 0,05 s : un seul (deux anciens morceaux à la même coupe)
        if not any(x == x2 and abs(t - t2) < 0.05 for t2, d2, x2 in ded): ded.append((t, d, x))
    for t, d, x in ded: out.append(dict(w=x, s=round(max(m0 + t - a, m0 + 0.02), 3), e=round(min(m0 + t - a + d, m1 - 0.01), 3)))
for i in range(1, len(out)):
    if out[i]["s"] <= out[i - 1]["s"]: out[i]["s"] = round(out[i - 1]["s"] + 0.04, 3)
json.dump(out, open(f"{VID}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"{len(out)} mots replacés ; début : " + " ".join(f"{w['w']}@{w['s']:.2f}" for w in out[:16]))
