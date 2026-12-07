"""Retour client du 2026-10-16 : « un peu froid, bleu » -> étalonnage plus chaud et un peu moins appuyé.
   Planche : une ligne par décor (jour / nuit / plans de coupe), colonnes = étalonnage actuel puis les candidats.
   Lancer depuis la racine : work/.venv/bin/python webserve/travail/grade/grade_chaud.py"""
import subprocess, os
OUT = "webserve/travail/grade/chaud"; os.makedirs(OUT, exist_ok=True)
import sys; sys.path.insert(0, "webserve/kit_ws"); import grades as GR
OLD_J = "curves=all='0/0.02 0.25/0.19 0.5/0.45 0.75/0.72 1/0.92',eq=saturation=0.78:contrast=1.03,colorbalance=rs=0.01:bs=0.03:rh=0.03:bh=-0.02,vignette=PI/4.8"
OLD_N = "curves=all='0/0 0.25/0.16 0.5/0.42 0.75/0.70 1/0.90',eq=saturation=0.72:contrast=1.05,colorbalance=rs=-0.01:bs=0.04:rh=0.04:gh=0.01:bh=-0.03,vignette=PI/4.5"
G = {"JOUR": {"brut": "null", "ancien": OLD_J, "chaud": GR.G_JOUR, "naturel": GR.N_JOUR},
     "NUIT": {"brut": "null", "ancien": OLD_N, "chaud": GR.G_NUIT, "naturel": GR.N_NUIT}}
SRC = [("0001", 50, "JOUR", "v01"), ("0002", 240, "JOUR", "v02"), ("0004", 300, "JOUR", "v03"),
       ("0003", 113, "JOUR", "b-roll"), ("0008", 400, "NUIT", "v04"), ("0011", 105, "NUIT", "b-roll")]
rush = {f.split("_")[2]: f for f in os.listdir("webserve/rush") if f.endswith(".MP4")}
rows = []
for n, t, kind, lab in SRC:
    cells = []
    for name, g in G[kind].items():
        o = f"{OUT}/{n}_{name}.png"
        vf = (f"crop='min(iw,ih*4/3)':'min(ih,iw*3/4)',scale=480:360:flags=lanczos,format=yuv444p,{g},format=rgb24")   # ffmpeg sans drawtext : colonnes = ordre de G
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"webserve/rush/{rush[n]}", "-vf", vf, "-frames:v", "1", o], check=True)
        cells.append(o)
    rows.append(cells)
inp = [x for r in rows for c in r for x in ("-i", c)]
nc = len(rows[0]); fc = ""
for i, r in enumerate(rows):
    fc += "".join(f"[{i * nc + j}]" for j in range(nc)) + f"hstack=inputs={nc}[r{i}];"
fc += "".join(f"[r{i}]" for i in range(len(rows))) + f"vstack=inputs={len(rows)}[out]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", fc, "-map", "[out]", f"{OUT}/planche_naturel.jpg"], check=True)
print(f"{OUT}/planche_naturel.jpg  colonnes :", list(G["JOUR"]), " lignes :", [f"{n} {lab}" for n, _, _, lab in SRC])
