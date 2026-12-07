#!/usr/bin/env python3
"""Aperçu des plans de coupe d'une vidéo, AVANT de fabriquer la bande : pour chaque plan de coupe de edl["shots"], 3 images
   (début, milieu, fin) recadrées exactement comme bake_band.py le fera (kit_ws/cadre.py), avec les mots dits pendant le plan.
   Vérifie aussi que le clip est assez long. -> <vidéo>/build/apercu_brolls.jpg
   usage (racine) : KIT_RUSH=webserve/rush work/.venv/bin/python webserve/kit_ws/apercu_brolls.py <dossier vidéo> [--only i,j]"""
import json, os, subprocess, sys, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadre as C
P = C.P
vid = sys.argv[1].rstrip("/"); e = json.load(open(f"{vid}/edl.json")); W_ = json.load(open(f"{vid}/words.json")); fps = e["fps"]
only = set(map(int, sys.argv[sys.argv.index("--only") + 1].split(","))) if "--only" in sys.argv else None
starts = []; f0 = 0
for s in e["segments"]: starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]
TW, TH = 420, 315


def grab(src, t, x, y, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf",
                          f"crop={w}:{h}:{x}:{y},scale={TW}:{TH},format=bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(TH, TW, 3).copy() if len(raw) == TW * TH * 3 else np.full((TH, TW, 3), (0, 0, 160), np.uint8)


def put(im, txt, y, s=0.5):
    cv2.putText(im, txt, (6, y), cv2.FONT_HERSHEY_SIMPLEX, s, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(im, txt, (6, y), cv2.FONT_HERSHEY_SIMPLEX, s, (255, 255, 255), 1, cv2.LINE_AA)


rows, bad = [], []
for i, sh in enumerate(e["shots"]):
    if sh["type"] != "broll" or (only and i not in only): continue
    src, t0, t1 = C.source(sh, starts, fps); x, y, w, h = C.crop(sh, src, t0, t1)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout)
    if t0 < 0: bad.append(f"plan {i} : {P.rush_num(src)} commence à {t0:.2f} s (avant le début du clip)")
    if t1 > d - 0.05: bad.append(f"plan {i} : {P.rush_num(src)} {t0:.2f}-{t1:.2f} s dépasse la fin du clip ({d:.2f} s)")
    ims = [grab(src, t, x, y, w, h) for t in (t0 + 0.05, (t0 + t1) / 2, min(t1, d) - 0.08)]
    a, b = sh["f"]; words = " ".join(w_["w"] for w_ in W_ if a / fps - 0.05 <= w_["s"] < b / fps)
    head = np.full((44, TW * 3 + 8, 3), 40, np.uint8)
    put(head, f"plan {i}  {a / fps:.2f}-{b / fps:.2f}s ({(b - a) / fps:.1f}s)  {P.rush_num(src)} @ {t0:.2f}  zoom {sh.get('zoom', 1)}  cadre {w}x{h}+{x}+{y}"
        + ("  <1080 : flou !" if w < 1080 else ""), 18)
    put(head, words[:150], 38, 0.45)
    rows.append(np.vstack([head, np.hstack([np.pad(m, ((0, 4), (0, 4), (0, 0))) for m in ims])[:, :TW * 3 + 8]]))
os.makedirs(f"{vid}/build", exist_ok=True)
out = f"{vid}/build/apercu_brolls.jpg"
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(out, f"({len(rows)} plans de coupe)")
for m in bad: print("  ATTENTION", m)
