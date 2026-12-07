"""Découpe une plage du micro (temps de la transcription de session) à chaque silence et transcrit chaque bout SEUL (Whisper
   large-v3) : une reprise que Whisper efface dans une transcription d'ensemble réapparaît dans son bout.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/bouts.py" t0-t1 [t0-t1 …] [--seuil -55] [--sil 0.12]"""
import fcntl, os, sys, wave
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
seuil = float(sys.argv[sys.argv.index("--seuil") + 1]) if "--seuil" in sys.argv else -55.0
sil = float(sys.argv[sys.argv.index("--sil") + 1]) if "--sil" in sys.argv else 0.12
args = [a for a in args if a not in (str(seuil), str(sil)) and "-" in a[1:]]
w = wave.open(f"{D}/travail/audio/micro16k.wav"); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
hop = sr // 100; m = len(x) // hop
L = 20 * np.log10(np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9)
lock = open(f"{D}/travail/.etape_lourde.lock", "w"); fcntl.flock(lock, fcntl.LOCK_EX)
import mlx_whisper
for spec in args:
    a, b = map(float, spec.split("-")); i0, i1 = int(a * 100), int(b * 100)
    on = L[i0:i1] > seuil; segs, k = [], 0
    while k < len(on):
        if on[k]:
            j, gap, last = k, 0, k
            while j < len(on) and gap < sil * 100:
                if on[j]: last, gap = j, 0
                else: gap += 1
                j += 1
            if last + 1 - k >= 6: segs.append(((i0 + k) / 100, (i0 + last + 1) / 100))
            k = j
        else: k += 1
    print(f"== {spec}", flush=True)
    for s, e in segs:
        clip = x[int((s - 0.06) * sr):int((e + 0.08) * sr)]
        r = mlx_whisper.transcribe(clip, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                                   condition_on_previous_text=False, temperature=0.0)
        pk = L[int(s * 100):int(e * 100)].max()
        print(f"  {s:8.2f}-{e:8.2f} ({e - s:4.2f}s, crête {pk:5.1f} dB)  {r['text'].strip()}", flush=True)
