#!/usr/bin/env python3
"""Mots de la pub = le TEXTE DU SCRIPT (mot pour mot, orthographe juste : Khamash, Kart, Istituto…) avec les TEMPS de la voix.
   La voix off est générée à partir du script : on aligne les mots du script sur les mots entendus par Whisper (large-v3,
   horodatage par mot) ; Whisper sert seulement pour les temps (il écrit « Karmash », « Cart Group », « 20 »…).
   Un mot du script que Whisper n'a pas entendu reçoit un temps interpolé et est signalé (à vérifier à l'écoute isolée).
   Les numéros de mots sont donc les mêmes quelle que soit la voix : changer de voix = relancer ce script, plan.py ne bouge pas.
   usage (racine) : work/.venv/bin/python "Zhamed rawy/kit_rawi/mots_script.py" <pub> <voix.wav> <texte.txt> [whisper.words.json]
   -> <pub>/words.json  (+ liste « indice:mot@temps » imprimée, phrase par phrase)"""
import difflib, json, os, re, sys

pub, voix, texte = sys.argv[1:4]
wj = sys.argv[4] if len(sys.argv) > 4 else None


def norm(w):
    w = w.lower().replace("’", "'")
    w = {"20": "twenty", "3": "three", "kark": "kart", "cart": "kart", "karmash": "khamash", "kamash": "khamash"}.get(re.sub(r"[^a-z0-9']", "", w), w)
    return re.sub(r"[^a-z0-9']", "", w)


script = [t for t in open(texte).read().split() if re.search(r"[A-Za-z0-9]", t)]          # « — » seul n'est pas un mot
if wj and os.path.exists(wj):
    heard = json.load(open(wj))
else:
    import mlx_whisper
    r = mlx_whisper.transcribe(voix, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="en",
                               word_timestamps=True, condition_on_previous_text=False)
    heard = [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for s in r["segments"] for w in s["words"]]
# Whisper coupe « award-winning » en « award » + « -winning » : on recolle les morceaux qui commencent par un tiret
h = []
for w in heard:
    if h and w["w"].startswith("-"): h[-1] = dict(h[-1], w=h[-1]["w"] + w["w"], e=w["e"])
    else: h.append(dict(w))

A, B = [norm(w) for w in script], [norm(w["w"]) for w in h]
out = [None] * len(script); notes = []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
    if op == "equal":
        for k in range(i2 - i1): out[i1 + k] = (h[j1 + k]["s"], h[j1 + k]["e"])
    elif op == "replace":
        if i2 - i1 == j2 - j1:
            for k in range(i2 - i1): out[i1 + k] = (h[j1 + k]["s"], h[j1 + k]["e"])
        else:                                  # répartit la plage entendue sur les mots du script, au prorata des lettres
            s0, e0 = h[j1]["s"], h[j2 - 1]["e"]; L = [len(A[i]) + 1 for i in range(i1, i2)]; acc = 0
            for k, i in enumerate(range(i1, i2)):
                a = s0 + (e0 - s0) * acc / sum(L); acc += L[k]; out[i] = (round(a, 3), round(s0 + (e0 - s0) * acc / sum(L), 3))
        notes.append(f"  script « {' '.join(script[i1:i2])} »  ~  entendu « {' '.join(w['w'] for w in h[j1:j2])} »")
    elif op == "delete":
        notes.append(f"  ⚠ NON ENTENDU : « {' '.join(script[i1:i2])} » (temps interpolé — vérifier à l'écoute isolée)")
    elif op == "insert":
        notes.append(f"  en trop chez Whisper (ignoré) : « {' '.join(w['w'] for w in h[j1:j2])} » à {h[j1]['s']:.2f} s")
for i in range(len(out)):                      # mots non entendus : entre le précédent et le suivant
    if out[i] is None:
        p = next((out[k][1] for k in range(i - 1, -1, -1) if out[k]), 0.0)
        n = next((out[k][0] for k in range(i + 1, len(out)) if out[k]), p + 0.3)
        out[i] = (round(p, 3), round(max(n, p + 0.05), 3))
words = [{"w": w, "s": s, "e": e} for w, (s, e) in zip(script, out)]
for a, b in zip(words, words[1:]):              # jamais de chevauchement
    if a["e"] > b["s"]: a["e"] = b["s"]
os.makedirs(pub, exist_ok=True)
json.dump(words, open(f"{pub}/words.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(words)} mots -> {pub}/words.json ; écarts Whisper / script :")
print("\n".join(notes) or "  aucun")
line = []
for i, w in enumerate(words):
    line.append(f"{i}:{w['w']}@{w['s']:.2f}")
    if re.search(r"[.…]$", w["w"]): print("  " + " ".join(line)); line = []
if line: print("  " + " ".join(line))
