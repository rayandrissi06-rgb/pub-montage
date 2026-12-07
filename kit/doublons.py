#!/usr/bin/env python3
"""DOUBLEMENTS dans la voix montée (« et tu… et tu penses », « je te… je te préviens ») — TOUS LES PROJETS.
   Pourquoi (2026-10-22, retour de l'utilisateur : « toutes ces erreurs de doublement, faut arrêter de les faire ») : transcrite d'un
   bloc, la phrase passe sous Whisper qui fusionne la répétition ; les alertes « REPRISE » existantes avaient été écartées à l'œil.
   Méthode : à CHAQUE pause de la voix montée (silence ≥ 0,12 s : hésitation gardée ou coupe), Whisper transcrit SÉPARÉMENT ce qui
   précède (≤ 2 s) et ce qui suit (≤ 2 s) ; si les derniers mots d'avant reviennent en tête d'après (1 à 4 mots, même début de mot),
   c'est un doublement probable -> à écouter et corriger (garder la reprise complète, retirer le faux départ).
   Les cas tranchés à l'oreille vont dans <vidéo>/reprises_verifiees.json ({"t", "verdict", "note"}) et ne sont plus signalés.
   Code retour 1 s'il reste un doublement probable non tranché.
   usage (racine) : work/.venv/bin/python kit/doublons.py <dossier vidéo>"""
import json, os, re, subprocess, sys, tempfile, unicodedata
import numpy as np
V = sys.argv[1].rstrip("/"); SR = 16000; ST = 0.01
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
w = int(SR * ST); n = len(x) // w
L = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
ref = np.percentile(L, 95); quiet = L < ref - 38
pauses, i = [], 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * ST >= 0.12 and i > 0 and j < n: pauses.append((i * ST, j * ST))
        i = j
    else: i += 1
norm = lambda t: [unicodedata.normalize("NFD", m).encode("ascii", "ignore").decode() for m in re.findall(r"[\w']+", t.lower())]
import mlx_whisper
def tr(a, b):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a):.3f}", "-to", f"{b:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1",
                        "-ar", "16000", "-af", "adelay=300,apad=pad_dur=0.6", f"{tmp}/x.wav"], check=True)
        return mlx_whisper.transcribe(f"{tmp}/x.wav", path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                                      condition_on_previous_text=False, temperature=0.0,
                                      initial_prompt="Mot à mot, avec les répétitions et les hésitations.")["text"].strip()
vu = json.load(open(f"{V}/reprises_verifiees.json")) if os.path.exists(f"{V}/reprises_verifiees.json") else []
alertes = []
for k, (a, b) in enumerate(pauses):
    a0, b1 = max(0.0, a - 2.0), min(n * ST, b + 2.0)               # 2 s de contexte de chaque côté, même au-delà d'autres pauses : seul,
    if a - a0 < 0.15 or b1 - b < 0.15: continue                      # un fragment de 0,3 s (« je te ») est mal transcrit
    av, ap = norm(tr(a0, a + 0.05)), norm(tr(b - 0.05, b1))
    if not ap: continue
    # 2e lecture : le DERNIER bout de parole avant la pause, transcrit SEUL (en contexte, Whisper omet souvent le fragment :
    # v10 « …aujourd'hui. Et tu… | Et tu penses » -> « …aujourd'hui » ; seul, il entend bien « Et tu »)
    i0 = int(a / ST); c = i0
    while c > 0 and (i0 - c) * ST < 1.2 and not quiet[max(0, c - 8):c].all(): c -= 1
    seul = norm(tr(c * ST - 0.05, a + 0.05)) if 0.12 <= (i0 - c) * ST < 1.2 else []
    rep = 0
    same = lambda p, q: p == q or (len(p) >= 3 and len(q) >= 3 and (p.startswith(q[:3]) or q.startswith(p[:3])))   # « agence » ≠ « à »
    for av_ in (av, seul):
        for d in (0, 1):                 # d = 1 : le dernier mot avant la pause peut être inventé par Whisper (« je te » -> « je te prie »)
            u = av_[:len(av_) - d] if d else av_
            for m in range(min(4, len(u), len(ap)), 0, -1):
                if (m >= 2 or d == 0) and all(same(p, q) for p, q in zip(u[-m:], ap[:m])) and sum(len(z) for z in u[-m:]) >= 3:
                    rep = m; break
            if rep: break
        if rep: av = av_; break
    if rep and not any(abs(v["t"] - a) <= 1.5 for v in vu):
        alertes.append((a, b, " ".join(av[-4:]), " ".join(ap[:6])))
print(f"== {V} : {len(pauses)} pauses examinées, {len(alertes)} doublement(s) probable(s)")
for a, b, av, ap in alertes: print(f"  !! DOUBLEMENT {a:7.2f} s : « …{av} » | « {ap}… »  -> écouter, retirer le faux départ")
sys.exit(1 if alertes else 0)
