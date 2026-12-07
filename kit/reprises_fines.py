#!/usr/bin/env python3
"""Reprises cachées DANS un morceau gardé (« Si vous avez… si vous avez un projet » : pause de 0,2 s seulement, fusionnée par le
   découpage, et effacée par Whisper qui ne transcrit jamais deux fois la même chose). Chaque morceau de la voix montée est
   redécoupé à ses micro-pauses (≥ 70 ms sous le seuil), chaque bout est transcrit SEUL, puis comparé au bout suivant :
     REPRISE   le bout suivant commence comme celui-ci (2 premiers mots), ou celui-ci est le début du suivant ;
     DOUBLON   les derniers mots de ce bout = les premiers du suivant (« un… un projet ») ;
     TROP      un bout entendu qui n'apparaît pas dans le texte attendu du morceau.
   OUTIL COMMUN À TOUS LES CLIENTS (règle de l'utilisateur, 2026-10-19 : « dans tous les projets actuels et futurs »).
   usage (racine) : work/.venv/bin/python kit/reprises_fines.py <voix montée.wav> [texte attendu.txt]   -> <voix>.reprises.txt
                    work/.venv/bin/python kit/reprises_fines.py --pub <dossier>   (Diagonales : build/voix_segments.json + assets/voice.wav)"""
import difflib, json, os, re, subprocess, sys
import numpy as np
import mlx_whisper

SR = 16000
if sys.argv[1] == "--pub":
    pub = sys.argv[2].rstrip("/"); AUDIO = f"{pub}/assets/voice.wav"; OUT = f"{pub}/build/reprises_fines.txt"
    segs = json.load(open(f"{pub}/build/voix_segments.json"))["segments"]
else:
    AUDIO = sys.argv[1]; OUT = os.path.splitext(AUDIO)[0] + ".reprises.txt"; segs = None
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", AUDIO, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32).astype(np.float64)
hop = int(0.01 * SR)
lev = 20 * np.log10(np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, mode="same")[::hop]) + 1e-9)
if segs is None:                       # morceaux = sons séparés par ≥ 0,18 s sous le seuil (fond + 35 % de la dynamique)
    p10, p95 = np.percentile(lev, 10), np.percentile(lev, 95); thr0 = p10 + 0.35 * (p95 - p10); on = lev > thr0
    segs, st, q = [], None, 0
    for i, o in enumerate(on):
        if o:
            if st is None: st = i
            elif q >= 18: segs.append(dict(k=len(segs), t0=st / 100, t1=(i - q) / 100, text="")); st = i
            q = 0
        else: q += 1
    if st is not None: segs.append(dict(k=len(segs), t0=st / 100, t1=(len(on) - q) / 100, text=""))
    segs = [s for s in segs if s["t1"] - s["t0"] >= 0.15]
norm = lambda s: re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9' ]", " ", s.lower().replace("’", "'")).split()


def hear(a, b):
    clip = f"/tmp/rf_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a - 0.02):.3f}", "-to", f"{b + 0.02:.3f}", "-i", AUDIO, "-ac", "1",
                    "-ar", "16000", "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    return mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                                  initial_prompt="Mot à mot, avec les répétitions et les hésitations.")["text"].strip()


out = []; nflag = 0
for sg in segs:
    a0, b0 = int(sg["t0"] * 100), int(sg["t1"] * 100); L = lev[a0:b0]
    if len(L) < 20: continue
    # seuil : 30 dB sous la crête… mais jamais sous le bruit de fond — dehors / au restaurant (webserve 05, 2026-10-19) le fond est à
    # moins de 30 dB de la voix : sans ce plancher, aucun creux entre les mots n'était vu et l'outil ne contrôlait rien
    p10 = np.percentile(L, 10); thr = max(L.max() - 30, -50, p10 + 0.4 * (L.max() - p10)); snd = L > thr
    # bouts séparés par ≥ 7 tranches de 10 ms sous le seuil
    pieces, st, q = [], None, 0
    for i, o in enumerate(snd):
        if o:
            if st is None: st = i
            elif q >= 7: pieces.append((st, i - q)); st = i
            q = 0
        else:
            q += 1
    if st is not None: pieces.append((st, len(snd) - q))
    pieces = [(sg["t0"] + s / 100, sg["t0"] + e / 100) for s, e in pieces if e - s >= 8]
    if len(pieces) < 2: continue
    heard = [norm(hear(a, b)) for a, b in pieces]
    exp = norm(sg["text"].replace(" ", " "))
    for k in range(len(pieces) - 1):
        p, n = heard[k], heard[k + 1]; flags = []
        if len(p) >= 2 and len(n) >= 2 and p[:2] == n[:2]: flags.append("REPRISE (commence comme le bout précédent)")
        elif p and len(p) <= len(n) and n[:len(p)] == p: flags.append("REPRISE (le bout précédent est le début de celui-ci)")
        for m in (3, 2, 1):
            if len(p) >= m and len(n) >= m and p[-m:] == n[:m] and (m > 1 or len(p[-1]) >= 3):
                flags.append(f"DOUBLON « {' '.join(n[:m])} »"); break
        if flags:
            nflag += 1
            out.append(f"{pieces[k][0]:6.2f}-{pieces[k + 1][1]:6.2f} [m{sg['k']}] « {' '.join(p)} » | « {' '.join(n)} »  >>> {' ; '.join(flags)}")
    tot = sum(heard, [])
    extra = len(tot) - len(exp)
    if exp and extra >= 2: out.append(f"{sg['t0']:6.2f}-{sg['t1']:6.2f} [m{sg['k']}] {len(tot)} mots entendus pour {len(exp)} attendus : {' / '.join(' '.join(h) for h in heard)}"); nflag += 1
    print(f"m{sg['k']:<3} {len(pieces)} bouts : " + " / ".join(" ".join(h) for h in heard), flush=True)
open(OUT, "w").write("\n".join(out) + f"\n{nflag} signalé(s) — chacun à vérifier en contexte (3-6 s) avant de corriger\n")
print("\n".join(out)); print(f"-> {OUT} ({nflag} signalés)")
