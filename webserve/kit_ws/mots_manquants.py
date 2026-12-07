#!/usr/bin/env python3
"""Morceau du montage que Whisper a sauté (voix au haut-parleur d'un téléphone, phrase très courte) : le morceau est retranscrit
   SEUL, filtré (passe-bande + débruitage, comme un appel) et entouré de silence, avec les temps des mots ; ses mots remplacent
   ceux du même intervalle dans build/voice_whisper.json. Ensuite : kit/make_words.py <vidéo> --no-transcribe (word_fixes appliqués).
   usage (racine) : work/.venv/bin/python webserve/kit_ws/mots_manquants.py <dossier vidéo> <n° de morceau S…> [n° …]
   (vidéo 05, 2026-10-19 : « Bon, je vais le faire, on va le faire du coup » de Kalim, absent de words.json)"""
import json, subprocess, sys
import mlx_whisper
V = sys.argv[1].rstrip("/"); ids = [f"S{int(x.lstrip('S'))}" for x in sys.argv[2:]]
e = json.load(open(f"{V}/edl.json")); fps = e["fps"]; wj = f"{V}/build/voice_whisper.json"; r = json.load(open(wj))
f0 = 0; spans = {}
for s in e["segments"]:
    spans[s["id"]] = (f0 / fps, (f0 + s["frames"]) / fps); f0 += s["frames"]
for sid in ids:
    a, b = spans[sid]; tmp = f"{V}/build/manquant.wav"; PAD = 0.3
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", "16000",
                    "-af", f"highpass=f=200,lowpass=f=4000,afftdn=nr=10,adelay={int(PAD * 1000)},apad=pad_dur=0.6", tmp], check=True)
    rr = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                                condition_on_previous_text=False, temperature=0.0, verbose=None)
    new = []
    for sg in rr["segments"]:
        for w in sg["words"]:
            w["start"] = round(min(max(w["start"] - PAD + a, a), b), 3); w["end"] = round(min(max(w["end"] - PAD + a, w["start"] + 0.05), b), 3)
            w["sg"] = [a, b]
        sg["words"] = [w for w in sg["words"] if w["start"] < b]; sg["start"] = a; sg["end"] = b
        if sg["words"]: new.append(sg)
    for sg in r["segments"]:                                   # les mots déjà placés dans ce morceau (rares) sont retirés
        sg["words"] = [w for w in sg["words"] if not (a - 0.01 <= w["start"] < b - 0.01)]
    r["segments"] = [sg for sg in r["segments"] if sg["words"]] + new
    r["segments"].sort(key=lambda sg: sg["words"][0]["start"])
    print(f"{sid} ({a:.2f}-{b:.2f} s) : « {' '.join(w['word'].strip() for sg in new for w in sg['words'])} »")
json.dump(r, open(wj, "w"), ensure_ascii=False, indent=1)
