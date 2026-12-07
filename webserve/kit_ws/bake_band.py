#!/usr/bin/env python3
"""Style webserve (références « WNY ») : fabrique la BANDE vidéo 4:3 (1080×810) d'après edl.json — plans recadrés sur le visage,
   étalonnés par décor, léger grain. La bande est posée au centre d'un écran noir 1080×1920 par compose_ws.py.
   usage (depuis la racine du projet) :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/kit_ws/bake_band.py <dossier vidéo> [--only i,j] [--look naturel]
   --look : variante d'étalonnage de kit_ws/grades.py (LOOKS) -> build/band_<look>/ et assets/cam_<look>.mp4 (cam.mp4 intact)
   Plans (edl["shots"]) :
     {"f": [a, b], "type": "cam", "zoom": 1.0}               face caméra : l'image du montage dit d'où vient le plan (segments)
     {"f": [a, b], "type": "broll", "src": "0009", "in": 4.2, "zoom": 1.3, "face_y": 0.30}   plan de coupe pris dans un rush
   zoom 1.0 = la plus grande bande 4:3 possible dans le rush (vertical 1728×3072 : toute la largeur ; paysage 3840×2160 : toute la
   hauteur). Le visage est placé à face_y (0,33 par défaut) de la hauteur de la bande, comme dans les références.
   Cadrage : kit_ws/cadre.py (partagé avec apercu_brolls.py). Plan de coupe iPhone : "src": "IMG_0831.MOV" (cherché dans rush/B-rolls /)."""
import json, os, statistics, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work"))
import paths as P
import facepos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grades as G
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")); from decodage import hw   # décodage matériel des gros rushes (kit/decodage.py)
import cadre as C

BW, BH, FPS = 1080, 810, 30
GRAIN = "noise=c0s=5:c0f=t+u"           # grain très léger : texture « film » et pas de bandes dans le ciel délavé

vid = sys.argv[1].rstrip("/"); edl = json.load(open(f"{vid}/edl.json")); fps = edl["fps"]
look = sys.argv[sys.argv.index("--look") + 1] if "--look" in sys.argv else None
BUILD = f"{vid}/build/band_{look}" if look else f"{vid}/build"; CAM = f"{vid}/assets/cam_{look}.mp4" if look else f"{vid}/assets/cam.mp4"
only = set(map(int, sys.argv[sys.argv.index("--only") + 1].split(","))) if "--only" in sys.argv else None
starts = []; f0 = 0
for s in edl["segments"]:
    starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]


os.makedirs(BUILD, exist_ok=True); os.makedirs(f"{vid}/assets", exist_ok=True); lst = []
for i, sh in enumerate(edl["shots"]):
    a, b = sh["f"]; n = b - a; out = f"{BUILD}/band_{i:02d}.mp4"; lst.append(out)
    if only is not None and i not in only and os.path.exists(out): continue
    src, t0, t1 = C.source(sh, starts, fps)
    x, y, w, h = C.crop(sh, src, t0, t1); W, H = P.dims(src)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    if t0 < 0: raise SystemExit(f"plan {i} : début {t0:.2f} s avant le début du clip {P.rush_num(src)} (in recalé par plans() : avancer « in »)")
    if t1 > d - 0.05: raise SystemExit(f"plan {i} : {P.rush_num(src)} {t0:.2f}-{t1:.2f} s dépasse la fin du clip ({d:.2f} s) — la bande serait décalée")
    sh["crop"] = [x, y, w, h]
    grade = sh.get("grade") or edl.get("grades", {}).get(P.rush_num(src)) or edl["grade"]
    if look: grade = G.look_grade(look, P.rush_num(src))
    sharp = ",unsharp=5:5:0.6:5:5:0.0" if w < BW else ""     # source plus petite que la bande (reel Instagram 720 px) : on affine
    vf = (f"crop={w}:{h}:{x}:{y},scale={BW}:{BH}:flags=lanczos{sharp},format=yuv444p,{grade},{G.RENDU},format=yuv444p,{GRAIN},"   # RENDU (courbe RVB) AVANT le grain : après, le grain
          # passait en RVB et ne touchait plus que le vert (bande 45 % plus légère, grain teinté)
          f"fps={fps},setpts=N/{fps}/TB,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *hw(src), "-ss", f"{t0:.4f}", "-i", src, "-frames:v", str(n), "-vf", vf, "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-g", "15", "-pix_fmt", "yuv420p",
                    "-video_track_timescale", "30000", out], check=True)
    print(f"plan {i:02d}  images {a}-{b} ({n / fps:.2f}s)  {P.rush_num(src)} à {t0:.2f}s  cadre {w}x{h}+{x}+{y}", flush=True)
open(f"{BUILD}/band.txt", "w").write("".join(f"file '{os.path.basename(p)}'\nduration {(sh['f'][1] - sh['f'][0]) / fps:.6f}\n"
                                                 for p, sh in zip(lst, edl["shots"])))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{BUILD}/band.txt", "-c", "copy",
                "-movflags", "+faststart", CAM], check=True)
if not look: json.dump(edl, open(f"{vid}/edl.json", "w"), ensure_ascii=False, indent=1)
print("->", CAM)
