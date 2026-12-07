#!/usr/bin/env python3
"""Export final : remuxe chaque bande-son (assets/mix_<version>.wav) sur le rendu vidéo, range dans exports/adNN/ et mesure le niveau.
   usage: export.py <ad_dir> <rendu.mp4> <préfixe> [--only A_x,B_y]     ex. export.py ads/ad03 renders/ad03_v1.mp4 Signe_Ad03_BTP_v1
   -> exports/ad03/Signe_Ad03_BTP_v1_<version>.mp4   (cible : -14 LUFS, crête ≤ -1 dBFS ; durée = durée du montage)
   --only : n'exporter que ces versions (sinon toutes les bandes-son présentes, y compris d'anciennes musiques refusées)"""
import sys, os, glob, json, re, subprocess
ad, render, prefix = sys.argv[1], sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", ad]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
edl = json.load(open(f"{ad}/edl.json")); dur = sum(s["frames"] for s in edl["segments"]) / edl["fps"]
out_dir = f"pub Rayan/exports/{os.path.basename(ad.rstrip('/'))}"; os.makedirs(out_dir, exist_ok=True)
video = render if os.path.exists(render) else f"{ad}/{render}"
def measure(f):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    z = r[r.rindex("Summary"):]; return float(re.search(r"I:\s+(-?[\d.]+) LUFS", z).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", z).group(1))
# garde-fou (pub 09 v1 livrée sans aucun sous-titre ni animation : la bibliothèque d'animation ne s'était pas chargée pendant le rendu) :
# le rendu doit différer nettement de la vidéo brute (assets/cam.mp4) à au moins un tiers des instants testés, sinon on refuse d'exporter.
import numpy as np
def _gray(f, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).astype(float)
_ts = np.linspace(0.8, dur - 0.8, 12); _d = []
for _t in _ts:
    _a, _b = _gray(video, _t), _gray(f"{ad}/assets/cam.mp4", _t)
    _d.append(float(np.mean(np.abs(_a - _b))) if len(_a) == len(_b) and len(_a) else 99.0)
if sum(x > 8 for x in _d) < len(_d) / 3:
    sys.exit(f"ERREUR : le rendu {video} ressemble à la vidéo brute (écarts {np.round(_d, 1)}) : sous-titres et animations absents. "
             f"Vérifier que assets/gsap.min.js existe et relancer le rendu. Rien n'a été exporté.")
print("contrôle : sous-titres et animations bien présents dans le rendu")
has_at = "aac_at" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
# L'encodage AAC peut faire dépasser une crête (un « clic » sec est remonté de 1,3 dB sur la pub 03) : on essaie l'encodeur Apple,
# plus propre, puis l'encodeur standard avec un limiteur de plus en plus bas, jusqu'à ce que la crête soit ≤ -1 dBFS.
ESSAIS = ([("aac_at", "anull")] if has_at else []) + [("aac", "anull"), ("aac", "alimiter=limit=0.76:attack=2:release=50:level=disabled"),
                                                      ("aac", "alimiter=limit=0.70:attack=1:release=40:level=disabled")]
for mix in sorted(glob.glob(f"{ad}/assets/mix_*.wav")):
    name = os.path.basename(mix)[4:-4]; out = f"{out_dir}/{prefix}_{name}.mp4"
    if only and name not in only: continue
    for codec, af in ESSAIS:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af, "-c:a", codec,
                        "-b:a", "256k", "-ar", "48000", "-t", f"{dur:.4f}", "-movflags", "+faststart", out], check=True)
        I, pk = measure(out)
        if pk <= -1.0: break
    ok = abs(I + 14) <= 0.5 and pk <= -1.0
    print(f"{out}   {I} LUFS, crête {pk} dBFS   {'OK' if ok else '⚠ HORS CIBLE'}")
