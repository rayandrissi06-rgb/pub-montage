#!/usr/bin/env python3
"""Compare les SOUS-TITRES (words.json) au texte attendu — ici les textes des morceaux (edl.json, tirés de videos/agence_commun.py),
   comme webserve/kit_ws/sous_titres_vs_texte.py le fait avec coupes.py. Chaque écart est à juger (2 contre 1 avec
   build/voice_final.json et la transcription de la session) ; les corrections d'affichage vont dans CORRECTIONS du plan.
   usage (racine) : python3 "Mathis lepoutre/outils/sous_titres_vs_texte.py" <dossier vidéo> [...]"""
import difflib, json, re, sys, unicodedata
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", t.replace("'", " ").replace("’", " "))
for V in sys.argv[1:]:
    V = V.rstrip("/"); W = json.load(open(f"{V}/words.json"))
    av = f"{V}/edl_avant_resserrage.json"
    segs = json.load(open(av if __import__("os").path.exists(av) else f"{V}/edl.json"))["segments"]
    att = []
    for s in segs: att += norm(s.get("text", ""))
    sub, pos = [], []
    for w in W:
        for p in norm(w["w"]): sub.append(p); pos.append(w["s"])
    print(f"== {V} : {len(sub)} mots sous-titrés, {len(att)} attendus")
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, att, sub, autojunk=False).get_opcodes():
        if op == "equal": continue
        t = pos[min(b0, len(pos) - 1)] if pos else 0
        print(f"  {t:6.2f} s  attendu « {' '.join(att[a0:a1])} »  ->  sous-titre « {' '.join(sub[b0:b1])} »")
