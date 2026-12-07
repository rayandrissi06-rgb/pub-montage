#!/usr/bin/env python3
"""Retire la RÉVERB / l'écho de pièce d'une voix enregistrée (17/11, TGC JF Toiture : « on entend grave un genre d'écho, l'endroit où
   j'ai enregistré était comme ça »). Modèle : Mel-Band Roformer MONO d'anvuew (dereverb_mel_band_roformer_mono_anvuew.ckpt) via
   audio-separator, dans son PROPRE venv (work/outils/dereverb/venv, qui lit les paquets du venv partagé sans jamais y écrire).
   - la version stéréo du même modèle ne retire RIEN sur une voix mono (canaux identiques : il cherche une réverb décorrélée) ;
   - UVR-DeEcho-DeReverb (VR) retire moitié moins de traîne (essai du 17/11 : −4 à −10 dB contre −7 à −17 dB).
   Sortie = même durée, même cadence (48 kHz mono), décalage 0 échantillon vérifié : les bornes des morceaux (mesurées sur le rush
   d'origine / débruité) restent valables. À brancher dans voix.json par la clé « son » (kit_diag/voix.py), sans toucher à « src ».
   usage : work/outils/dereverb/venv/bin/python work/outils/dereverb/sans_reverb.py <voix.wav|m4a> [<sortie.wav>]
           (défaut : <même dossier>/<nom>_sansreverb.wav)"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf, soxr

ICI = os.path.dirname(os.path.abspath(__file__))
MODELE = "dereverb_mel_band_roformer_mono_anvuew.ckpt"
src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + "_sansreverb.wav"
tmp = tempfile.mkdtemp(prefix="sansreverb_")
# rééchantillonnage soxr (bibliothèque Python : le ffmpeg de la machine n'a pas soxr), phase linéaire, retard compensé
ref = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                                   capture_output=True, check=True).stdout, np.float32).astype(np.float64)
sf.write(f"{tmp}/in.wav", soxr.resample(ref, 48000, 44100, quality="VHQ"), 44100, subtype="FLOAT")

from audio_separator.separator import Separator
s = Separator(model_file_dir=f"{ICI}/models", output_dir=tmp, output_format="WAV")
s.load_model(model_filename=MODELE)
files = s.separate(f"{tmp}/in.wav")
dry = next(os.path.join(tmp, f) for f in files if "(noreverb)" in f)
d, _ = sf.read(dry); d = d.mean(1) if d.ndim > 1 else d
y = soxr.resample(d, 44100, 48000, quality="VHQ"); sr = 48000

# contrôle : même longueur et décalage nul contre l'original (corrélation sur 3 passages parlés)
n = len(ref)
if len(y) < n: y = np.concatenate([y, np.zeros(n - len(y))])
y = y[:n]
fr = lambda z: 10 * np.log10((z[:len(z) // 480 * 480].reshape(-1, 480) ** 2).mean(1) + 1e-12)
F = fr(ref); loud = np.argsort(F)[::-1]
lags = []
for c in loud[:: max(1, len(loud) // 50)][:3]:
    a = max(0, c * 480 - 48000); b = min(n, a + 96000)
    if b - a < 48000: continue
    cc = np.correlate(y[a + 300:b - 300], ref[a:b], "valid"); lags.append(int(np.argmax(cc)) - 300)
if any(abs(l) > 1 for l in lags): sys.exit(f"⚠ décalage {lags} échantillons : sortie refusée")
sf.write(out, y, 48000, subtype="PCM_16")
Fy = fr(y); sp = F > np.percentile(F, 90) - 15
print(f"-> {out}  {n / 48000:.2f} s, décalage {lags} éch. ; parole {np.median(Fy[sp] - F[sp]):+.1f} dB ; "
      f"fond (p10) {np.percentile(F, 10):.1f} -> {np.percentile(Fy, 10):.1f} dB")
subprocess.run(["rm", "-rf", tmp])
