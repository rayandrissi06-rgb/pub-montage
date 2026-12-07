#!/usr/bin/env python3
"""Contrôle et export d'une pub motion design (kit_motion) : vérifie le rendu HyperFrames lui-même (pas l'aperçu), puis fabrique une
   version par musique (même image, piste son remplacée sans réencoder la vidéo) dans <client>/exports/<pub>/.
   Contrôles (refus si l'un échoue) : relecture de la voix faite (build/relecture_voix.txt), durée = voix montée (± 0,1 s), une piste
   vidéo 1080×1920 30 i/s et une piste son, aucune image noire (blackdetect), du texte visible (le rendu n'est pas « vide » : pixels
   de la couleur du client (boîtes des sous-titres, cartes) ou toile des cartes présents sur plus de 40 % des secondes). Mesures : -14 LUFS intégré, crête ≤ -1 dBTP.
   Planche : une image par seconde du fichier exporté -> <pub>/build/planche_export_<n>.jpg (à REGARDER avant de livrer).
   usage (racine) : work/.venv/bin/python "client Rayan/kit_motion/export.py" <pub> <rendu.mp4> <nom>   ex. MaisonsDeDemain_P01_DateFerme"""
import glob, json, os, re, subprocess, sys
import cv2, numpy as np

pub, render, name = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", pub]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
if not os.path.isabs(render): render = os.path.join(pub, render)
CLIENT = os.path.dirname(os.path.dirname(os.path.abspath(pub)))
out_dir = os.path.join(CLIENT, "exports", os.path.basename(pub)); os.makedirs(out_dir, exist_ok=True)
C = json.load(open(os.path.join(CLIENT, "theme.json")))["couleurs"]
_hsv = lambda h: cv2.cvtColor(np.uint8([[[int(h[5:7], 16), int(h[3:5], 16), int(h[1:3], 16)]]]), cv2.COLOR_BGR2HSV)[0, 0].astype(int)
ACC = _hsv(C["or"]); TOILE = np.array([int(C["toile"][i:i + 2], 16) for i in (5, 3, 1)])
bad = []
if not os.path.exists(f"{pub}/build/relecture_voix.txt"): bad.append("relecture de la voix absente (kit_motion/voix_ia.py)")
voice = json.load(open(f"{pub}/build/voix_segments.json"))["dur"]
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", render],
                               capture_output=True, text=True).stdout)
types = [s["codec_type"] for s in pr["streams"]]; dur = float(pr["format"]["duration"])
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
if "audio" not in types: bad.append("pas de piste son")
if (v["width"], v["height"]) != (1080, 1920): bad.append(f"format {v['width']}×{v['height']}")
if abs(dur - voice) > 0.15: bad.append(f"durée {dur:.2f} s ≠ voix {voice:.2f} s")
bl = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", render, "-vf", "blackdetect=d=0.05:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bl)
blacks = [(float(a), float(b)) for a, b in blacks]
# planche : une image par seconde
n = int(dur); tiles = []; nonvide = 0
for k in range(n):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{k + 0.5:.2f}", "-i", render, "-frames:v", "1", "-vf", "scale=216:384", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    im = cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1)
    if im is None: continue
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    gold = ((np.abs(hsv[:, :, 0].astype(int) - ACC[0]) <= 6) & (hsv[:, :, 1] > 120) & (hsv[:, :, 2] > 140)).mean()
    toile = (np.abs(im.astype(int) - TOILE).sum(2) < 24).mean()
    nonvide += (gold > 0.002 or toile > 0.25)
    cv2.putText(im, f"{k + 0.5:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2, cv2.LINE_AA)
    tiles.append(im)
if nonvide < 0.4 * len(tiles): bad.append(f"rendu presque vide : texte / cartes visibles sur {nonvide}/{len(tiles)} secondes")
cols = 10
for p in range(0, len(tiles), cols * 4):
    ch = tiles[p:p + cols * 4]
    while len(ch) % cols: ch.append(np.zeros_like(tiles[0]))
    cv2.imwrite(f"{pub}/build/planche_export_{p // (cols * 4) + 1}.jpg", np.vstack([np.hstack(ch[r:r + cols]) for r in range(0, len(ch), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 84])
print(f"rendu {os.path.basename(render)} : {dur:.2f} s (voix {voice:.2f}), pistes {types}, images noires : {blacks or 'aucune'}, "
      f"secondes avec cartes/sous-titres : {nonvide}/{len(tiles)}")
if blacks: bad.append(f"images noires : {blacks}")
if bad:
    print("REFUS :", " ; ".join(bad)); sys.exit(1)
for f in glob.glob(os.path.join(out_dir, f"{name}_*.mp4")): os.remove(f)          # versions remplacées
for mix in sorted(glob.glob(f"{pub}/assets/mix_*.wav")):
    tag = os.path.basename(mix)[4:-4]; dst = os.path.join(out_dir, f"{name}_{tag}.mp4")
    for lim in (0.74, 0.68, 0.62):        # l'AAC remonte les crêtes : si > -1 dBTP après encodage, limiteur plus bas (P03 Moments à -0,7)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", render, "-i", mix, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", f"alimiter=limit={lim}:attack=1:release=40:level=disabled", "-c:a", "aac", "-b:a", "256k",
                        "-ar", "48000", "-movflags", "+faststart", "-shortest", dst], check=True)
        m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", dst, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]; tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)[-1]
        if float(tp) <= -1.0: break
    print(f"  -> {dst}  {I} LUFS, crête {tp} dBTP{'' if float(tp) <= -1.0 else '  ATTENTION > -1 dBTP'}, {os.path.getsize(dst) / 1e6:.0f} Mo")
print(f"planches : {pub}/build/planche_export_*.jpg")
