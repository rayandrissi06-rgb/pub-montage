"""Règle « coupes au vrai silence » (TOUS PROJETS, 2026-10-20) : chaque coupe du montage (début et fin de chaque morceau d'edl.json)
   doit tomber dans un VRAI silence, au moins 30 dB sous la voix — jamais dans un creux entre deux mots enchaînés (fin de mot rognée).
   Mesure sur le micro brut, dans les 40 ms RETIRÉES juste avant le début / après la fin de chaque morceau (de la voix là = mot
   rogné), par rapport au niveau de la voix du morceau (95e centile).
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/controle_coupes.py" <dossier vidéo> […]"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit_mathis"))
from coupes import niveau
import sources as S

L = niveau(); FPS = 30; total = 0
for vid in sys.argv[1:]:
    e = json.load(open(f"{vid}/edl.json")); bad = []
    for s in e["segments"]:
        if s.get("temoin"): continue                                  # témoignage client : pas dans le micro (vérifié à l'écoute)
        a = S.vers_micro(s["in"]); b = a + s["frames"] / FPS
        ref = np.percentile(L[int(a * 100):int(b * 100)], 95)
        for nom, t0, t1 in (("début", a - 0.04, a), ("fin", b, b + 0.04)):     # ce qu'on RETIRE juste à côté de la coupe
            lv = L[int(t0 * 100):int(t1 * 100) + 1].max()
            if lv > ref - 30: bad.append(f"{s['id']} {nom} à {t0:.2f} : {lv:.0f} dB (voix {ref:.0f}) « {s['text'][:25] if nom == 'début' else '…' + s['text'][-25:]} »")
    total += len(bad)
    print(f"{os.path.basename(vid):34s} {len(e['segments'])} morceaux, {len(bad)} coupe(s) hors silence" + ("".join("\n   " + x for x in bad)))
print("TOTAL", total)
