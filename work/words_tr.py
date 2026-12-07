import sys, subprocess, numpy as np
sys.path.insert(0, "work")
from vad import load, env_db
import mlx_whisper
args = sys.argv[1:]
for k in range(0, len(args), 3):
    n, a, b = args[k], float(args[k + 1]), float(args[k + 2])
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",f"work/audio/{n}.wav","work/blk/tmp.wav"],check=True)
    r = mlx_whisper.transcribe("work/blk/tmp.wav", path_or_hf_repo="work/models/medium-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0, verbose=None)
    x, sr = load(f"work/audio/{n}.wav"); e, win = env_db(x, sr); ref = np.percentile(e, 99.5)
    print(f"== {n} [{a}-{b}]")
    print("  ", " ".join(f"{w['word'].strip()}@{a + w['start']:.2f}" for s in r["segments"] for w in s["words"]))
    # creux d'énergie (silences > 80 ms) dans la zone, pour placer les coupes
    i0, i1 = int(a / win), int(b / win); seg = e[i0:i1] - ref; low = seg < -38; dips = []; j = 0
    while j < len(low):
        if low[j]:
            k2 = j
            while k2 < len(low) and low[k2]: k2 += 1
            if (k2 - j) * win >= 0.08: dips.append((round(a + j * win, 2), round(a + k2 * win, 2)))
            j = k2
        else: j += 1
    print("   silences:", dips)
