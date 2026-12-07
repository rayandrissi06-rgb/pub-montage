"""Liste les plans de coupe de toutes les vidéos webserve et signale les doublons : même rush, passages à moins de 10 s l'un de l'autre
   (dans une même vidéo ou entre deux vidéos). Lancer depuis la racine : work/.venv/bin/python webserve/kit_ws/doublons_brolls.py"""
import glob, json, os
uses = []
for v in sorted(glob.glob("webserve/videos/v*/edl.json")):
    e = json.load(open(v)); vid = v.split("/")[2][:3]
    for s in e["shots"]:
        if s["type"] == "broll":
            uses.append((str(s["src"]), s["in"], s["in"] + (s["f"][1] - s["f"][0]) / e["fps"], vid))
uses.sort()
n = 0
for k, (src, a, b, vid) in enumerate(uses):
    for src2, a2, b2, vid2 in uses[k + 1:]:
        if src2 == src and a2 < b + 10 and a < b2 + 10:
            print(f"DOUBLON  {src} : {vid} {a:.1f}-{b:.1f} s  et  {vid2} {a2:.1f}-{b2:.1f} s"); n += 1
by = {}
for src, a, b, vid in uses: by.setdefault(src, []).append(f"{vid}@{a:.0f}")
print(f"{len(uses)} plans de coupe, {len(by)} rushes différents, {n} doublon(s)")
for src, l in sorted(by.items(), key=lambda x: -len(x[1])): print(f"  {src:16} {len(l)} : {' '.join(l)}")
