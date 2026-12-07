#!/usr/bin/env python3
"""Contrôle du niveau de la musique d'une pub AVANT d'exporter : écart médian voix / musique pendant la parole (cible : 15 dB sous la
   voix pour une musique énergique, 17-18 dB pour une musique « pas trop prenante »), et niveau avant / après le temps fort.
   usage: music_check.py <ad_dir> <temps_fort_s> <fichier>:<temps_du_morceau_calé_sur_le_temps_fort>:<under_voice_db> [...]"""
import sys, subprocess, json, numpy as np
sys.path.insert(0, "kit"); import musicbed as M
SR = 48000; ad, drop = sys.argv[1], float(sys.argv[2])
edl = json.load(open(f"{ad}/edl.json")); dur = sum(s["frames"] for s in edl["segments"]) / edl["fps"]
r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{ad}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
v = np.frombuffer(r.stdout, np.float32).astype(np.float64); n = int(0.05 * SR)
for spec in sys.argv[3:]:
    tr, at, u = spec.rsplit(":", 2)
    b = M.bed(v, dur, tr, float(at) - drop, under_voice_db=float(u)).mean(1); m = min(len(v), len(b)) // n
    ve = 20 * np.log10(np.sqrt((v[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-12); be = 20 * np.log10(np.sqrt((b[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-12)
    sp = ve > ve.max() - 20
    def lv(t0, t1): return 20 * np.log10(np.sqrt((b[int(t0 * SR):int(t1 * SR)] ** 2).mean()) + 1e-12)
    w0, w1 = int(drop / 0.05), int((drop + 3) / 0.05)
    print(f"{tr.split('/')[-1][:34]:34} u={u:>4}  musique sous la voix : médiane {np.median(ve[sp] - be[sp]):5.1f} dB, sur le temps fort {np.median((ve[w0:w1] - be[w0:w1])[sp[w0:w1]]):5.1f} dB"
          f" | niveau 0-5 s {lv(0, 5):6.1f}, avant {lv(drop - 1.5, drop):6.1f}, après {lv(drop, drop + 1.5):6.1f}, fin {lv(dur - 3, dur):6.1f} dBFS")
