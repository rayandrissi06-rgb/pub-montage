#!/usr/bin/env python3
"""Après retoucher.py --retirer : repose les MOTS (sous-titres) autour de chaque coupe, d'après la nouvelle voix.
   Quand on retire une reprise, Whisper n'avait noté les mots répétés qu'une fois, souvent sur la prise qu'on enlève : la phrase
   gardée perdrait ses sous-titres. Ici le TEXTE reste celui d'origine (orthographe, ponctuation, « 91% », « show up » : rien n'est
   réécrit) ; on remet les mots retirés à la coupe (ils sont redits juste après) et on ne prend à la transcription que les INSTANTS
   (alignement mot à mot ; un mot non reconnu est placé entre ses voisins).
   Les coupes viennent de edl["retouches"] (écrit par retoucher.py). Affiche avant / après pour relecture.
   usage (racine) : work/.venv/bin/python webserve/kit_ws/recaler_mots.py <dossier vidéo>"""
import json, re, subprocess, sys, difflib, os
import mlx_whisper
V = sys.argv[1].rstrip("/")
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json"))
norm = lambda x: re.sub(r"[^a-z0-9à-ü]", "", x.lower().replace("’", "'").replace("%", "pourcent"))
todo = [r for r in e.get("retouches", []) if not r["recale"] and r["mots_retires"]]
for r in sorted(todo, key=lambda r: -r["coupe"]):
    c = r["coupe"]
    ic = next((k for k, w in enumerate(W) if w["s"] >= c - 0.01), len(W))
    i0 = max(0, ic - 2); i1 = min(len(W), ic + 6)
    E = [dict(w) for w in W[i0:ic]] + [{"w": t, "s": None, "e": None} for t in r["mots_retires"]] + [dict(w) for w in W[ic:i1]]
    a = (W[i0]["s"] if i0 < len(W) else c) - 0.05; b = (W[i1 - 1]["e"] if i1 > 0 else c) + 0.08
    clip = f"/tmp/recal_{os.getpid()}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", "16000",
                    "-af", "adelay=300|300,apad=pad_dur=0.5", clip], check=True)
    res = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                                 condition_on_previous_text=False)
    H = []
    for s in res["segments"]:
        for h in s["words"]:
            t = h["word"].strip(); st, en = a - 0.3 + h["start"], a - 0.3 + h["end"]
            if H and (t.startswith("'") or t.startswith("-")): H[-1] = (H[-1][0] + t, H[-1][1], en)     # « c » + « 'est » -> « c'est »
            elif norm(t): H.append((t, st, en))
    en_, hn = [norm(w["w"]) for w in E], [norm(h[0]) for h in H]
    sm = difflib.SequenceMatcher(None, en_, hn, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            E[blk.a + k]["s"], E[blk.a + k]["e"] = round(H[blk.b + k][1], 3), round(H[blk.b + k][2], 3)
    # mots non reconnus : répartis entre les voisins reconnus (les mots d'avant la coupe gardent leur place s'ils n'ont pas bougé)
    for k, w in enumerate(E):
        if w["s"] is None or (k < ic - i0 and w["s"] is not None and abs(w["s"] - W[i0 + k]["s"]) > 0.6):
            if k < ic - i0: w["s"], w["e"] = W[i0 + k]["s"], W[i0 + k]["e"]
    k = 0
    while k < len(E):
        if E[k]["s"] is None:
            j = k
            while j < len(E) and E[j]["s"] is None: j += 1
            lo = E[k - 1]["e"] if k else a; hi = E[j]["s"] if j < len(E) else b
            n = j - k; step = max(0.06, (hi - lo) / n)
            for m in range(n): E[k + m]["s"] = round(lo + m * step, 3); E[k + m]["e"] = round(lo + (m + 1) * step, 3)
            k = j
        else: k += 1
    for x, y in zip(E, E[1:]):                                    # ordre et chevauchements
        if y["s"] < x["s"]: y["s"] = x["s"] + 0.05
        if x["e"] > y["s"]: x["e"] = y["s"]
    print(f"coupe {c:7.2f}  avant : " + " ".join(f"{w['w']}@{w['s']:.2f}" for w in W[i0:i1]))
    print(f"               après : " + " ".join(f"{w['w']}@{w['s']:.2f}" for w in E))
    print(f"               entendu : " + " ".join(f"{h[0]}@{h[1]:.2f}" for h in H))
    W = W[:i0] + E + W[i1:]; r["recale"] = True
    # plan.py : retoucher.py avait renuméroté les plans de coupe sans les mots retirés ; on vient de les remettre -> +n après la coupe
    n_ins = len(r["mots_retires"]); plan = open(f"{V}/plan.py").read()
    plan = re.sub(r"BR\((\d+), (\d+),", lambda m: "BR({}, {},".format(*(int(x) + n_ins if int(x) >= ic else int(x) for x in m.groups())), plan)
    open(f"{V}/plan.py", "w").write(plan)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=1)
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(W)} mots")
