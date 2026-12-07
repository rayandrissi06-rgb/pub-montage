#!/usr/bin/env python3
"""Recolle deux morceaux voisins du MÊME rush en rendant la pause que le resserrage avait retirée entre eux : un seul plan au lieu
   d'un saut d'image. Pourquoi (2026-10-22, retour de l'utilisateur : « un ressaut à 38 secondes » dans la v10) : un bout de face
   caméra de moins de ~1,3 s entre deux coupes (« Et tu | penses que c'est normal | parce que… ») fait sauter l'image deux fois de suite ;
   quand l'une des coupes ne retire qu'une pause (< 0,5 s), mieux vaut garder la prise continue, hésitation comprise.
   Les mots après la coupe sont décalés de la pause rendue (le 1er mot ne recule PAS : ce qui est rendu est du silence), la timemap
   aussi ; les deux morceaux deviennent un seul (le cadre ne change plus). Sauvegarde : build/avant_recollage_<n>/.
   Ensuite : kit/bake_voice.py, plan.py, kit/fins_de_mots.py, ET kit/doublons.py : la pause rendue peut contenir un faux départ
   (2026-10-22, v10 : « Et tu… [t] penses » recollé -> on entendait « et tu… et tu penses »).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/recoller.py <dossier vidéo> t [t …]   (instants des coupes, secondes du montage)"""
import json, os, shutil, sys
V = sys.argv[1].rstrip("/"); T = sorted((float(x) for x in sys.argv[2:]), reverse=True)     # de la fin vers le début
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json")); fps = e.get("fps", 30)
k = 1
while os.path.exists(f"{V}/build/avant_recollage_{k}"): k += 1
bk = f"{V}/build/avant_recollage_{k}"; os.makedirs(bk)
for f in ("edl.json", "words.json"): shutil.copy(f"{V}/{f}", bk)
for t in T:
    S = e["segments"]; B = [0]
    for s in S: B.append(B[-1] + s["frames"])
    j = min(range(1, len(B) - 1), key=lambda j: abs(B[j] / fps - t))
    assert abs(B[j] / fps - t) < 0.05, f"aucune coupe vers {t} s"
    p, n = S[j - 1], S[j]
    assert p.get("src") == n.get("src"), f"coupe à {t} s : deux rushes différents, rien à recoller"
    gap = n["in"] - (p["in"] + p["frames"] / fps)
    assert -0.02 < gap < 1.0, f"coupe à {t} s : {gap:.2f} s retirées — trop pour une pause"
    df = max(0, round(gap * fps))
    p["frames"] += n["frames"] + df; del S[j]                      # un seul morceau : le rush joue en continu de p à la fin de n
    cut = B[j] / fps
    for w in W:
        if w["s"] >= cut - 0.02: w["s"] = round(w["s"] + df / fps, 3); w["e"] = round(w["e"] + df / fps, 3)
    if "timemap" in e: e["timemap"] = [[a, b, round(c + df / fps, 4) if c >= cut - 1e-3 else c] for a, b, c in e["timemap"]]
    print(f"recollé à {cut:.2f} s : {gap:.2f} s de pause rendue ({p['id']} + {n['id']})")
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=1)
print(f"durée {sum(s['frames'] for s in e['segments']) / fps:.2f} s, {len(e['segments'])} morceaux ; sauvegarde : {bk}")
