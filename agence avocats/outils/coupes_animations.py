"""Coupes collées aux animations : un changement de plan juste AVANT l'arrivée d'une carte / d'un titre / d'un montant, ou juste APRÈS
   son départ, donne « le plan saute, puis l'animation » — saccadé (retour de l'utilisateur, 04/11). Liste les cas d'une vidéo.
   - fond flou (#flou) : une coupe est cachée si elle tombe sous le flou plein (0,18 s après son départ -> 0,06 s après le début de
     sa disparition) ; signalée si elle tombe dans les 0,6 s avant / après ;
   - titre, montant (sans flou) : signalée si elle tombe dans les 0,6 s avant l'entrée ou après la sortie (pile dessus = bon).
   usage (racine) : work/.venv/bin/python "agence avocats/outils/coupes_animations.py" <dossier vidéo>   (copie de Mathis lepoutre/outils)"""
import json, re, sys
V = sys.argv[1].rstrip("/")
e = json.load(open(f"{V}/edl.json")); h = open(f"{V}/index.html").read()
cuts = [s["f"][0] / 30 for s in e["shots"][1:]]
fin = [float(t) for t in re.findall(r'tl\.fromTo\("#flou",\{opacity:0\}[^;]*?,([0-9.]+)\);', h)]
fout = [float(t) for t in re.findall(r'tl\.to\("#flou",\{opacity:0[^;]*?,([0-9.]+)\);', h)]
flou = list(zip(fin, fout + [1e9] * (len(fin) - len(fout))))
ent = [(i, float(t)) for i, t in re.findall(r'tl\.fromTo\("#((?:tt|mo)\d+)",\{opacity:0[^;]*?,([0-9.]+)\);', h)]
sor = [(i, float(d) + float(t)) for i, d, t in re.findall(r'tl\.to\("#((?:tt|mo)\d+)",\{opacity:0,duration:([0-9.]+)[^;]*?,([0-9.]+)\);', h)]
n = 0
for x in cuts:
    if any(a + .18 <= x <= b + .06 for a, b in flou): continue                     # sous le flou plein : invisible
    for a, b in flou:
        if a - .6 <= x < a + .18: print(f"  coupe {x:6.2f} puis fond flou à {a:.2f} ({a - x:+.2f} s)"); n += 1
        if b + .06 < x <= b + .7: print(f"  flou parti à {b:.2f} puis coupe {x:6.2f} (+{x - b:.2f} s)"); n += 1
    for i, t in ent:
        if t - .6 <= x < t - .02: print(f"  coupe {x:6.2f} puis entrée de #{i} à {t:.2f} (+{t - x:.2f} s)"); n += 1
    for i, t in sor:
        if t + .02 < x <= t + .6: print(f"  sortie de #{i} finie à {t:.2f} puis coupe {x:6.2f} (+{x - t:.2f} s)"); n += 1
print(f"{V} : {n} coupe(s) collée(s) à une animation")
