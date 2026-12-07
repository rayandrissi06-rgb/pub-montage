"""Aperçus d'une pub avant son rendu : image fabriquée (kit_mathis/bake.py), puis une vue 0,7 s après l'entrée de chaque carte,
   titre, illustration ou témoignage de index.html -> planches dans travail/apercus/<pN>_<k>.jpg. Prend le verrou des étapes lourdes.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/apercus.py" <dossier vidéo> [--sans-bake]"""
import fcntl, glob, os, re, shutil, subprocess, sys
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(D)
V = os.path.abspath(sys.argv[1]); n = os.path.basename(V).split("_")[0]
ENV = dict(os.environ, KIT_WORK=f"{D}/travail", KIT_RUSH=f"{D}/ressource", HYPERFRAMES_TELEMETRY_DISABLED="1")
lock = open(f"{D}/travail/.etape_lourde.lock", "w")
if "--sans-bake" not in sys.argv:
    fcntl.flock(lock, fcntl.LOCK_EX)
    subprocess.run([f"{ROOT}/work/.venv/bin/python", f"{D}/kit_mathis/bake.py", V], cwd=ROOT, env=ENV, check=True)
    fcntl.flock(lock, fcntl.LOCK_UN)
h = open(f"{V}/index.html").read()
import json
plans = [s["f"][0] / 30 for s in json.load(open(f"{V}/edl.json"))["shots"] if s.get("type") in ("broll", "temoin")]
T = sorted({round(float(t) + .7, 1) for t in re.findall(r'tl\.fromTo\("#(?:cd|tt|tm|mo|pl|bb|au)\w*",\{opacity:0[^;]*?,([0-9.]+)\);', h)}
           | {round(t + .7, 1) for t in plans})
T = [t for i, t in enumerate(T) if i == 0 or t - T[i - 1] > .8]
fcntl.flock(lock, fcntl.LOCK_EX)
shutil.rmtree(f"{V}/snapshots", ignore_errors=True)
subprocess.run(["npx", "--yes", "hyperframes@0.6.81", "snapshot", "--describe", "false", "--at", ",".join(f"{t:.1f}" for t in T)],
               cwd=V, env=ENV, capture_output=True)
os.makedirs(f"{D}/travail/apercus", exist_ok=True)
for f in sorted(glob.glob(f"{V}/snapshots/contact-sheet-*.jpg")):
    k = re.findall(r"(\d+)\.jpg$", f)[0]; shutil.copyfile(f, f"{D}/travail/apercus/{n}_{k}.jpg")
# zone sûre Meta (x 65-1015, y 300-1250) tracée sur chaque vue -> travail/apercus/<pN>_zone_<k>.jpg (8 vues par planche)
import cv2, numpy as np
vues = []
for f in sorted(glob.glob(f"{V}/snapshots/frame-*.png")):
    im = cv2.imread(f)
    if im is None: continue
    im = cv2.resize(im, (1080, 1920)); cv2.rectangle(im, (65, 300), (1015, 1250), (0, 255, 0), 5)
    cv2.putText(im, re.findall(r"at-([^.]+(?:\.\d+)?)", os.path.basename(f))[0][:8], (20, 1890), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (0, 255, 255), 5)
    vues.append(cv2.resize(im, (360, 640)))
for k in range(0, len(vues), 8):
    lot = vues[k:k + 8]; lot += [np.zeros_like(vues[0])] * (8 - len(lot))
    cv2.imwrite(f"{D}/travail/apercus/{n}_zone_{k // 8 + 1}.jpg", np.vstack([np.hstack(lot[:4]), np.hstack(lot[4:])]), [cv2.IMWRITE_JPEG_QUALITY, 80])
shutil.rmtree(f"{V}/snapshots", ignore_errors=True)
print(n, ":", len(T), "vues :", " ".join(f"{t:.1f}" for t in T))
