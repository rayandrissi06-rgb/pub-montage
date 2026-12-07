#!/usr/bin/env python3
"""Contrôle de la fin d'un export : durée, fin du dernier mot, tenue, enveloppe des 2 dernières s (dB par 100 ms). usage : fin_export.py <pub> <export.mp4>"""
import subprocess, sys, json, numpy as np
A, f = sys.argv[1], sys.argv[2]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{A}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
d = len(x) / 16000; env = np.array([20 * np.log10(np.sqrt(np.mean(v[i:i + 160] ** 2)) + 1e-9) for i in range(0, len(v) - 160, 160)])
last = np.where(env > np.percentile(env, 99.5) - 30)[0][-1] * 0.01
seg = x[int((d - 2) * 16000):]
print(f"{f.split('/')[-1]} : durée {d:.2f} s, parole finie à {last:.2f} s, tenue {d - last:.2f} s ; fin (dB/100 ms) :",
      " ".join(f"{20 * np.log10(np.sqrt(np.mean(seg[i:i + 1600] ** 2)) + 1e-9):.0f}" for i in range(0, len(seg) - 1599, 1600)))
