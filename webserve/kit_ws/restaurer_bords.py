#!/usr/bin/env python3
"""Après kit/tighten.py : remet le DÉBUT et la FIN de chaque morceau de coupes.py aux bornes vérifiées (vrai silence, écoute), le
   resserrage ne garde que la réduction des pauses À L'INTÉRIEUR des morceaux. Pourquoi (2026-10-21, hall du Fairmont) : avec un seuil
   de resserrage proche de la voix (−13 à −17 dB, nécessaire pour voir les pauses dans le bruit du hall), tighten rognait les bords des
   morceaux à 0,07 s avant / 0,11 s après ce qu'il prend pour la parole : attaques soufflées et fins de mots faibles coupées
   (« parce », « quotidien », « trompes », « mer », « c'est », « sans »…). Mes bornes de coupes.py, elles, sont au vrai silence.
   Le tout dernier morceau garde la tenue de fin de tighten si elle est plus longue.
   usage (racine) : python3 webserve/kit_ws/restaurer_bords.py <vidéo>   puis kit/bake_voice.py, make_words, controles_voix.sh"""
import json, os, subprocess, sys
V = sys.argv[1].rstrip("/")
avant = json.load(open(f"{V}/edl_avant_resserrage.json"))["segments"]
apres = json.load(open(f"{V}/edl.json"))["segments"]
FPS = 30
args = []
for k, s in enumerate(avant):
    a0, b0 = s["in"], s["in"] + s["frames"] / FPS
    subs = [x for x in apres if x["src"] == s["src"] and a0 - 0.02 <= x["in"] <= b0]
    if not subs or s.get("reel"): continue
    n = subs[0]["src"].split("_")[-2] if "_D" in subs[0]["src"] else None
    if n is None: continue
    first, last = subs[0], subs[-1]
    end_last = last["in"] + last["frames"] / FPS
    if first["in"] > a0 + 0.015: args.append(f"{n}:{first['in']}:debut={a0:.3f}")
    if end_last < b0 - 0.015 and k < len(avant) - 1:
        args.append(f"{n}:{last['in']}:fin={b0:.3f}")
    elif end_last < b0 - 0.015 and k == len(avant) - 1:
        args.append(f"{n}:{last['in']}:fin={b0:.3f}")
if not args: print(f"{V} : aucun bord à remettre"); sys.exit()
print(f"{V} : {len(args)} bord(s) remis aux coupes vérifiées")
# un même morceau peut recevoir debut et fin : regrouper par (rush, in)
grp = {}
for a in args:
    n, t, op = a.split(":"); grp.setdefault((n, t), []).append(op)
cmd = ["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ajuster_bornes.py"), V] + [f"{n}:{t}:" + ":".join(ops) for (n, t), ops in grp.items()]
subprocess.run(cmd, check=True)
