#!/usr/bin/env python3
"""Fabrique la BANDE CAMÉRA (assets/cam.mp4, 1080×680) d'après edl.json : rush DJI 4K paysage recadré — visage à FACE_Y de la
   hauteur (marge au-dessus des cheveux : retour de Reis « on dirait que ma tête va déborder »), assez large pour voir l'iPad et
   la main qui écrit ; cadre alterné 1,0 / 1,1 aux raccords d'une même prise (adoucit la coupe) ; étalonnage webserve retenu
   (« entre standard et naturel », webserve/kit_ws/grades.py) + compensation du rendu + grain léger (comme bake_band.py).
   usage (racine) : KIT_RUSH=… KIT_WORK=… work/.venv/bin/python "webseve valeur tablette/kit_tab/bake_cam.py" <dossier vidéo> [--only i,j]"""
import json, os, statistics, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))   # kit_tab -> webseve valeur tablette -> webserve -> racine (dossier rangé dans webserve/ le 05/11)
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work")); sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
import paths as P
import facepos
import grades as G
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")); from decodage import hw   # décodage matériel des gros rushes (kit/decodage.py)

BW, BH, FPS = 1080, 680, 30
BASE_H = 1540                           # hauteur du cadre à zoom 1,0 dans l'image 4K (largeur = BASE_H × 1080/680 = 2446)
FACE_Y = 0.28
GRAIN = "noise=c0s=5:c0f=t+u"


def face(src, t0, t1):
    pts = [facepos.faces_at(t0 + k * (t1 - t0) / 5, src) for k in range(6)]
    pts = [p for p in pts if p]
    if not pts: return None
    return statistics.median(p[0] for p in pts), statistics.median(p[1] for p in pts)


def crop(sh, src, t0, t1):
    W, H = P.dims(src)
    if "yeux" in sh:                                        # yeux au 1er tiers (règle du 08/11) : webserve/kit_ws/cadre.py
        import cadre as C
        ey_ = C.yeux(src, t0, t1)
        if ey_:
            x, y, w, h, z = C.cadre_yeux(sh, W, H, BASE_H * BW / BH, BW / BH, *ey_); sh["zoom_eff"] = z
            return x, y, w, h
    h = BASE_H / sh.get("zoom", 1.0); w = h * BW / BH
    fc = face(src, t0, t1) if "cx" not in sh else None
    cx = sh.get("cx", fc[0] if fc else W / 2); cy = sh.get("cy", fc[1] if fc else H / 2)
    x = cx - w / 2 + sh.get("dx", 0); y = cy - sh.get("face_y", FACE_Y) * h
    w, h = int(w) - int(w) % 2, int(h) - int(h) % 2
    return int(min(max(x, 0), W - w)), int(min(max(y, 0), H - h)), w, h


def crop_broll(sh, src, t0=None, t1=None):
    """plan de coupe (webserve, accroche caméra seule) au format de la bande caméra : mêmes cx / cy / zoom / face_y que dans la bande
       4:3 de webserve (kit_ws/cadre.py), largeur max = toute l'image (iPhone vertical) ou toute la hauteur (rush paysage)"""
    W, H = P.dims(src)
    if "yeux" in sh and t0 is not None:                     # yeux au 1er tiers (08/11)
        import cadre as C
        ey_ = C.yeux(src, t0, t1)
        if ey_:
            x, y, w, h, z = C.cadre_yeux(sh, W, H, min(W, H * BW / BH), BW / BH, *ey_); sh["zoom_eff"] = z
            return x, y, w, h
    w = min(W, H * BW / BH) / sh.get("zoom", 1.0); h = w * BH / BW
    x = sh.get("cx", W / 2) - w / 2; y = sh.get("cy", H / 2) - sh.get("face_y", 0.5) * h
    w, h = int(w) - int(w) % 2, int(h) - int(h) % 2
    return int(min(max(x, 0), W - w)), int(min(max(y, 0), H - h)), w, h


if __name__ == "__main__":
    vid = sys.argv[1].rstrip("/"); edl = json.load(open(f"{vid}/edl.json")); fps = edl["fps"]
    only = set(map(int, sys.argv[sys.argv.index("--only") + 1].split(","))) if "--only" in sys.argv else None
    starts = []; f0 = 0
    for s in edl["segments"]:
        starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]
    os.makedirs(f"{vid}/build/cam", exist_ok=True); lst = []
    for i, sh in enumerate(edl["shots"]):
        a, b = sh["f"]; n = b - a; out = f"{vid}/build/cam/cam_{i:02d}.mp4"; lst.append(out)
        if only is not None and i not in only and os.path.exists(out): continue
        if sh.get("type") == "broll":                # plan de coupe (webserve, 2026-11-04 : accroches de 45-70 s avant la tablette)
            import cadre as C
            src, t0, t1 = C.source(sh, starts, fps); x, y, w, h = crop_broll(sh, src, t0, t1)
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
            if t0 < 0 or t1 > d - 0.05: raise SystemExit(f"plan {i} : {P.rush_num(src)} {t0:.2f}-{t1:.2f} s hors du clip ({d:.2f} s)")
        else:
            f0_, f1_, tin, src = next(x for x in starts if x[0] <= a < x[1]); t0 = tin + (a - f0_) / fps
            x, y, w, h = crop(sh, src, t0, t0 + n / fps)
        sh["crop"] = [x, y, w, h]
        grade = sh.get("grade") or edl.get("grades", {}).get(P.rush_num(src)) or edl["grade"]
        vf = (f"crop={w}:{h}:{x}:{y},scale={BW}:{BH}:flags=lanczos,format=yuv444p,{grade},{G.RENDU},format=yuv444p,{GRAIN},"
              f"fps={fps},setpts=N/{fps}/TB,format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *hw(src), "-ss", f"{t0:.4f}", "-i", src, "-frames:v", str(n), "-vf", vf, "-an",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p",
                        "-video_track_timescale", "30000", out], check=True)
        print(f"plan {i:02d}  images {a}-{b} ({n / fps:.2f}s)  {P.rush_num(src)} à {t0:.2f}s  cadre {w}x{h}+{x}+{y}", flush=True)
    open(f"{vid}/build/cam/cam.txt", "w").write("".join(f"file '{os.path.basename(p)}'\nduration {(sh['f'][1] - sh['f'][0]) / fps:.6f}\n"
                                                     for p, sh in zip(lst, edl["shots"])))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{vid}/build/cam/cam.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{vid}/assets/cam.mp4"], check=True)
    json.dump(edl, open(f"{vid}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("->", f"{vid}/assets/cam.mp4")
