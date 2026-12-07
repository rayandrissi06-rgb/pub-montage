"""Mots d'un rush (transcription complète, grand modèle) avec leurs temps ; une ligne par bloc de parole (coupure si pause > 0,35 s).
   python3 kit_tab/mots.py 0007 [t0 t1]"""
import json, sys
n = sys.argv[1]; t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0; t1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
r = json.load(open(f"travail/tr_large/{n}.json"))
ws = [w for s in r["segments"] for w in s.get("words", []) if t0 <= w["start"] <= t1]
line, prev = [], None
for w in ws:
    if prev is not None and w["start"] - prev["end"] > 0.35:
        print(f"{line[0]['start']:7.2f}-{prev['end']:7.2f} | " + " ".join(x["word"].strip() for x in line) + f"   [pause {w['start'] - prev['end']:.2f}]")
        line = []
    line.append(w); prev = w
if line: print(f"{line[0]['start']:7.2f}-{prev['end']:7.2f} | " + " ".join(x["word"].strip() for x in line))
