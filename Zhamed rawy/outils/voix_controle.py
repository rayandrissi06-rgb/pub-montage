#!/usr/bin/env python3
"""Contrôle d'une voix off générée (Epidemic Voices) contre le texte attendu.
   Pour chaque fichier : transcription Whisper large-v3 mot à mot (anglais, SANS initial_prompt), écarts au texte
   (noms propres compris : « Khamash » ≠ « Hamas », « Kart » ≠ « Cart »), débit (mots/min), pauses entre phrases,
   niveau (LUFS intégré, crête) et blancs en tête / en queue.
   usage (racine) : work/.venv/bin/python "Zhamed rawy/outils/voix_controle.py" <texte.txt> <voix1.mp3> [voix2.mp3 …]
   -> affiche le rapport et écrit <voix>.words.json à côté de chaque voix"""
import json, re, subprocess, sys, difflib
import mlx_whisper

norm = lambda x: re.sub(r"[^a-z0-9' ]", " ", x.lower().replace("’", "'").replace("—", " ").replace("-", " ")).split()
NUM = {"20": "twenty", "3": "three"}

def niveau(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1]; peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)[-1]
    return float(lufs), float(peak)

texte = open(sys.argv[1]).read()
attendu = norm(texte)
for f in sys.argv[2:]:
    r = mlx_whisper.transcribe(f, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="en",
                               condition_on_previous_text=False, word_timestamps=True)
    W = [{"w": w["word"].strip(), "s": round(w["start"], 3), "e": round(w["end"], 3)} for s in r["segments"] for w in s["words"]]
    json.dump(W, open(re.sub(r"\.\w+$", ".words.json", f), "w"), indent=1, ensure_ascii=False)
    entendu = [NUM.get(x, x) for x in norm(" ".join(w["w"] for w in W))]
    ecarts = [(op, " ".join(attendu[a:b]), " ".join(entendu[c:d]))
              for op, a, b, c, d in difflib.SequenceMatcher(None, attendu, entendu, autojunk=False).get_opcodes() if op != "equal"]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                               capture_output=True, text=True).stdout)
    parle = W[-1]["e"] - W[0]["s"]
    pauses = [(W[i]["w"], round(W[i + 1]["s"] - W[i]["e"], 2)) for i in range(len(W) - 1) if re.search(r"[.,—…:]$", W[i]["w"])]
    lufs, peak = niveau(f)
    print(f"\n=== {f.split('/')[-1]}  ({dur:.1f} s, {len(W)} mots, {60 * len(W) / parle:.0f} mots/min, "
          f"{lufs:.1f} LUFS, crête {peak:.1f} dBFS, blanc tête {W[0]['s']:.2f} s / queue {dur - W[-1]['e']:.2f} s)")
    print("  entendu :", " ".join(w["w"] for w in W))
    print("  écarts  :", ecarts if ecarts else "aucun")
    print("  pauses  :", "  ".join(f"{w}{p}" for w, p in pauses))
