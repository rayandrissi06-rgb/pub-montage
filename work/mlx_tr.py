import sys, json, os, glob, time
import mlx_whisper
out = sys.argv[1]
files = sys.argv[2:]
for f in files:
    name = os.path.splitext(os.path.basename(f))[0]
    dst = os.path.join(out, name + ".json")
    if os.path.exists(dst):
        continue
    t0 = time.time()
    r = mlx_whisper.transcribe(
        f, path_or_hf_repo="work/models/medium-mlx",
        language="fr", word_timestamps=True, condition_on_previous_text=False,
        temperature=0.0, verbose=None)
    json.dump(r, open(dst, "w"), ensure_ascii=False, indent=1)
    print(name, "done in %.1fs" % (time.time() - t0), flush=True)
