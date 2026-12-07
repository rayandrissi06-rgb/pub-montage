"""Teste un RACCORD tel qu'il sonnera : rush[a0 -> a1] + rush[b0 -> b1] collés (fondus de 10/12 ms comme bake_voice), transcrit
   (grand modèle, consigne « avec les répétitions »). Plusieurs variantes de b0 pour choisir le point d'entrée.
   ../work/.venv/bin/python kit_tab/raccord.py 0007 99.5 103.60 107.5 105.02 105.10 105.11   (a0 a1 b1 puis les b0 à tester)"""
import sys, subprocess, os
import mlx_whisper
n, a0, a1, b1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); B0 = [float(v) for v in sys.argv[5:]]
src = f"travail/audio/{n}.wav"; tmp = f"travail/blk/raccord_{os.getpid()}.wav"
for b0 in B0:
    fc = (f"[0:a]atrim={a0}:{a1},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={a1 - a0 - 0.012:.3f}:d=0.012[a];"
          f"[0:a]atrim={b0}:{b1},asetpts=PTS-STARTPTS,afade=t=in:d=0.01[b];[a][b]concat=n=2:v=0:a=1,adelay=300|300,apad=pad_dur=0.6[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", fc, "-map", "[o]", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False,
                               temperature=0.0, initial_prompt=(None if os.environ.get("SANS_CONSIGNE") else "Mot à mot, avec les répétitions."), verbose=None)
    print(f"[{a0}-{a1}] + [{b0}-{b1}] : {r['text'].strip()}", flush=True)
os.remove(tmp)
