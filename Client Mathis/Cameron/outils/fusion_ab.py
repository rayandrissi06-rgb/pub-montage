#!/usr/bin/env python3
"""Fusionne la voix principale (A) et les phrases réenregistrées (B) en UNE source : travail/<nom>.wav = A + 2 s de silence + B
   (48 kHz mono PCM, rien d'autre : pas de gain, pas de filtre), et la liste des morceaux : A tels quels, puis ceux de B décalés de
   len(A) + 2 s (numéros à la suite : le 1er morceau de B porte le numéro len(liste A)). Même méthode que JF Toiture (jf_voix_AB, 06/11).
   usage (racine) : work/.venv/bin/python "Client Mathis/Cameron/outils/fusion_ab.py" <A.m4a> <A.json> <B.m4a> <B.json> <sortie sans extension>"""
import json, subprocess, sys
import numpy as np

SR = 48000
a_src, a_js, b_src, b_js, out = sys.argv[1:6]
def lire(f):
    x = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(x, np.int16)
A, B = lire(a_src), lire(b_src)
dec = (len(A) + 2 * SR) / SR
y = np.concatenate([A, np.zeros(2 * SR, np.int16), B])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", out + ".wav"],
               input=y.tobytes(), check=True)
MA, MB = json.load(open(a_js)), json.load(open(b_js))
M = list(MA) + [dict(m, a=round(m["a"] + dec, 3), b=round(m["b"] + dec, 3), _B=True) for m in MB]
json.dump(M, open(out + ".json", "w"), ensure_ascii=False, indent=0)
print(f"A {len(A) / SR:.3f} s ({len(MA)} morceaux) + 2 s + B {len(B) / SR:.3f} s ({len(MB)} morceaux) -> {out}.wav ; B décalé de {dec:.3f} s, "
      f"1er morceau de B = n° {len(MA)}")
for i, m in enumerate(M[len(MA):], len(MA)):
    print(f"   {i:3d} {m['a']:8.2f}-{m['b']:8.2f}  {m.get('t', '')}")
