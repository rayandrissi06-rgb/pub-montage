"""Ce qui précède et ce qui suit chaque morceau d'une liste de pubs (règle Signé : « regarder ce qui suit chaque prise » — un « non »,
   un juron marmonné, « je refais »…). Chaque bord est transcrit SEUL (Whisper large-v3) sur le micro brut, avec le niveau.
   usage (racine) : work/.venv/bin/python "client jordan webserve/outils/bords.py" videos/cee_commun.py [c01 c02 …]"""
import fcntl, importlib.util, os, subprocess, sys
import numpy as np
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("m", f"{D}/{sys.argv[1]}"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
if not hasattr(m, "PUBS"):                       # scripts e-commerce : accroches + corps
    m.PUBS = {f"acc_{k}": [v] for k, v in m.ACCROCHES.items()} | {"corps": list(m.CORPS)}
pubs = sys.argv[2:] or list(m.PUBS)
lock = open(f"{D}/travail/.etape_lourde.lock", "w"); fcntl.flock(lock, fcntl.LOCK_EX)
import mlx_whisper
src = f"{D}/travail/audio/combo1.wav"
def tr(a, b):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", src, "-ac", "1", "-ar", "16000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    r = mlx_whisper.transcribe(x, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, word_timestamps=True)
    return " ".join(f"{w['word'].strip()}@{a + w['start']:.2f}" for s in r["segments"] for w in s["words"])
for k in pubs:
    for t0, t1, txt in m.PUBS[k]:
        print(f"{k} {t0:.2f}-{t1:.2f} « {txt[:40]}… »", flush=True)
        print(f"   AVANT  {t0 - 1.6:.2f}-{t0 + 1.0:.2f} : {tr(t0 - 1.6, t0 + 1.0)}", flush=True)
        print(f"   APRÈS  {t1 - 1.0:.2f}-{t1 + 1.6:.2f} : {tr(t1 - 1.0, t1 + 1.6)}", flush=True)
