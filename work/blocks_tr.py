import sys, subprocess
sys.path.insert(0, "work")
from vad import load, blocks
import mlx_whisper
args = sys.argv[1:]
for k in range(0, len(args), 3):
    n, a, b = args[k], float(args[k + 1]), float(args[k + 2])
    x, sr = load(f"work/audio/{n}.wav"); bl, ref = blocks(x, sr, a, b, thr_rel=-32, min_sil=0.25)
    print(f"== {n} [{a}-{b}]")
    for s, e, p in bl:
        if e - s < 0.15: print(f"   {s:7.2f}-{e:7.2f} (bruit {p:+.0f} dB)"); continue
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s-0.05),"-t",str(e-s+0.1),"-i",f"work/audio/{n}.wav","work/blk/tmp.wav"],check=True)
        r = mlx_whisper.transcribe("work/blk/tmp.wav", path_or_hf_repo="work/models/medium-mlx", language="fr",
                                   condition_on_previous_text=False, temperature=0.0, verbose=None)
        print(f"   {s:7.2f}-{e:7.2f} ({p:+.0f} dB)  « {r['text'].strip()} »", flush=True)
