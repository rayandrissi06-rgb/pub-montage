#!/usr/bin/env python3
"""Cale un morceau sur une pub : cherche l'instant où la rythmique entre (ou revient après un passage calme) et propose de le
   poser sur le temps fort de la pub ; règle ensuite under_voice_db pour que la musique soit à <cible> dB sous la voix (puissance
   moyenne pendant la parole) ET que ses pics restent au moins 12,5 dB sous la voix.
   usage: music_fit.py <ad_dir> <temps_fort_s> <fichier> [...] [--target 16.5] [--pick 2]
   -> une ligne prête à coller dans VERSIONS pour chaque morceau (--pick n : prendre la n-ième entrée proposée au lieu de la 1re)."""
import sys, subprocess, json, os, re, numpy as np
sys.path.insert(0, "kit"); import musicbed as M
args = sys.argv[1:]; target = 16.5; pick = 1; peaks = 12.5     # --peaks : marge des pics (webserve, musique plus présente : 8)
if "--target" in args: i = args.index("--target"); target = float(args[i + 1]); del args[i:i + 2]
if "--pick" in args: i = args.index("--pick"); pick = int(args[i + 1]); del args[i:i + 2]
if "--peaks" in args: i = args.index("--peaks"); peaks = float(args[i + 1]); del args[i:i + 2]
ad, drop, files = args[0], float(args[1]), args[2:]
edl = json.load(open(f"{ad}/edl.json")); dur = sum(s["frames"] for s in edl["segments"]) / edl["fps"] + edl.get("outro", 0.0)
SR = 48000
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{ad}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
v = np.frombuffer(r.stdout, np.float32).astype(np.float64); n = int(0.05 * SR)

def gap(track, start, u, breaks=()):
    """-> (écart voix/musique en puissance moyenne pendant la parole, pics de musique (90e centile) par rapport à la voix, écart sur le temps fort)"""
    b = M.bed(v, dur, track, start, under_voice_db=u, breaks=breaks).mean(1); m = min(len(v), len(b)) // n
    vp = (v[:m * n].reshape(m, n) ** 2).mean(1); bp = (b[:m * n].reshape(m, n) ** 2).mean(1)
    ve = 10 * np.log10(vp + 1e-12); be = 10 * np.log10(bp + 1e-12); sp = ve > ve.max() - 20
    vm = 10 * np.log10(vp[sp].mean()); w0, w1 = int(drop / 0.05), int((drop + 3) / 0.05); spd = sp[w0:w1]
    return (float(vm - 10 * np.log10(bp[sp].mean())), float(np.percentile(be[sp], 90) - vm),
            float(10 * np.log10(vp[w0:w1][spd].mean() / bp[w0:w1][spd].mean())) if spd.any() else 0.0)

for f in files:
    sr = 22050
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32).astype(np.float64)
    h = int(0.05 * sr); m = len(x) // h
    X = np.abs(np.fft.rfft(x[:m * h].reshape(m, h) * np.hanning(h), axis=1)); fr = np.fft.rfftfreq(h, 1 / sr)
    low = 20 * np.log10(np.sqrt((X[:, fr < 180] ** 2).sum(1)) + 1e-9); low -= np.percentile(low, 95)
    tot = 20 * np.log10(np.sqrt((X ** 2).sum(1)) + 1e-9); tot -= np.percentile(tot, 95)
    L = len(x) / sr; lo_t, hi_t = drop + 0.3, L - (dur - drop) - 1.0
    cands = []
    for i in range(30, m - 12):
        t = i * 0.05
        if not (lo_t <= t <= hi_t): continue
        pre, post = low[i - 20:i].mean(), low[i:i + 10].mean(); j = post - pre
        jt = tot[i:i + 10].mean() - tot[i - 20:i].mean()
        if j >= 9 and post > -9: cands.append((j + jt, t, j, jt))
    cands.sort(reverse=True); sel = []
    for c in cands:
        if all(abs(c[1] - s[1]) > 6 for s in sel): sel.append(c)
        if len(sel) == 4: break
    name = re.sub(r"[^a-z0-9]", "", os.path.basename(f)[3:].split(" - ")[0].split("(")[0].lower())
    if not sel:                                              # morceau sans entrée nette : plus grand saut d'énergie totale, sinon début
        js = sorted(((tot[i:i + 20].mean() - tot[i - 20:i].mean(), i * 0.05) for i in range(30, m - 22) if lo_t <= i * 0.05 <= hi_t), reverse=True)
        sel = [(js[0][0], js[0][1], 0.0, js[0][0])] if js and js[0][0] > 2.5 else [(0, max(drop, min(lo_t + 20, hi_t)), 0, 0)]
        note = "pas d'entrée nette de la rythmique : ajouter breaks=[(DROP - 1.0, DROP)] pour créer la respiration"
    else: note = ""
    c = sel[min(pick, len(sel)) - 1]; i = int(round(c[1] / 0.05))
    # instant précis : 1re fenêtre de 50 ms où les basses franchissent le milieu du saut
    pre, post = low[i - 20:i].mean(), low[i:i + 10].mean()
    k = next((q for q in range(i - 6, i + 8) if low[q] > (pre + post) / 2), i); entry = k * 0.05
    quiet = 0.0; q = k - 1
    while q > 0 and low[q] < post - 8: quiet += 0.05; q -= 1
    start = entry - drop; br = [(drop - 1.0, drop)] if note else []
    # niveau : musique à <cible> dB sous la voix EN PUISSANCE MOYENNE, et ses pics (90e centile) au moins 12,5 dB sous la voix
    # (une médiane seule laisse passer les morceaux très percussifs : grosse caisse à 5 dB sous la voix = musique « prenante »)
    g0, p0, _ = gap(f, start, 12.0, br); u = 12.0 + max(target - g0, p0 + peaks); u = round(u * 2) / 2
    g, pk, gd = gap(f, start, u, br)
    autres = ", ".join(f"{s[1]:.1f}s(+{s[2]:.0f})" for s in sel)
    print(f'    "{name}": dict(track=M("{os.path.basename(f)}"), start={entry:.2f} - DROP, under_voice_db={u},' + (" breaks=[(DROP - 1.0, DROP)]," if note else "") + ' boost=END),'
          f'   # entrée à {entry:.2f} s (+{c[2]:.0f} dB de basses, {quiet:.1f} s de calme avant) ; musique {g:.1f} dB sous la voix, pics {pk:.1f} dB, {gd:.1f} dB sur le temps fort ; autres entrées : {autres} {note}')
