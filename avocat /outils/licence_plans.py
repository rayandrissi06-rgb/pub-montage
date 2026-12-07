#!/usr/bin/env python3
"""Licence de plans Mixkit précis, lue sur la page de chaque plan (data-license, comme kit_motion/outils/mixkit.py) -> FREE / restr.
   usage (racine) : work/.venv/bin/python "avocat /outils/licence_plans.py" <liste id\\tdurée\\tslug> <sortie.tsv> id1 id2 …"""
import importlib.util, sys
spec = importlib.util.spec_from_file_location("mk", "client Rayan/kit_motion/outils/mixkit.py")
src = open("client Rayan/kit_motion/outils/mixkit.py").read().split('if sys.argv[1] == "chercher":')[0]
ns = {}; exec(src, ns)
liste, out, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
slug = {l.split("\t")[0]: l.split("\t")[2] for l in open(liste).read().splitlines() if l.count("\t") >= 2}
rows = []
for i in ids:
    if i not in slug: rows.append(f"{i}\t?\tinconnu"); continue
    try: p = ns["page"](slug[i]); rows.append(f"{i}\t{'FREE' if p['free'] else 'restr'}\t{slug[i]}")
    except Exception as e: rows.append(f"{i}\t?\t{slug[i]} ({e})")
    print(rows[-1], flush=True)
open(out, "w").write("\n".join(rows) + "\n")
