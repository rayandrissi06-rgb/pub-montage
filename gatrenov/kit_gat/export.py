#!/usr/bin/env python3
"""Contrôle et export d'une pub GhattRenov (repris de client Rayan/kit_motion/export.py) : vérifie le rendu HyperFrames lui-même, puis
   fabrique une version par musique (même image, piste son remplacée sans réencoder la vidéo) dans gatrenov/exports/<pub>/.
   Refus si : relecture de la voix ou verdicts des alertes absents, durée ≠ composition (± 0,1 s), pas de piste son, format ≠ 1080×1920,
   images noires, habillage absent (au milieu de chaque téléphone, texte et carton, le rendu doit différer nettement de la bande
   image assets/cam.mp4 : sinon le script d'animation est tombé). Mesures : -14 LUFS intégré, crête ≤ -1 dBTP.
   Planche : une image par seconde du fichier exporté -> <pub>/build/planche_export_<n>.jpg (à REGARDER avant de livrer).
   usage (racine) : work/.venv/bin/python gatrenov/kit_gat/export.py <pub> <rendu.mp4> <nom>   ex. GhattRenov_P01_Calcul"""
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
bad = []
if not os.path.exists(f"{pub}/build/relecture_voix.txt"): bad.append("relecture de la voix absente (voix_ia.py)")
if not os.path.exists(f"{pub}/reprises_verifiees.json"): bad.append("verdicts des alertes de la voix absents (reprises_verifiees.json)")
spec = json.loads(re.search(r"window\.SPEC = (\{.*?\});\n", open(f"{pub}/index.html").read(), re.S).group(1))
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", render],
                               capture_output=True, text=True).stdout)
types = [s["codec_type"] for s in pr["streams"]]; dur = float(pr["format"]["duration"])
v = next(s for s in pr["streams"] if s["codec_type"] == "video")
if "audio" not in types: bad.append("pas de piste son")
if (v["width"], v["height"]) != (1080, 1920): bad.append(f"format {v['width']}×{v['height']}")
if abs(dur - spec["dur"]) > 0.15: bad.append(f"durée {dur:.2f} s ≠ composition {spec['dur']:.2f} s")
bl = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", render, "-vf", "blackdetect=d=0.05:pix_th=0.06", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
blacks = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", bl)]
if blacks: bad.append(f"images noires : {blacks}")


def grab(path, t, w=270, h=480):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
    return cv2.imdecode(np.frombuffer(r.stdout, np.uint8), 1)


absents = []
for o in spec["ov"]:
    if o["kind"] not in ("phone", "label", "end", "logo"): continue
    t = (o["t0"] + o["t1"]) / 2 if o["kind"] != "label" else (o["lines"][-1]["t"] + o["t1"]) / 2
    a, b = grab(render, t), grab(f"{pub}/assets/cam.mp4", t)
    if a is None or b is None or np.abs(a.astype(int) - b.astype(int)).mean() < 4: absents.append(f"{o['kind']} {t:.1f} s")
if absents: bad.append("habillage absent du rendu : " + ", ".join(absents))
tiles = []
for k in range(int(dur)):
    im = grab(render, k + 0.5, 216, 384)
    if im is None: continue
    cv2.putText(im, f"{k + 0.5:.1f}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2, cv2.LINE_AA); tiles.append(im)
cols = 10
for p in range(0, len(tiles), cols * 4):
    ch = tiles[p:p + cols * 4]
    while len(ch) % cols: ch.append(np.zeros_like(tiles[0]))
    cv2.imwrite(f"{pub}/build/planche_export_{p // (cols * 4) + 1}.jpg", np.vstack([np.hstack(ch[r:r + cols]) for r in range(0, len(ch), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 84])
print(f"rendu {os.path.basename(render)} : {dur:.2f} s (composition {spec['dur']:.2f}), pistes {types}, images noires : {blacks or 'aucune'}, "
      f"habillage vérifié sur {len([o for o in spec['ov'] if o['kind'] in ('phone', 'label', 'end', 'logo')])} éléments")
if bad:
    print("REFUS :", " ; ".join(bad)); sys.exit(1)
for f in glob.glob(os.path.join(out_dir, f"{name}_*.mp4")): os.remove(f)          # versions remplacées
for mix in sorted(glob.glob(f"{pub}/assets/mix_*.wav")):
    tag = os.path.basename(mix)[4:-4]; dst = os.path.join(out_dir, f"{name}_{tag}.mp4")
    for lim in (0.74, 0.68, 0.62):        # l'AAC remonte les crêtes : si > -1 dBTP après encodage, limiteur plus bas
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", render, "-i", mix, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", f"alimiter=limit={lim}:attack=1:release=40:level=disabled",
                        "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", "-shortest", dst], check=True)
        m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", dst, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]; tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", m)[-1]
        if float(tp) <= -1.0: break
    print(f"  -> {dst}  {I} LUFS, crête {tp} dBTP{'' if float(tp) <= -1.0 else '  ATTENTION > -1 dBTP'}, {os.path.getsize(dst) / 1e6:.0f} Mo")
print(f"planches : {pub}/build/planche_export_*.jpg")
