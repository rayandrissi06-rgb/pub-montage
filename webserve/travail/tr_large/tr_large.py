"""Transcription complète au grand modèle (large-v3), mots horodatés — webserve/travail/tr_large/NNNN.json"""
import sys, json, os, time
import mlx_whisper
for f in sys.argv[1:]:
    name = os.path.splitext(os.path.basename(f))[0]; dst = f"webserve/travail/tr_large/{name}.json"
    t0 = time.time()
    r = mlx_whisper.transcribe(f, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0, verbose=None,
                               hallucination_silence_threshold=1.0, no_speech_threshold=0.5)
    json.dump(r, open(dst, "w"), ensure_ascii=False, indent=1)
    print(name, "done in %.1fs" % (time.time() - t0), flush=True)
