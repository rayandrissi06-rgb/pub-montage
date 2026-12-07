"""Phrases du montage (d'après words.json) avec début / fin / durée et le morceau du rush où elles commencent — pour choisir des
   phrases ENTIÈRES à retirer (limite de 3 min des réels).   python3 kit_tab/phrases.py videos/v05_…"""
import sys, json, re
V = sys.argv[1].rstrip("/"); W = json.load(open(f"{V}/words.json")); e = json.load(open(f"{V}/edl.json"))
B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"] / 30)
rush = lambda t: next((s["in"] + t - B[i]) for i, s in enumerate(e["segments"]) if B[i] <= t < B[i + 1] or i == len(e["segments"]) - 1)
cur, out = [], []
for w in W:
    cur.append(w)
    if re.search(r"[.?!]$", w["w"]): out.append(cur); cur = []
if cur: out.append(cur)
print(f"{V} : {B[-1]:.1f} s")
for k, p in enumerate(out):
    s, t = p[0]["s"], p[-1]["e"]
    print(f"{k:2d} {s:6.2f}-{t:6.2f} ({t - s:4.1f} s) rush {rush(s):6.2f}-{rush(t):6.2f}  {' '.join(w['w'] for w in p)[:140]}")
