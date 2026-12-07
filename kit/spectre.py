"""Spectre d'un passage audio, 20 ms par ligne : niveau, centre de gravité, part d'aigus (> 3 kHz) — commun à tous les clients.
   Pour savoir QUEL son est où quand Whisper se trompe d'ordre, de temps ou double un mot : « f / s / z / ch » = attaque aiguë
   (> 3 kHz), voyelles (« ok », « euh », « a ») = graves ; un creux bref au milieu d'un mot = la fermeture d'un « t / p / k ».
   (valeur tablette 2026-10-20 : « physiques » pris pour un « ok » ; « extrêmement » cru doublé.)
   python3 kit/spectre.py <fichier.wav> 17.9 19.5"""
import sys, wave, numpy as np
path, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
w = wave.open(path); sr = w.getframerate(); ch = w.getnchannels()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
if ch > 1: x = x.reshape(-1, ch).mean(axis=1)
ref = np.percentile(np.abs(x), 99.9); N = int(0.02 * sr); win = np.hanning(N); f = np.fft.rfftfreq(1024, 1 / sr)
for k in range(int((b - a) / 0.02)):
    t = a + k * 0.02; i = int(round(t * sr)); seg = x[i:i + N]
    if len(seg) < N: break
    seg = seg * win; lvl = 20 * np.log10(np.sqrt(np.mean(seg ** 2)) / ref + 1e-9)
    if lvl < -45: print(f"{t:.2f}  —"); continue
    S = np.abs(np.fft.rfft(seg, 1024)); c = (S * f).sum() / (S.sum() + 1e-9); hf = S[f > 3000].sum() / (S.sum() + 1e-9)
    print(f"{t:.2f} niv {lvl:4.0f}  centre {c:5.0f} Hz  aigus {hf:4.2f} {'#' * int(hf * 20)}")
