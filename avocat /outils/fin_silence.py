#!/usr/bin/env python3
"""Tient le carton de fin (logo, nom de l'avocate, bouton) un peu après la dernière phrase : ajoute N secondes de silence à la fin
   de <pub>/assets/voice.wav et allonge la durée de build/voix_segments.json (les mots ne bougent pas). Une seule fois : la durée
   d'origine est gardée dans voix_segments.json (« dur_voix ») ; relancer remplace l'ajout précédent.
   usage (racine) : work/.venv/bin/python "avocat /outils/fin_silence.py" <pub> [1.3]"""
import json, subprocess, sys, os
pub = sys.argv[1].rstrip("/"); n = float(sys.argv[2]) if len(sys.argv) > 2 else 1.3
seg = json.load(open(f"{pub}/build/voix_segments.json"))
d0 = seg.get("dur_voix", seg["dur"])
src = f"{pub}/assets/voice.wav"; tmp = f"{pub}/build/voice_tmp.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atrim=0:{d0},apad=whole_dur={d0 + n}", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "1", tmp], check=True)
os.replace(tmp, src)
seg["dur_voix"] = d0; seg["dur"] = round(d0 + n, 3)
json.dump(seg, open(f"{pub}/build/voix_segments.json", "w"), ensure_ascii=False, indent=1)
print(f"{pub} : voix {d0:.2f} s + {n:.1f} s de silence = {d0 + n:.2f} s")
