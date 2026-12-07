#!/usr/bin/env python3
"""Fabrique la vidéo de base (plans recadrés sur le visage + étalonnage) d'après edl.json.
   usage: bake_video.py <ad_dir> [--only i,j]   -> <ad_dir>/assets/cam.mp4"""
import json, subprocess, sys, os, statistics
sys.path.insert(0, "work")
import paths as P
ad = sys.argv[1]; edl = json.load(open(f"{ad}/edl.json")); fps = edl["fps"]; src = edl.get("source")
only = set(map(int, sys.argv[3].split(","))) if len(sys.argv) > 3 else None
SW, SH, BASE_W, FACE_Y = 1728, 3072, 1052, 0.315      # cadrage de base : visage au tiers haut
# Signé 19/11 (« plein de mauvais cuts ») : hauteur du visage FIXE pour toute la pub (edl["face_y"]) — avec 0,315 le plan le plus large,
# qui ne peut pas recentrer, gardait le visage à ~39 % et chaque changement de zoom faisait sauter la tête de ~130 px.
FACE_Y = float(edl.get("face_y", FACE_Y))
starts = []; f0 = 0
for s in edl["segments"]:
    starts.append((f0, f0 + s["frames"], s["in"], s.get("src", src))); f0 += s["frames"]
def src_time(f):
    """-> (rush, seconde dans le rush) de l'image f du montage"""
    for a, b, tin, ssrc in starts:
        if a <= f < b: return ssrc, tin + (f - a) / fps
    raise ValueError(f)
import facepos
from decodage import hw   # décodage matériel des gros rushes (kit/decodage.py)
import flou_noms
os.makedirs(f"{ad}/build", exist_ok=True); lst = []
for i, sh in enumerate(edl["shots"]):
    a, b = sh["f"]; n = b - a; out = f"{ad}/build/shot_{i:02d}.mp4"; lst.append(out)
    if only is not None and i not in only and os.path.exists(out): continue
    if sh["type"] == "broll":
        ssrc, t0 = sh["src"], sh["in"]; x, y, w, h = 0, 0, *P.dims(ssrc)
        if sh.get("broll_crop"): x, y, w, h = sh["broll_crop"]        # Signé 15+ (06/11) : zoom sur un détail du plan de coupe (total du devis)
    else:
        ssrc, t0 = src_time(a); t1 = t0 + n / fps
        if src_time(b - 1)[0] != ssrc: raise SystemExit(f"le plan {i} chevauche deux rushes : coupe-le à la frontière")
        if facepos.det_src != ssrc: facepos.det_src = ssrc
        pts = [facepos.faces_at(t0 + k * (t1 - t0) / 5, ssrc) for k in range(6)]
        pts = [p for p in pts if p]
        cx = statistics.median(p[0] for p in pts); cy = statistics.median(p[1] for p in pts)
        sw, shh = P.dims(ssrc); k = sw / SW          # cadres proportionnels à la taille du rush (copie .LRF 720×1280 : k = 0,42)
        if sh["zoom"] == "wide": w = round(1350 * k); h = round(w * 16 / 9); y = shh - h
        else: w = round(BASE_W * k / sh["zoom"]); h = round(w * 16 / 9); y = cy - FACE_Y * h
        w -= w % 2; h -= h % 2
        x = int(min(max(cx - w / 2, 0), sw - w)); y = int(min(max(y, 0), shh - h))
        sh["crop"] = [x, y, w, h]
    sharp = ",unsharp=5:5:0.35:5:5:0.0" if w < 1080 else ""
    gel = int(sh.get("gel", 0))         # Signé 15+ (06/11) : les `gel` dernières images = la dernière vraie image tenue (fin de pub : il quitte la caméra des yeux)
    gd = int(sh.get("gel_debut", 0))    # Signé 19/11 : les `gel_debut` premières images = la 1re image où il regarde l'objectif (regard qui revient du côté)
    if gel + gd >= n - 1: gel, gd = max(0, min(gel, n - 2)), 0
    tenue = ""
    if gel or gd:
        tenue = f",trim=start_frame={gd}:end_frame={n - gel},setpts=PTS-STARTPTS,tpad=start_mode=clone:start={gd}:stop_mode=clone:stop={gel}"
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos{sharp},{sh.get('grade') or edl.get('grades', {}).get(P.rush_num(ssrc)) or edl['grade']},fps={fps}{tenue},setpts=N/{fps}/TB,format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-y",*hw(ssrc),"-ss",f"{t0:.4f}","-i",ssrc,"-frames:v",str(n),"-vf",vf,"-an",
                    "-c:v","libx264","-preset","medium","-crf","14","-g","15","-pix_fmt","yuv420p","-video_track_timescale","30000",out], check=True)
    fl = flou_noms.spec_pour(ssrc)      # Signé 07/11 : noms des prospects floutés (<client>/flous/flous.json), flou qui suit l'image
    if fl: flou_noms.flouter(out, fl[0], fl[1], fps)
    print(f"plan {i:02d}  images {a}-{b} ({n/fps:.2f}s)  source {t0:.2f}s  cadre {w}x{h}+{x}+{y}", flush=True)
open(f"{ad}/build/shots.txt","w").write("".join(f"file '{os.path.basename(p)}'\nduration {(sh['f'][1]-sh['f'][0])/fps:.6f}\n" for p, sh in zip(lst, edl["shots"])))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{ad}/build/shots.txt","-c","copy",
                "-movflags","+faststart",f"{ad}/assets/cam.mp4"], check=True)
json.dump(edl, open(f"{ad}/edl.json","w"), ensure_ascii=False, indent=1)
print("->", f"{ad}/assets/cam.mp4")
