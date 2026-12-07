#!/usr/bin/env python3
"""CONTRÔLE FINAL DU REGARD sur le FICHIER EXPORTÉ (19/11, Signé) : mesure MediaPipe de l'export (work/outils/regard, 10 i/s), puis liste
   chaque image où Rayan est net (ni sous un voile flou, ni sous une carte) et ne regarde pas l'objectif (mêmes seuils que
   regards_detail.py, calés sur le regard habituel de la pub). Rien ne doit rester.
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/verif_regard_export.py" <pub> <export.mp4>"""
import json, os, re, statistics, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A, E = sys.argv[1].rstrip("/"), sys.argv[2]
out = f"{A}/regard_export.json"
# mesure reprise si regard_export.json est plus récent que l'export et vient de lui (--refaire pour forcer)
sig = f"{A}/regard_export.sig"
if "--refaire" in sys.argv or not (os.path.exists(out) and os.path.exists(sig) and open(sig).read() == f"{E}:{os.path.getmtime(E):.0f}"):
    subprocess.run([f"{ROOT}/work/outils/regard/venv/bin/python", f"{ROOT}/work/outils/regard/regard_mp.py", E, "--fps", "10", "--json", out],
                   capture_output=True)
    open(sig, "w").write(f"{E}:{os.path.getmtime(E):.0f}")
R = json.load(open(out)); base = [r for r in json.load(open(f"{A}/regard_mp.json")) if "droite" in r]
med = {k: statistics.median(r[k] for r in base) for k in ("droite", "gauche", "bas")}
SD, SG, SB = max(0.28, med["droite"] + 0.15), max(0.28, med["gauche"] + 0.15), max(0.40, med["bas"] + 0.25)
h = open(f"{A}/index.html").read()
c0 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.fromTo\("#(card\w*)",\{opacity:0,scale:1\.22[^;]*?,([\d.]+)\);', h)}
c1 = {m.group(1): float(m.group(2)) for m in re.finditer(r'tl\.to\("#(card\w*)",\{opacity:0,scale:0\.86[^;]*?,([\d.]+)\);', h)}
C = [(c0[k], c1[k]) for k in c0 if k in c1]
v_in = [float(x) for x in re.findall(r'tl\.to\("#flou",\{filter:"blur\(\d+px\)[^}]*\},([\d.]+)\);', h)]
v_out = [float(x) for x in re.findall(r'tl\.to\("#flou",\{filter:"blur\(0px\)[^}]*\},([\d.]+)\);', h)]
V = list(zip(v_in, v_out))
cache = lambda t: any(a - 0.02 <= t <= b + 0.12 for a, b in C) or any(a + 0.08 <= t <= b + 0.1 for a, b in V)
mauvais = [r for r in R if "droite" in r and not cache(r["t"]) and (r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45))]
# v4 (20/11, plus de voile : « quand il parle en même temps, tant pis ») : on sépare PAROLE (laissé) et SILENCE (ne doit plus exister)
WJ = json.load(open(f"{A}/words.json")); WL = WJ["words"] if isinstance(WJ, dict) else WJ
# parole = mots de Whisper OU son de la voix DÉBRUITÉE au-dessus de voix − 40 dB (Whisper date mal les fins : « tout » fini 0,3 s
# après son « e ») — à 0,12 s près
import numpy as np, shutil, tempfile
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{A}/build/voice_raw.wav", "-ac", "1", "-ar", "48000", "-af", "volume=-3dB",
                    "-c:a", "pcm_s16le", f"{tmp}/v.wav"], check=True)
    subprocess.run([f"{ROOT}/work/outils/deepfilter/deep-filter", "-D", "-o", f"{tmp}/o", f"{tmp}/v.wav"], capture_output=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{tmp}/o/v.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
n = len(x) // 160; LV = 20 * np.log10(np.sqrt((x[:n * 160].reshape(n, 160) ** 2).mean(1)) + 1e-9)
son = LV > np.percentile(LV, 95) - 40
parle = lambda t: any(w["s"] - 0.12 <= t <= w["e"] + 0.12 for w in WL) or bool(son[max(0, int((t - 0.12) * 100)):int((t + 0.12) * 100) + 1].any())
mp = [r for r in mauvais if parle(r["t"])]; ms = [r for r in mauvais if not parle(r["t"])]
print(f"== {os.path.basename(E)} : {len(R)} images, {len(V)} voiles, {len(C)} cartes ; images nettes hors caméra : {len(mauvais)} "
      f"(pendant la parole : {len(mp)}, laissées ; dans un SILENCE : {len(ms)})")
for r in ms: print(f"   SILENCE {r['t']:6.2f} s  à droite {r['droite']:.2f}  à gauche {r['gauche']:.2f}  en bas {r['bas']:.2f}")
