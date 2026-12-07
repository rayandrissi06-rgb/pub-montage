#!/usr/bin/env python3
"""Écran de fin tenu ≈ 1,1 s après le dernier mot (règle « pas de fondu sonore moche », 2026-11-04 : la vidéo coupait 0,5-0,8 s
   après le dernier mot). voix_ia.py laisse 0,8 s de silence après la voix : on complète assets/voice.wav par du silence et on
   met à jour build/voix_segments.json (dur), lus par compose.py et export.py. Sans effet si la voix est déjà assez longue.
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/outils/fin_tenue.py" "client Rayan/BT services/pubs/<pub>" [tenue=1.1]   (chemin complet de la pub)"""
import json, sys, wave
pub = sys.argv[1].rstrip("/"); TENUE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.1
words = json.load(open(f"{pub}/words.json")); seg = json.load(open(f"{pub}/build/voix_segments.json"))
fin = words[-1]["e"] + TENUE
with wave.open(f"{pub}/assets/voice.wav", "rb") as w:
    p = w.getparams(); data = w.readframes(p.nframes)
dur = p.nframes / p.framerate
if dur + 1e-3 >= fin:
    print(f"{pub} : voix {dur:.3f} s, dernier mot {words[-1]['e']:.3f} s -> déjà {dur - words[-1]['e']:.2f} s de tenue"); sys.exit()
ajout = int(round((fin - dur) * p.framerate))
with wave.open(f"{pub}/assets/voice.wav", "wb") as w:
    w.setparams(p); w.writeframes(data + b"\x00" * ajout * p.sampwidth * p.nchannels)
seg["dur"] = round((p.nframes + ajout) / p.framerate, 4)
json.dump(seg, open(f"{pub}/build/voix_segments.json", "w"), ensure_ascii=False, indent=1)
print(f"{pub} : voix {dur:.3f} -> {seg['dur']:.3f} s (dernier mot {words[-1]['e']:.3f} s, tenue {seg['dur'] - words[-1]['e']:.2f} s)")
