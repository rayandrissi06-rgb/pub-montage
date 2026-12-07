#!/usr/bin/env python3
"""Choix forcé : log-probabilité (Whisper, décodage forcé) de deux textes candidats pour un même passage audio.
   Δ = logP(texte A) − logP(texte B) ; > 0 : l'audio penche pour A. usage : choix_force.py <libellé>|<audio>|t0|t1|<texte A>|<texte B> …
   Mode d'emploi (06/11, « réfection » / « réflexion ») : mettre un TÉMOIN sûr (le mot bien dit ailleurs dans le rush) et mesurer l'a priori
   du modèle sur du bruit sans voix (ffmpeg anoisesrc) avec les mêmes textes ; comparer Δ − a priori des prises à celui du témoin."""
import os, sys, subprocess, numpy as np
os.environ["HF_HUB_OFFLINE"] = "1"
import mlx.core as mx
from mlx_whisper.load_models import load_model
from mlx_whisper.audio import log_mel_spectrogram, pad_or_trim, N_FRAMES
from mlx_whisper.tokenizer import get_tokenizer
for rep in ("mlx-community/whisper-large-v3-mlx", "mlx-community/whisper-medium-mlx"):
    m = load_model(rep); tk = get_tokenizer(m.is_multilingual, num_languages=m.num_languages, language="fr", task="transcribe")
    print("==", rep.split("/")[1])
    for arg in sys.argv[1:]:
        lab, src, a, b, ta, tb = arg.split("|")
        x = subprocess.run(["ffmpeg", "-v", "error", "-ss", a, "-to", b, "-i", src, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                           capture_output=True, check=True).stdout
        y = mx.array(np.frombuffer(x, np.float32).copy())
        mel = pad_or_trim(log_mel_spectrogram(y, n_mels=m.dims.n_mels), N_FRAMES, axis=-2)[None].astype(mx.float16)
        feat = m.embed_audio(mel); sot = list(tk.sot_sequence_including_notimestamps)
        def score(t):
            seq = sot + tk.encode(" " + t.strip()) + [tk.eot]
            lg = m.logits(mx.array([seq[:-1]]), feat)[0].astype(mx.float32)
            lp = lg - mx.logsumexp(lg, axis=-1, keepdims=True)
            return float(sum(lp[i, seq[i + 1]].item() for i in range(len(sot) - 1, len(seq) - 1)))
        sa, sb = score(ta), score(tb)
        print(f"   {lab:34s} Δ = {sa - sb:+7.2f}   ({ta.split()[1] if len(ta.split())>1 else ta} {sa:.2f} / {sb:.2f})", flush=True)
