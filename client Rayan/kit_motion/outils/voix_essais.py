#!/usr/bin/env python3
"""Compare des essais de voix off FRANÇAISE générée (Epidemic Voices, voix d'artistes anglophones qui parlent français) :
   pour chaque fichier, Whisper large-v3 (sans initial_prompt) -> langue détectée seule, transcription forcée en français,
   écarts au texte, confiance moyenne (avg_logprob : plus elle est haute, plus le français est « naturel » pour Whisper ;
   un accent marqué la fait baisser), débit (mots/min).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/outils/voix_essais.py" <texte.txt> <voix1.mp3> [voix2 …]"""
import difflib, re, sys, unicodedata
import mlx_whisper
M = "mlx-community/whisper-large-v3-mlx"
def norm(x):
    x = unicodedata.normalize("NFD", x.lower().replace("’", "'"))
    x = "".join(c for c in x if unicodedata.category(c) != "Mn")
    x = x.replace("48", "quarante-huit").replace("t&t", "t et t")
    return re.sub(r"[^a-z0-9' ]", " ", x.replace("-", " ").replace("'", " ")).split()
att = norm(open(sys.argv[1]).read())
rows = []
for f in sys.argv[2:]:
    d = mlx_whisper.transcribe(f, path_or_hf_repo=M, condition_on_previous_text=False)
    r = mlx_whisper.transcribe(f, path_or_hf_repo=M, language="fr", condition_on_previous_text=False, word_timestamps=True)
    W = [w for s in r["segments"] for w in s["words"]]
    ent = norm(r["text"])
    sm = difflib.SequenceMatcher(None, att, ent, autojunk=False)
    err = sum(max(a1 - a0, b1 - b0) for op, a0, a1, b0, b1 in sm.get_opcodes() if op != "equal")
    ec = [f"{' '.join(att[a0:a1])} -> {' '.join(ent[b0:b1])}" for op, a0, a1, b0, b1 in sm.get_opcodes() if op != "equal"]
    lp = sum(s["avg_logprob"] for s in r["segments"]) / max(1, len(r["segments"]))
    wpm = 60 * len(W) / max(0.1, W[-1]["end"] - W[0]["start"])
    rows.append((lp, f.split("/")[-1], d.get("language"), err, wpm, ec))
for lp, n, lang, err, wpm, ec in sorted(rows, reverse=True):
    print(f"{n:22s} langue détectée {lang}  confiance {lp:6.3f}  erreurs {err:2d}  {wpm:4.0f} mots/min  {'; '.join(ec)}")
