"""Contrôle de la couleur finale : rendu contre image VOULUE (rush recadré + étalonnage de l'edl, sans compensation ni grain),
   par canal et par tranche de luminosité. Écarts attendus < ±2/255 si grades.RENDU compense bien le rendu.
   work/.venv/bin/python webserve/travail/grade/ecart_voulu.py <dossier vidéo> <rendu relatif au dossier>"""
import subprocess, sys, json, os, numpy as np
sys.path.insert(0, "kit"); os.environ.setdefault("KIT_RUSH", "webserve/rush"); import paths as P
V, R = sys.argv[1], sys.argv[2]; e = json.load(open(f"{V}/edl.json")); fps = e["fps"]
starts = []; f0 = 0
for s in e["segments"]: starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]
def rgb(src, vf, ss=None):
    raw = subprocess.run(["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.4f}"] if ss is not None else []) + ["-i", src, "-vf", vf + ",format=rgb24",
                          "-frames:v", "1", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(810, 1080, 3).astype(float)
A, B = [], []
for sh in e["shots"]:
    a, b = sh["f"]; n = (a + b) // 2
    if n < 70: continue                                                  # ouverture de la bande
    if sh["type"] == "broll": src, t = P.rush_file(sh["src"]) if len(str(sh["src"])) == 4 else sh["src"], sh["in"] + (n - a) / fps
    else: _, _, tin, src = next(x for x in starts if x[0] <= n < x[1]); t = tin + (n - next(x for x in starts if x[0] <= n < x[1])[0]) / fps
    x, y, w, h = sh["crop"]; g = e["grades"].get(P.rush_num(src)) or e["grade"]
    want = rgb(src, f"crop={w}:{h}:{x}:{y},scale=1080:810:flags=lanczos,format=yuv444p,{g}", t)
    got = rgb(f"{V}/{R}", f"select=eq(n\\,{n}),crop=1080:810:0:555")
    m = np.ones((810, 1080), bool); m[360:450, :] = False
    A.append(want[m]); B.append(got[m])
A = np.concatenate(A); B = np.concatenate(B)
for k, ch in enumerate("RGB"):
    x, d = A[:, k], B[:, k] - A[:, k]
    prof = " ".join(f"{d[(x >= lo) & (x < lo + 32)].mean():+4.1f}" if ((x >= lo) & (x < lo + 32)).sum() > 500 else "  . " for lo in range(0, 256, 32))
    print(f"{ch} : écart moyen {d.mean():+.2f}   par tranche de 32 : {prof}")
