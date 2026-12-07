#!/usr/bin/env python3
"""Fabrique la vidéo de base (plans recadrés sur le visage + étalonnage) d'après edl.json.
   usage: bake_video.py <ad_dir> [--only i,j]   -> <ad_dir>/assets/cam.mp4"""
import json, subprocess, sys, os, statistics
sys.path.insert(0, "work")
ad = sys.argv[1]; edl = json.load(open(f"{ad}/edl.json")); fps = edl["fps"]; src = edl.get("source")
only = set(map(int, sys.argv[3].split(","))) if len(sys.argv) > 3 else None
SW, SH, BASE_W, FACE_Y = 1728, 3072, 1052, 0.315      # cadrage de base : visage au tiers haut
starts = []; f0 = 0
for s in edl["segments"]:
    starts.append((f0, f0 + s["frames"], s["in"], s.get("src", src))); f0 += s["frames"]
def src_time(f):
    """-> (rush, seconde dans le rush) de l'image f du montage"""
    for a, b, tin, ssrc in starts:
        if a <= f < b: return ssrc, tin + (f - a) / fps
    raise ValueError(f)
import facepos
os.makedirs(f"{ad}/build", exist_ok=True); lst = []
for i, sh in enumerate(edl["shots"]):
    a, b = sh["f"]; n = b - a; out = f"{ad}/build/shot_{i:02d}.mp4"; lst.append(out)
    if only is not None and i not in only and os.path.exists(out): continue
    if sh["type"] == "broll":
        ssrc, t0 = sh["src"], sh["in"]; x, y, w, h = 0, 0, SW, SH
    else:
        ssrc, t0 = src_time(a); t1 = t0 + n / fps
        if src_time(b - 1)[0] != ssrc: raise SystemExit(f"le plan {i} chevauche deux rushes : coupe-le à la frontière")
        if facepos.det_src != ssrc: facepos.det_src = ssrc
        pts = [facepos.faces_at(t0 + k * (t1 - t0) / 5, ssrc) for k in range(6)]
        pts = [p for p in pts if p]
        cx = statistics.median(p[0] for p in pts); cy = statistics.median(p[1] for p in pts)
        if sh["zoom"] == "wide": w = 1350; h = round(w * 16 / 9); y = SH - h
        else: w = round(BASE_W / sh["zoom"]); h = round(w * 16 / 9); y = cy - FACE_Y * h
        w -= w % 2; h -= h % 2
        x = int(min(max(cx - w / 2, 0), SW - w)); y = int(min(max(y, 0), SH - h))
        sh["crop"] = [x, y, w, h]
    sharp = ",unsharp=5:5:0.35:5:5:0.0" if w < 1080 else ""
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos{sharp},{sh.get('grade') or edl.get('grades', {}).get(os.path.basename(ssrc)[-10:-6]) or edl['grade']},fps={fps},setpts=N/{fps}/TB,format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t0:.4f}","-i",ssrc,"-frames:v",str(n),"-vf",vf,"-an",
                    "-c:v","libx264","-preset","medium","-crf","14","-g","15","-pix_fmt","yuv420p","-video_track_timescale","30000",out], check=True)
    print(f"plan {i:02d}  images {a}-{b} ({n/fps:.2f}s)  source {t0:.2f}s  cadre {w}x{h}+{x}+{y}", flush=True)
open(f"{ad}/build/shots.txt","w").write("".join(f"file '{os.path.basename(p)}'\nduration {(sh['f'][1]-sh['f'][0])/fps:.6f}\n" for p, sh in zip(lst, edl["shots"])))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{ad}/build/shots.txt","-c","copy",
                "-movflags","+faststart",f"{ad}/assets/cam.mp4"], check=True)
json.dump(edl, open(f"{ad}/edl.json","w"), ensure_ascii=False, indent=1)
print("->", f"{ad}/assets/cam.mp4")
