"""Vidéo 14 : passages douteux du rush 0014 transcrits seuls, modèle moyen et grand, avec et sans contexte."""
import subprocess, mlx_whisper
R = [(234.2, 238.0), (239.1, 244.1), (250.9, 255.8), (259.0, 263.8), (270.1, 272.9), (274.2, 276.0), (109.2, 112.4), (405.5, 407.6), (319.4, 324.6), (324.4, 329.7),
     (176.2, 181.4), (212.0, 219.4), (33.6, 43.8), (413.7, 415.4), (161.3, 163.7)]
P = "Vlog à Monaco avec Ryan : SMMA, closing, Société Générale, Revolut, income, chiffre d'affaires mensuel, vlog Marbella, collecté, contracté, virements de clients."
for a, b in R:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", "webserve/travail/audio/0014.wav", "-af", "adelay=300|300,apad=pad_dur=0.5", "/tmp/d14.wav"], check=True)
    out = []
    for m in ("work/models/medium-mlx", "mlx-community/whisper-large-v3-mlx"):
        for pr in (None, P):
            r = mlx_whisper.transcribe("/tmp/d14.wav", path_or_hf_repo=m, language="fr", condition_on_previous_text=False, temperature=0.0, initial_prompt=pr)
            out.append(("M" if "medium" in m else "L") + ("p" if pr else " ") + " " + r["text"].strip())
    print(f"== {a}-{b}"); print("\n".join("   " + o for o in out), flush=True)
