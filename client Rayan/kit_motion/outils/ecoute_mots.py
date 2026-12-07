#!/usr/bin/env python3
"""Écoute isolée (par Whisper) d'un passage de la voix montée autour de mots signalés (reprise, doublon, mot en plus) — pour
   trancher une alerte avant de l'écarter (règle de tous les projets : aucune alerte écartée sans écoute isolée).
   Pour chaque indice i : texte attendu (mots i-4 … i+4), puis transcription du passage entier, de sa 1re moitié seule, de sa 2de
   moitié seule (une répétition fusionnée par Whisper sur le passage entier réapparaît en général dans une moitié).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/outils/ecoute_mots.py" <pub> i1 i2 …"""
import json, subprocess, sys, tempfile
import mlx_whisper
pub = sys.argv[1].rstrip("/"); W = json.load(open(f"{pub}/words.json")); V = f"{pub}/assets/voice.wav"
def tr(a, b):
    t = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", V, "-ac", "1", "-ar", "16000", "-af", "adelay=300,apad=pad_dur=0.5", t], check=True)
    return mlx_whisper.transcribe(t, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False)["text"].strip()
for i in map(int, sys.argv[2:]):
    a0, a1 = max(0, i - 4), min(len(W) - 1, i + 4)
    s, e, m = W[a0]["s"] - 0.05, W[a1]["e"] + 0.12, W[i]["s"]
    print(f"--- mot {i} « {W[i]['w']} » ({m:.2f} s) attendu : {' '.join(w['w'] for w in W[a0:a1 + 1])}")
    print(f"    entier : {tr(s, e)}")
    print(f"    avant  : {tr(s, W[i]['e'] + 0.08)}")
    print(f"    après  : {tr(W[i]['s'] - 0.08, e)}")
