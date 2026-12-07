"""Transcrit une longue session par passages de parole (chaque passage seul : Whisper ne dérive pas et n'invente rien
dans les silences). Usage (depuis la racine du projet) :
  work/.venv/bin/python "client jordan webserve/outils/transcrire_groupes.py" <audio 16 kHz.wav> <sortie.json> [modèle]
Sortie : [{"g", "t0", "t1", "text", "words": [{"w", "s", "e", "p"}]}] en temps absolus du rush."""
import sys, json, os, time, wave
import numpy as np
import mlx_whisper

src, dst = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "mlx-community/whisper-large-v3-mlx"

w = wave.open(src); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
h = int(sr * 0.1); n = len(x) // h
e = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
sp = e > -55
blocks, i = [], 0
while i < n:
    if sp[i]:
        j = i
        while j < n and sp[j]: j += 1
        blocks.append([i / 10, j / 10]); i = j
    else:
        i += 1
groups = []
for b in blocks:                      # passages séparés par > 4 s de silence
    if groups and b[0] - groups[-1][1] < 4: groups[-1][1] = b[1]
    else: groups.append(list(b))
groups = [g for g in groups if g[1] - g[0] >= 0.5]

done = {}
if os.path.exists(dst):
    for r in json.load(open(dst)): done[(r["t0"], r["t1"])] = r
out = []
t_start = time.time()
for k, (a, b) in enumerate(groups):
    t0, t1 = max(0.0, a - 0.4), min(len(x) / sr, b + 0.5)
    t0, t1 = round(t0, 2), round(t1, 2)
    if (t0, t1) in done:
        out.append(done[(t0, t1)]); continue
    clip = x[int(t0 * sr):int(t1 * sr)]
    r = mlx_whisper.transcribe(clip, path_or_hf_repo=model, language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0, verbose=None)
    words = [{"w": wd["word"].strip(), "s": round(t0 + wd["start"], 2), "e": round(t0 + wd["end"], 2),
              "p": round(wd.get("probability", 0), 2)} for s in r["segments"] for wd in s.get("words", [])]
    out.append({"g": k, "t0": t0, "t1": t1, "text": r["text"].strip(), "words": words})
    json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
    m, s = divmod(t0, 60)
    print(f"{k:3d} {int(m):2d}:{s:04.1f} ({t1 - t0:5.1f}s) {r['text'].strip()[:150]}", flush=True)
json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
print(f"fini : {len(out)} passages en {time.time() - t_start:.0f} s", flush=True)
