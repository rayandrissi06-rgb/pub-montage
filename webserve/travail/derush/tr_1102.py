# Transcription complète (large-v3) des rushes du 02/11 -> webserve/travail/tr/NNNN.json
import sys, json, os, time
import mlx_whisper
out = "webserve/travail/tr"
for n in sys.argv[1:]:
    dst = os.path.join(out, n + ".json")
    if os.path.exists(dst):
        continue
    t0 = time.time()
    r = mlx_whisper.transcribe(
        f"webserve/travail/audio/{n}.wav", path_or_hf_repo="mlx-community/whisper-large-v3-mlx",
        language="fr", word_timestamps=True, condition_on_previous_text=False,
        temperature=0.0, verbose=None)
    json.dump(r, open(dst, "w"), ensure_ascii=False, indent=1)
    print(n, "fini en %.0f s" % (time.time() - t0), flush=True)
print("TRANSCRIPTION TERMINÉE", flush=True)
