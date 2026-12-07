#!/usr/bin/env python3
"""Export final Rawi : remuxe chaque bande-son (assets/mix_<version>.wav) sur le rendu, range dans « Zhamed rawy/exports/<pub>/ »,
   mesure le niveau (-14 LUFS ± 0,5, crête ≤ -1 dBFS) et fait la planche du fichier exporté (une image par seconde) à regarder.
   usage (racine) : work/.venv/bin/python "Zhamed rawy/kit_rawi/export_rawi.py" <pub> renders/p01_v1.mp4 Rawi_P01_MeetMustafa_v1 [--only A_x,B_y]
   Garde-fous (leçon Signé pub 09, livrée sans un seul sous-titre) : refuse d'exporter si le rendu ne montre pas les sous-titres
   (texte blanc dans la bande des sous-titres, absent de la vidéo de fond) ni les cartons ; refuse si la voix n'a pas été relue
   (fichier .relecture.txt de la voix utilisée)."""
import glob, json, os, re, subprocess, sys
import numpy as np

pub, render, prefix = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", pub]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
edl = json.load(open(f"{pub}/edl.json")); dur = sum(s["frames"] for s in edl["segments"]) / edl["fps"]
words = json.load(open(f"{pub}/words.json"))
video = render if os.path.exists(render) else f"{pub}/{render}"
voice_src = edl["segments"][0]["src"]; rel = os.path.splitext(voice_src)[0] + ".relecture.txt"
if not os.path.exists(rel): sys.exit(f"REFUSÉ : la voix {voice_src} n'a pas de relecture ({rel}) — lancer outils/voix_respirations.py")
out_dir = f"Zhamed rawy/exports/{os.path.basename(pub)}"; os.makedirs(out_dir, exist_ok=True)


def frame(path, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf", "scale=1080:1920",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080).astype(int)


# 1. sous-titres : au milieu de chaque sous-titre, du texte blanc dans la bande y 1350-1430 qui n'est pas dans la vidéo de fond
html = open(f"{pub}/index.html").read()
caps = [float(m) for m in re.findall(r'tl\.fromTo\("#cap\d+",\{opacity:0,y:10\},\{[^}]*\},([\d.]+)\)', html)]
test = caps[1::max(1, len(caps) // 12)][:12]
seen = 0
for t in test:
    a, b = frame(video, t + 0.5), frame(f"{pub}/assets/cam.mp4", t + 0.5)
    band = (a[1345:1435, 120:960] > 215) & (np.abs(a - b)[1345:1435, 120:960] > 40)
    seen += band.sum() > 250
# 2. cartons : à mi-carton, l'image diffère nettement de la vidéo de fond au centre (texte)
cards = [float(m) for m in re.findall(r'tl\.set\("#cd\d+",\{opacity:1\},([\d.]+)\)', html)]
cseen = sum((np.abs(frame(video, t + 1.2) - frame(f"{pub}/assets/cam.mp4", t + 1.2))[500:1400] > 40).sum() > 3000 for t in cards)
print(f"contrôle du rendu : sous-titres vus {seen}/{len(test)}, cartons vus {cseen}/{len(cards)}")
if seen < 0.8 * len(test) or cseen < len(cards):
    sys.exit("ERREUR : le rendu ne montre pas les sous-titres ou les cartons attendus. Rien n'a été exporté.")


def measure(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    z = r[r.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", z).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", z).group(1))


has_at = "aac_at" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
ESSAIS = ([("aac_at", "anull")] if has_at else []) + [("aac", "anull"), ("aac", "alimiter=limit=0.76:attack=2:release=50:level=disabled"),
                                                      ("aac", "alimiter=limit=0.70:attack=1:release=40:level=disabled")]
outs = []
for mix in sorted(glob.glob(f"{pub}/assets/mix_*.wav")):
    name = os.path.basename(mix)[4:-4]
    if only and name not in only: continue
    out = f"{out_dir}/{prefix}_{name}.mp4"
    for codec, af in ESSAIS:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
                        "-c:a", codec, "-b:a", "256k", "-ar", "48000", "-t", f"{dur:.4f}", "-movflags", "+faststart", out], check=True)
        I, pk = measure(out)
        if pk <= -1.0: break
    ok = abs(I + 14) <= 0.5 and pk <= -1.0; outs.append(out)
    print(f"{out}   {I} LUFS, crête {pk} dBFS   {'OK' if ok else '⚠ HORS CIBLE'}")
if outs:
    sheet = f"{pub}/build/planche_export.jpg"; rows = int(dur // 12) + 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", outs[0], "-vf", f"fps=1,scale=150:-2,tile=12x{rows}:padding=3:color=gray",
                    "-frames:v", "1", sheet], check=True)
    print("planche du fichier exporté :", sheet)
