"""Aperçu de TOUS les plans de la bande (face caméra et plans de coupe), recadrés exactement comme bake_band.py (kit_ws/cadre.py) :
   2 images par plan (début, fin) + les mots dits. -> build/apercu_plans_N.jpg
   usage (racine) : KIT_RUSH=webserve/rush work/.venv/bin/python webserve/videos/v14_vlog_ryan/apercu_plans.py"""
import json, os, subprocess, sys, numpy as np, cv2
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws"))
import cadre as C
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json")); fps = e["fps"]
starts = []; f0 = 0
for s in e["segments"]: starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]
TW, TH = 320, 240
def grab(src, t, x, y, w, h):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1", "-vf",
                          f"crop={w}:{h}:{x}:{y},scale={TW}:{TH},format=bgr24", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(TH, TW, 3).copy() if len(raw) == TW * TH * 3 else np.full((TH, TW, 3), (0, 0, 160), np.uint8)
def put(im, txt, y, s=0.42):
    cv2.putText(im, txt, (4, y), cv2.FONT_HERSHEY_SIMPLEX, s, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(im, txt, (4, y), cv2.FONT_HERSHEY_SIMPLEX, s, (255, 255, 255), 1, cv2.LINE_AA)
cells = []
for i, sh in enumerate(e["shots"]):
    src, t0, t1 = C.source(sh, starts, fps); x, y, w, h = C.crop(sh, src, t0, t1)
    a, b = sh["f"]; words = " ".join(w_["w"] for w_ in W_ if a / fps - 0.05 <= w_["s"] < b / fps)
    ims = [grab(src, t, x, y, w, h) for t in (t0 + 0.06, max(t0 + 0.06, t1 - 0.08))]
    cell = np.hstack(ims); head = np.full((34, cell.shape[1], 3), 40 if sh["type"] == "cam" else 90, np.uint8)
    put(head, f"{i} {sh['type']} {a / fps:.2f}-{b / fps:.2f}s rush {t0:.1f} z{sh.get('zoom', 1)}", 13); put(head, words[:95], 29, 0.36)
    cells.append(np.pad(np.vstack([head, cell]), ((0, 6), (0, 6), (0, 0))))
per = 12
for k in range(0, len(cells), per):
    ch = cells[k:k + per]
    while len(ch) % 3: ch.append(np.zeros_like(cells[0]))
    cv2.imwrite(f"{VID}/build/apercu_plans_{k // per}.jpg", np.vstack([np.hstack(ch[j:j + 3]) for j in range(0, len(ch), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(len(cells), "plans ->", f"{VID}/build/apercu_plans_*.jpg")
