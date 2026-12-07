"""Corrige des mots mal entendus par Whisper directement dans words.json (temps d'APRÈS resserrage gardés) et note la correction
   dans word_fixes.json (pour qu'elle survive à un futur make_words) — même règle que kit/make_words.py : plusieurs mots à gauche
   pour viser l'endroit, autant ou moins de mots à droite (« vous vous appelez. » -> « vous appelez. » : mot fantôme retiré).
   usage (racine) : python3 "Mathis lepoutre/outils/fix_mots.py" <dossier vidéo> "vous vous appelez." "vous appelez." [...]"""
import json, os, sys
V = sys.argv[1].rstrip("/"); pairs = list(zip(sys.argv[2::2], sys.argv[3::2]))
W = json.load(open(f"{V}/words.json")); fx = f"{V}/word_fixes.json"
fixes = json.load(open(fx)) if os.path.exists(fx) else []
for old, new in pairs:
    seq, new = old.split(), new.split(); k = len(seq)
    for i in range(len(W) - k + 1):
        if all(W[i + j]["w"].strip(".,") == seq[j].strip(".,") for j in range(k)):
            s0, e0 = W[i]["s"], W[i + k - 1]["e"]
            if k == len(new): rep = [dict(W[i + j], w=new[j]) for j in range(k)]
            else:
                tot = sum(len(p) for p in new); t = s0; rep = []
                for p in new: d = (e0 - s0) * len(p) / tot; rep.append(dict(w=p, s=round(t, 3), e=round(t + d, 3))); t += d
            print(f"  {' '.join(w['w'] for w in W[i:i + k])} @{s0:.2f}  ->  {' '.join(new)}")
            W[i:i + k] = rep; break
    else: sys.exit(f"introuvable : « {old} »")
    if [old, new] not in fixes: fixes.append([old, new])
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=0)
json.dump(fixes, open(fx, "w"), ensure_ascii=False, indent=1)
