#!/usr/bin/env python3
"""VOIX MAQUETTE (en attendant la voix enregistrée par l'utilisateur) : le texte prévu d'une pub, mot à mot, avec des temps de parole
   plausibles (≈ 190 mots/min, pauses aux virgules / deux-points / points) et une piste MUETTE de la bonne durée -> words.json,
   build/voix_segments.json, assets/voice.wav, MAQUETTE.txt. Sert à essayer plan.py, le bake --apercu (cadrage de chaque plan) et
   les instantanés des cartes AVANT d'avoir la voix (règle du 05/11 : tout essayer à sec avant une file).
   ⚠ À l'arrivée de la vraie voix : outils/voix_complete.sh réécrit ces fichiers (et efface MAQUETTE.txt) ; export.py
   refuse de toute façon une maquette (pas de relecture de voix).
   usage (racine) : work/.venv/bin/python "Client Mathis/Maykael/outils/maquette.py" <dossier pub> <texte.txt (une phrase par ligne)>"""
import os, sys, json, re, subprocess
pub, txt = sys.argv[1].rstrip("/"), sys.argv[2]
lignes = [l.strip() for l in open(txt, encoding="utf-8") if l.strip() and not l.startswith("#")]
words, segs, t = [], [], 0.30
for k, l in enumerate(lignes):
    toks = []
    for w in l.split():
        if toks and not re.search(r"\w", w): toks[-1] += " " + w          # « : » isolé collé au mot d'avant (comme voix_ia.py)
        else: toks.append(w)
    t0 = t
    for n, w in enumerate(toks):
        lettres = len(re.sub(r"\W", "", w))
        d = 0.10 + 0.042 * lettres
        words.append(dict(i=len(words), w=w, s=round(t, 3), e=round(t + d, 3), seg=k, end=n == len(toks) - 1, comma=w.endswith(",")))
        t += d + 0.02
        if w.endswith(","): t += 0.16
        elif w.endswith(":"): t += 0.24
    segs.append(dict(k=k, text=l, t0=round(t0, 3), t1=round(t, 3)))
    t += 0.38
dur = round(t + 0.9, 3)
os.makedirs(f"{pub}/build", exist_ok=True); os.makedirs(f"{pub}/assets", exist_ok=True)
json.dump(words, open(f"{pub}/words.json", "w"), ensure_ascii=False, indent=0)
json.dump(dict(dur=dur, segments=segs, maquette=True), open(f"{pub}/build/voix_segments.json", "w"), ensure_ascii=False, indent=1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", str(dur), "-c:a", "pcm_s16le",
                f"{pub}/assets/voice.wav"], check=True)
open(f"{pub}/MAQUETTE.txt", "w").write("Voix MAQUETTE (texte prévu, temps inventés, piste muette) : NE PAS EXPORTER.\n"
                                        "Effacer words.json, build/voix_segments.json, assets/voice.wav et ce fichier avant la vraie voix.\n")
print(f"{pub} : {len(words)} mots, {dur:.1f} s (maquette)")
