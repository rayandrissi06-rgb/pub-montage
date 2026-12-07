"""Coupes collées aux animations (règle TOUS PROJETS, retour de l'utilisateur du 04/11) : un changement de plan juste AVANT l'arrivée
   d'une carte / puce / étiquette, ou juste APRÈS son départ, donne « le plan saute, puis l'animation » — pas fluide.
   Entrée ou sortie pile sur la coupe (± 0,02 s) = bon ; signalée si la coupe tombe dans les 0,6 s avant une entrée ou après une sortie.
   Signale aussi l'étiquette de lieu qui s'éteint puis revient à l'identique sur la coupe suivante (clignement).
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /outils/coupes_animations.py" <dossier pub>…   code 1 = cas trouvés"""
import json, re, sys
total = 0
for V in [a.rstrip("/") for a in sys.argv[1:]]:
    e = json.load(open(f"{V}/edl.json")); S = json.loads(re.search(r"window\.SPEC = (\{.*?\});\n", open(f"{V}/index.html").read(), re.S).group(1))
    cuts = [s["f"][0] / e["fps"] for s in e["shots"][1:]]
    ent, sor = [], []
    for c in S["cards"]: ent.append((f"carte {c['kind']}", c["t0"])); sor.append((f"carte {c['kind']}", c["t1"]))
    for o in S["overlays"]: ent.append((f"{o['kind']} « {o['text']} »", o["t0"])); sor.append((f"{o['kind']} « {o['text']} »", o["t1"]))
    n = 0
    pile = lambda t: any(abs(x - t) <= .02 for x in cuts)                              # entrée / sortie sur l'image d'une coupe
    ent, sor = [a for a in ent if not pile(a[1])], [a for a in sor if not pile(a[1])]
    for x in cuts:
        for nom, t in ent:
            if t - .6 <= x < t - .02: print(f"  {x:6.2f} coupe puis entrée {nom} à {t:.2f} (+{t - x:.2f} s)"); n += 1
        for nom, t in sor:
            if t + .02 < x <= t + .6: print(f"  {x:6.2f} coupe après la sortie {nom} à {t:.2f} (+{x - t:.2f} s)"); n += 1
    pins = sorted((o for o in S["overlays"] if o["kind"] == "pin"), key=lambda o: o["t0"])
    for a, b in zip(pins, pins[1:]):
        if a["text"] == b["text"] and b["t0"] - a["t1"] < .3: print(f"  {a['t1']:6.2f} étiquette « {a['text']} » éteinte puis rallumée à {b['t0']:.2f}"); n += 1
    print(f"{V} : {n} cas"); total += n
sys.exit(1 if total else 0)
