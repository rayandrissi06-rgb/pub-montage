#!/usr/bin/env python3
"""Contrôle des temps de words.json : seconde transcription (fichier entier, autre découpage) ; liste les mots dont le début
   diffère de plus de 0,22 s (ancrés sur les mots identiques). usage : work/.venv/bin/python "client Rayan/diag renov /kit_diag/mots_controle.py" <pub>"""
import difflib, json, re, sys, subprocess, os
import mlx_whisper
pub = sys.argv[1].rstrip("/"); W = json.load(open(f"{pub}/words.json"))
norm = lambda w: re.sub(r"[^a-zàâäéèêëîïôöùûüç0-9']", "", w.lower().replace("’", "'").replace("ᵉ", "e").replace("ème", "e"))
clip = f"/tmp/mc_{os.getpid()}.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{pub}/assets/voice.wav", "-ac", "1", "-ar", "16000", clip], check=True)
r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True, condition_on_previous_text=False)
H = [(w["word"].strip(), w["start"]) for s in r["segments"] for w in s.get("words", [])]
A = [norm(w["w"]) for w in W]; B = [norm(w) for w, _ in H]
out = []
for blk in difflib.SequenceMatcher(None, A, B, autojunk=False).get_matching_blocks():
    for k in range(blk.size):
        w = W[blk.a + k]; t2 = H[blk.b + k][1]
        if abs(w["s"] - t2) > 0.22: out.append(f"{w['i']}:{w['w']} words.json {w['s']:.2f} / entier {t2:.2f} ({t2 - w['s']:+.2f})")
print("\n".join(out) if out else "aucun écart > 0,22 s")
