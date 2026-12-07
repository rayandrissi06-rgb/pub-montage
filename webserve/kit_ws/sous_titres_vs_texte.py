#!/usr/bin/env python3
"""Compare les SOUS-TITRES (words.json) au texte attendu (4e valeur des morceaux de coupes.py) — kit/texte_attendu.py compare le SON,
   pas les sous-titres. Pourquoi (2026-10-21, v06) : Whisper avait écrit « parce que Concentre Parce qu'il fait rentrer » sur un
   « parce que tu te concentres sur ce qui le fait rentrer » bien dit : le son passait le contrôle, les sous-titres étaient faux.
   Chaque écart est à juger : formes orales voulues (« c'est pas », « t'as ») = normal ; mot inventé ou absent = à corriger.
   usage (racine) : python3 webserve/kit_ws/sous_titres_vs_texte.py <dossier vidéo> [...]"""
import ast, difflib, json, re, sys, unicodedata
def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.findall(r"[a-z0-9]+", t.replace("'", " ").replace("’", " "))
for V in sys.argv[1:]:
    V = V.rstrip("/"); W = json.load(open(f"{V}/words.json"))
    src = open(f"{V}/coupes.py").read(); att = []
    for line in src.splitlines():
        if line.lstrip().startswith("#"): continue
        for m in re.finditer(r'\(\s*"[^"]*"\s*,\s*[\d.]+\s*,\s*[\d.]+\s*,\s*("(?:[^"\\]|\\.)*")', line): att += norm(ast.literal_eval(m.group(1)))
    sub, pos = [], []
    for w in W:
        for p in norm(w["w"]): sub.append(p); pos.append(w["s"])
    print(f"== {V} : {len(sub)} mots sous-titrés, {len(att)} attendus")
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, att, sub, autojunk=False).get_opcodes():
        if op == "equal": continue
        t = pos[min(b0, len(pos) - 1)] if pos else 0
        print(f"  {t:6.2f} s  attendu « {' '.join(att[a0:a1])} »  ->  sous-titre « {' '.join(sub[b0:b1])} »")
