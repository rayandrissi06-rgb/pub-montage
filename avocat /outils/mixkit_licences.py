#!/usr/bin/env python3
"""Licence de chaque plan d'une page de liste Mixkit, lue dans ses données structurées (JSON-LD : « copyrightNotice » = « Mixkit
   Restricted License » ou licence libre) -> <sortie>.tsv (id, licence, nom). Repérage seulement : le téléchargement
   (kit_motion/outils/mixkit.py prendre) revérifie sur la page du plan.
   usage (racine) : work/.venv/bin/python "avocat /outils/mixkit_licences.py" <sortie> tag1 tag2 …"""
import json, re, sys, time, urllib.request
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"}
out, tags = sys.argv[1], sys.argv[2:]
res = {}
for t in tags:
    for url in (f"https://mixkit.co/free-stock-video/{t}/", f"https://mixkit.co/free-stock-video/{t}/?page=2", f"https://mixkit.co/free-stock-video/{t}/?page=3"):
        time.sleep(2.0)
        try: h = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode("utf-8", "ignore")
        except Exception: continue
        for m in re.finditer(r'"@id":"https://mixkit\.co/free-stock-video/[a-z0-9-]+-(\d+)/#video","name":"([^"]*)","copyrightNotice":"([^"]*)"', h):
            res[m.group(1)] = (m.group(3), m.group(2), t)
    print(t, len(res), flush=True)
open(out, "w").write("\n".join(f"{i}\t{'FREE' if 'Restricted' not in l else 'restr'}\t{n}\t{t}" for i, (l, n, t) in res.items()) + "\n")
print(sum(1 for v in res.values() if "Restricted" not in v[0]), "libres sur", len(res))
