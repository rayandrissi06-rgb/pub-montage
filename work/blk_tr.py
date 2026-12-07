import sys, subprocess, mlx_whisper
src = sys.argv[1]
for spec in sys.argv[2:]:
    a, b = map(float, spec.split('-'))
    out = "work/blk/tmp.wav"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",src,"-ac","1","-ar","16000",out],check=True)
    for prompt in (None, "quel chantier on pourrait vous apporter.", "quel chantier on pourrait vous importer."):
        r = mlx_whisper.transcribe(out, path_or_hf_repo="work/models/medium-mlx", language="fr",
            condition_on_previous_text=False, temperature=0.0, verbose=None, initial_prompt=prompt)
        print("[%s] prompt=%s -> %s" % (spec, (prompt or "-")[-10:], r["text"].strip()), flush=True)
        if not spec.startswith(("377","391","398","396")): break
