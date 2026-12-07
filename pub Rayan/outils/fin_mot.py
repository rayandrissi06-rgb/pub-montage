#!/usr/bin/env python3
"""Vraie fin du DERNIER MOT d'une pub (20/11) : mesurée sur la voix montée débruitée (DeepFilterNet, silence = voix − 40 dB) — Whisper
   étire le dernier mot jusqu'à 0,9 s dans la tenue finale, et la musique s'éteint à fin du dernier mot + 0,4 s (musiques.py : FADE).
   usage : fin_mot.py <pub> [--appliquer]   (--appliquer : words.json, dernier mot e = vraie fin + 0,03 ; edl.json fin_voix)"""
import json, os, subprocess, sys, tempfile
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A = sys.argv[1].rstrip("/")
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/build/voice_raw.wav", "-ac", "1", "-ar", "48000", "-af", "volume=-3dB", "-c:a", "pcm_s16le", f"{tmp}/v.wav"], check=True)
    subprocess.run([f"{ROOT}/work/outils/deepfilter/deep-filter", "-D", "-o", f"{tmp}/o", f"{tmp}/v.wav"], capture_output=True, check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{tmp}/o/v.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
n = len(x) // 160; L = 20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)
WJ = json.load(open(f"{A}/words.json")); W = WJ["words"] if isinstance(WJ, dict) else WJ
s0 = W[-1]["s"]; i0 = int(s0 * 100); ref = max(np.percentile(L[max(0, i0 - 120):i0 + 120], 95), np.percentile(L, 95) - 12)
# élans après le début du dernier mot ; on garde ceux qui commencent avant s + 0,3 s… puis ceux qui s'y enchaînent (< 60 ms)
k = i0; fin = None
while k < n:
    if L[k] >= ref - 40: fin = k + 1; k += 1; continue
    j = k
    while j < n and L[j] < ref - 40: j += 1
    if j >= n or (j - k) >= 6 and j * 0.01 > s0 + 0.3: break
    k = j
fin = (fin or i0) * 0.01
e = json.load(open(f"{A}/edl.json")); dur = sum(s["frames"] for s in e["segments"]) / 30
print(f"{A} : « {W[-1]['w']} » {W[-1]['s']:.2f}-{W[-1]['e']:.2f} (words.json) ; vraie fin {fin:.2f} ; vidéo {dur:.2f} (tenue {dur - fin:.2f} s)")
if "--appliquer" in sys.argv:
    W[-1]["e"] = round(max(fin + 0.03, W[-1]["s"] + 0.1), 3); e["fin_voix"] = W[-1]["e"]
    json.dump(WJ, open(f"{A}/words.json", "w"), ensure_ascii=False, indent=1); json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("  -> dernier mot e =", W[-1]["e"])
