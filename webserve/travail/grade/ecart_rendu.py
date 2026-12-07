"""Décalage de couleur propre au RENDU (bande assets/cam.mp4 contre rendu), par canal et par tranche de luminosité : sert à
   recalculer grades.RENDU. Pour contrôler la couleur finale (compensation comprise), utiliser ecart_voulu.py.
   work/.venv/bin/python webserve/travail/grade/ecart_rendu.py <dossier vidéo> <rendu relatif au dossier>"""
import subprocess, sys, numpy as np
V, R = sys.argv[1], sys.argv[2]
def fr(src, n, crop=None):
    vf = f"select=eq(n\\,{n})" + (f",crop={crop}" if crop else "") + ",format=rgb24"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", vf, "-frames:v", "1", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(810, 1080, 3).astype(float)
n_tot = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets",
                            "-of", "csv=p=0", f"{V}/assets/cam.mp4"], capture_output=True, text=True).stdout)
A, B = [], []
for n in np.linspace(80, n_tot - 10, 9).astype(int):
    c = fr(f"{V}/assets/cam.mp4", n); r = fr(f"{V}/{R}", n, "1080:810:0:555")
    m = np.ones((810, 1080), bool); m[360:450, :] = False          # hors sous-titres
    A.append(c[m]); B.append(r[m])
A = np.concatenate(A); B = np.concatenate(B)
for k, ch in enumerate("RGB"):
    x, d = A[:, k], B[:, k] - A[:, k]
    prof = " ".join(f"{d[(x >= lo) & (x < lo + 32)].mean():+4.1f}" if ((x >= lo) & (x < lo + 32)).sum() > 500 else "  . " for lo in range(0, 256, 32))
    print(f"{ch} : écart moyen {d.mean():+.2f}   par tranche de 32 : {prof}")
