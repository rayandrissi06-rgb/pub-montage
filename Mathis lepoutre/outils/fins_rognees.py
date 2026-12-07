"""Mots rognés par le resserrage (kit/tighten.py garde 0,11 s après le dernier son AU-DESSUS de son seuil, ~-50 dB : une syllabe
   finale dite très doucement — le « -da » d'« agenda » à -51 dB — peut tomber dehors). Pour chaque morceau monté (edl.json), on
   cherche dans le micro brut la vraie fin du son à -62 dB et la vraie reprise au début ; écart > 0,04 s = ROGNÉ.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/fins_rognees.py" <dossier vidéo> [...] [--corriger]
   --corriger : allonge le morceau jusqu'à la vraie fin (+0,06 s) / avance son début, puis il faut refaire voix, mots, plan, image."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit_mathis"))
import numpy as np
from coupes import niveau
import sources as S

L = niveau(); FPS = 30
corriger = "--corriger" in sys.argv


def fin_reelle(t, seuil=-62.0, avant=0.25, apres=0.8):
    """dernier pas de 10 ms au-dessus du seuil dans [t-avant, t+apres], en s'arrêtant au premier silence de 0,25 s"""
    i0, i1 = int((t - avant) * 100), int((t + apres) * 100); last = None; sil = 0
    for k in range(i0, i1):
        if L[k] > seuil: last = k; sil = 0
        else:
            sil += 1
            if last is not None and k > int(t * 100) and sil >= 25: break
    return (last + 1) / 100 if last is not None else None


def debut_reel(t, seuil=-62.0, avant=0.8, apres=0.25):
    i0, i1 = int((t - avant) * 100), int((t + apres) * 100); first = None; sil = 0
    for k in range(i1, i0, -1):
        if L[k] > seuil: first = k; sil = 0
        else:
            sil += 1
            if first is not None and k < int(t * 100) and sil >= 25: break
    return first / 100 if first is not None else None


for vid in [a for a in sys.argv[1:] if not a.startswith("--")]:
    e = json.load(open(f"{vid}/edl.json")); bad = 0; changed = False
    for k, s in enumerate(e["segments"]):
        if s.get("temoin"): continue                                       # témoignage client : pas dans le micro
        a = S.vers_micro(s["in"]); b = a + s["frames"] / FPS               # temps du micro brut
        fe, db = fin_reelle(b), debut_reel(a)
        if fe and fe > b + 0.04:
            bad += 1; print(f"  {os.path.basename(vid)} {s['id']} : fin ROGNÉE de {fe - b:.2f} s (coupé à {b:.2f}, son jusqu'à {fe:.2f}) « …{s['text'][-30:]} »")
            if corriger: s["frames"] = round((fe + 0.06 - a) * FPS); changed = True
        if db and db < a - 0.04:
            bad += 1; print(f"  {os.path.basename(vid)} {s['id']} : début ROGNÉ de {a - db:.2f} s (coupé à {a:.2f}, son dès {db:.2f}) « {s['text'][:30]}… »")
            if corriger:
                n_end = a + s["frames"] / FPS; s["in"] = round(db - 0.04 + S.calage(db - 0.04), 3); s["frames"] = round((n_end - (db - 0.04)) * FPS); changed = True
    print(f"{os.path.basename(vid)} : {bad} bord(s) rogné(s) sur {len(e['segments'])} morceaux")
    if changed: json.dump(e, open(f"{vid}/edl.json", "w"), ensure_ascii=False, indent=1); print("  edl.json corrigé")
