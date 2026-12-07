#!/usr/bin/env python3
"""Temps de chaque mot de la voix montée -> <pub>/words.json.  Le TEXTE vient de voix.json (orthographe du script, mots réellement
   dits) ; Whisper (large-v3) ne sert qu'aux temps, morceau par morceau (sinon il dérive aux jonctions). Mots non reconnus
   (« Devis » entendu « De vie ») : temps répartis entre les mots reconnus voisins, au prorata des lettres. Début du 1er mot et fin
   du dernier recalés sur l'énergie réelle du morceau.
   words.json : [{"i", "w" (affiché), "s", "e", "seg" (n° du morceau), "end" (fin de phrase : . ? ! :), "comma"}]
   + <pub>/build/mots.txt (lisible : phrase par phrase, « indice:mot@temps ») pour écrire plan.py.
   usage (racine) : work/.venv/bin/python "client Rayan/diag renov /kit_diag/mots.py" <pub>"""
import difflib, json, os, re, subprocess, sys
import numpy as np
import mlx_whisper

pub = sys.argv[1].rstrip("/")
segs = json.load(open(f"{pub}/build/voix_segments.json"))["segments"]
SR = 16000
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{pub}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
hop = int(0.01 * SR)
lev = 20 * np.log10(np.sqrt(np.convolve(y.astype(np.float64) ** 2, np.ones(hop) / hop, mode="same")[::hop]) + 1e-9)


def tokens(text):
    t = text.replace("« ", "« ").replace(" »", " »").replace(" :", " :").replace(" ?", " ?").replace(" !", " !")
    return [w for w in t.split(" ") if w]


def norm(w):
    w = w.lower().replace("’", "'").replace("ᵉ", "e").replace("ème", "e").replace(" ", " ")
    return re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9']", "", w)


def speech_span(t0, t1):
    a, b = int(t0 * 100), int(t1 * 100); L = lev[a:b]
    if len(L) == 0: return t0, t1
    thr = max(L.max() - 32, -50); on = np.where(L > thr)[0]
    return (t0 + on[0] / 100, t0 + (on[-1] + 1) / 100) if len(on) else (t0, t1)


words = []
for n, sg in enumerate(segs):
    ref = tokens(sg["text"])
    clip = f"/tmp/mots_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sg['t0']:.3f}", "-to", f"{sg['t1']:.3f}", "-i", f"{pub}/assets/voice.wav", "-ac", "1",
                    "-ar", "16000", "-af", "adelay=400|400,apad=pad_dur=0.6", clip], check=True)
    r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False)
    hw = [(w["word"].strip(), sg["t0"] + w["start"] - 0.4, sg["t0"] + w["end"] - 0.4) for s in r["segments"] for w in s.get("words", [])]
    # Whisper découpe parfois autrement (« qu'il » -> « qu » + « 'il ») : on recolle les apostrophes
    merged = []
    for w, s, e in hw:
        if merged and (w.startswith("'") or w.startswith("’")): merged[-1] = (merged[-1][0] + w, merged[-1][1], e)
        else: merged.append((w, s, e))
    hw = merged
    A = [norm(w) for w in ref]; B = [norm(w) for w, _, _ in hw]
    times = [None] * len(ref)
    for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
        for k in range(blk.size): times[blk.a + k] = (hw[blk.b + k][1], hw[blk.b + k][2])
    s0, s1 = speech_span(sg["t0"], sg["t1"])
    if times[0] is None or abs(times[0][0] - s0) > 0.25: times[0] = (s0, times[0][1] if times[0] else None)
    else: times[0] = (s0, times[0][1])
    last = times[-1]
    times[-1] = ((last[0] if last and last[0] is not None else None), s1)
    # trous : répartis au prorata des lettres entre les ancres
    k = 0
    while k < len(ref):
        if times[k] and times[k][0] is not None and times[k][1] is not None: k += 1; continue
        j = k
        while j < len(ref) and not (times[j] and times[j][0] is not None and times[j][1] is not None): j += 1
        t_a = times[k - 1][1] if k > 0 else s0
        if times[k] and times[k][0] is not None: t_a = times[k][0]
        t_b = times[j][0] if j < len(ref) else s1
        if j - 1 >= 0 and times[j - 1] and times[j - 1][1] is not None and j - 1 >= k: t_b = times[j - 1][1]
        span = range(k, j); L = [max(1, len(norm(ref[q]))) for q in span]; tot = sum(L); acc = t_a
        for q, l in zip(span, L):
            d = (t_b - t_a) * l / tot; times[q] = (acc, acc + d); acc += d
        k = j
    # micro-pauses DANS le morceau (« Si vous avez | un projet ») : le mot qui suit une pause ≥ 80 ms démarre sur la reprise du son
    a0, b0 = int(sg["t0"] * 100), int(sg["t1"] * 100); Lg = lev[a0:b0]
    if len(Lg):
        snd = Lg > max(Lg.max() - 30, -50); runs = []; st = None; quiet = 0
        for i, o in enumerate(snd):
            if o:
                if st is None: st = i
                elif quiet >= 8: runs.append((i, quiet))     # reprise après ≥ 80 ms de silence
                quiet = 0
            else: quiet += 1
        for i, quiet in runs:
            t = sg["t0"] + i / 100
            q = min(range(1, len(ref)), key=lambda q: abs(times[q][0] - t), default=None)
            # plus tôt : dès 80 ms de pause ; plus tard : seulement après une vraie pause (≥ 110 ms, pas l'occlusion d'un « d » ou
            # d'un « t » au milieu d'un mot) et de 0,3 s au plus
            # jamais plus tard : une « pause » peut être une hésitation au milieu d'un mot (« a… lourdir ») — un mot en avance passe,
            # en retard non
            ok = q is not None and t <= times[q][0] and times[q][0] - t < 0.4
            if ok and t < times[q][1] - 0.04:
                times[q] = (t, times[q][1]); times[q - 1] = (times[q - 1][0], min(times[q - 1][1], t))
    for q, w in enumerate(ref):
        s, e = times[q]; e = max(e, s + 0.06)
        words.append(dict(i=len(words), w=w, s=round(s, 3), e=round(e, 3), seg=n,
                          end=bool(re.search(r"[.?!:]»?$", w)) or q == len(ref) - 1 and sg["text"].rstrip()[-1:] in ".?!:", comma=w.endswith(",")))
# monotonie
for a, b in zip(words, words[1:]):
    if b["s"] < a["s"] + 0.04: b["s"] = round(a["s"] + 0.04, 3)
    if a["e"] > b["s"]: a["e"] = b["s"]
json.dump(words, open(f"{pub}/words.json", "w"), ensure_ascii=False, indent=0)
lines, cur = [], []
for w in words:
    cur.append(f"{w['i']}:{w['w']}@{w['s']:.2f}")
    if w["end"]: lines.append(" ".join(cur)); cur = []
if cur: lines.append(" ".join(cur))
open(f"{pub}/build/mots.txt", "w").write("\n".join(lines) + "\n")
print(f"{pub}/words.json : {len(words)} mots, {len(lines)} phrases")
