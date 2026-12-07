"""Transcription complète d'un rush (inventaire des prises) avec le grand modèle Whisper.
   work/.venv/bin/python "webseve valeur tablette/kit_tab/transcrire.py" <dossier_sortie> <wav>...  (depuis la racine du projet)"""
import sys, json, os, time
import mlx_whisper
out = sys.argv[1]; files = sys.argv[2:]
for f in files:
    dst = os.path.join(out, os.path.splitext(os.path.basename(f))[0] + ".json")
    if os.path.exists(dst): continue
    t0 = time.time()
    r = mlx_whisper.transcribe(f, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0, verbose=None)
    json.dump(r, open(dst, "w"), ensure_ascii=False, indent=1)
    print(os.path.basename(f), "fait en %.0f s" % (time.time() - t0), flush=True)
