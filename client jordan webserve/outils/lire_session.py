"""Affiche la transcription de la session passage par passage (temps mm:ss, durée, texte) -> travail/derush/session.txt
   usage : work/.venv/bin/python "client jordan webserve/outils/lire_session.py" [fichier.json]"""
import json, os, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1] if len(sys.argv) > 1 else f"{D}/travail/tr/session_large.json"
out = []
for r in json.load(open(src)):
    m, s = divmod(r["t0"], 60)
    ws = r["words"]
    a, b = (ws[0]["s"], ws[-1]["e"]) if ws else (r["t0"], r["t1"])
    out.append(f"[{r['g']:3d}] {int(m):2d}:{s:04.1f}  parole {a:7.2f}-{b:7.2f} ({b - a:4.1f}s)  {r['text']}")
open(f"{D}/travail/derush/session.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
