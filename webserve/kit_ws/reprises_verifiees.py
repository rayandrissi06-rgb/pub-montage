#!/usr/bin/env python3
"""Verrou : chaque alerte REPRISE / DOUBLON des relectures de la voix (build/reprises.txt de kit_ws/reprises.py et
   assets/voice.reprises.txt de kit/reprises_fines.py) doit avoir été RÉÉCOUTÉE et tranchée dans <vidéo>/reprises_verifiees.json :
       [{"t": 11.8, "verdict": "faux" | "corrigé", "note": "rush 53,92 : « je te… je te préviens » -> 1er retiré"}]
   (une entrée vaut pour une alerte à ± 1,5 s). Pourquoi (2026-10-22, v07 : « il dit je te, je te préviens ») : l'alerte « je te… /
   je te préviens » avait été écartée à l'œil comme fausse ; c'était une vraie reprise. Une alerte ne s'écarte qu'après écoute
   isolée du rush (webserve/kit_ws/ecoute.py, avec et sans le bout suspect).
   Code retour 1 s'il reste une alerte non tranchée (les fabrications s'arrêtent).
   usage (racine) : python3 webserve/kit_ws/reprises_verifiees.py <dossier vidéo>"""
import json, os, re, sys
V = sys.argv[1].rstrip("/")
alertes = []
voix = os.path.getmtime(f"{V}/assets/voice.wav")
frais = lambda f: os.path.exists(f) and os.path.getmtime(f) >= voix        # une relecture plus ancienne que la voix ne compte plus
p = f"{V}/build/reprises.txt"
if frais(p):
    t = None
    for l in open(p):
        m = re.match(r"\s*([\d.]+)-\s*[\d.]+\s", l)
        if m and not l.strip().startswith(">>>"): t = float(m.group(1)); txt = l.strip()
        if (">>> REPRISE" in l or "DOUBLON" in l) and t is not None: alertes.append((t, txt[:90], "reprises.txt"))
p = f"{V}/assets/voice.reprises.txt"
if frais(p):
    for l in open(p):
        if ">>> REPRISE" in l or "DOUBLON" in l:
            m = re.match(r"\s*([\d.]+)-", l)
            if m: alertes.append((float(m.group(1)), l.strip()[:110], "voice.reprises.txt"))
vu = json.load(open(f"{V}/reprises_verifiees.json")) if os.path.exists(f"{V}/reprises_verifiees.json") else []
reste = [a for a in alertes if not any(abs(v["t"] - a[0]) <= 1.5 for v in vu)]
print(f"{V} : {len(alertes)} alerte(s) REPRISE / DOUBLON, {len(alertes) - len(reste)} tranchée(s) après écoute")
for t, txt, f in reste: print(f"  À ÉCOUTER  {t:7.2f} s ({f}) : {txt}")
sys.exit(1 if reste else 0)
