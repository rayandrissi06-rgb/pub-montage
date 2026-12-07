"""Planche des teintes sur une image représentative (vidéo 01, face caméra, recadrée comme dans la bande) :
   brut / standard / naturel / intermédiaire / chaud / ancien, avec leur nom. Lancer depuis la racine :
     work/.venv/bin/python webserve/travail/grade/planche_teintes.py [rush seconde x y w h]"""
import subprocess, sys, os, numpy as np, cv2
sys.path.insert(0, "webserve/kit_ws"); sys.path.insert(0, "kit")
import grades as G, paths as P
os.environ.setdefault("KIT_RUSH", "webserve/rush")
n, t, x, y, w, h = sys.argv[1:7] if len(sys.argv) > 6 else ("0001", "99.0", "0", "706", "1728", "1296")
src = [f"webserve/rush/{f}" for f in os.listdir("webserve/rush") if f"_{n}_D" in f][0]
OUT = "webserve/travail/grade/chaud"; BW, BH = 1080, 810
looks = [("1. BRUT (rush d'origine)", "null"), ("2. STANDARD (type YouTube)", G.look_grade("standard", n)),
         ("3. RETENU (entre standard et naturel)", G.look_grade("retenu", n)), ("4. NATUREL", G.look_grade("naturel", n)),
         ("5. CHAUD", G.look_grade("chaud", n)), ("6. ANCIEN (v1/v2, le bleu)", G.look_grade("ancien", n))]
cells = []
for label, g in looks:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", t, "-i", src, "-frames:v", "1", "-vf",
                          f"crop={w}:{h}:{x}:{y},scale={BW}:{BH}:flags=lanczos,format=yuv444p,{g},format=yuv444p,scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=bgr24", "-f", "rawvideo", "-"],   # couleurs comme dans un lecteur (BT.709)
                         capture_output=True, check=True).stdout
    im = np.frombuffer(raw, np.uint8).reshape(BH, BW, 3).copy()
    bar = np.zeros((70, BW, 3), np.uint8)
    cv2.putText(bar, label, (20, 48), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
    cells.append(np.vstack([bar, im]))
gap = np.zeros((cells[0].shape[0], 16, 3), np.uint8)
rows = [np.hstack([cells[k], gap, cells[k + 1], gap, cells[k + 2]]) for k in (0, 3)]          # 3 par ligne, du moins au plus marqué
sheet = np.vstack([rows[0], np.zeros((16, rows[0].shape[1], 3), np.uint8), rows[1]])
cv2.imwrite(f"{OUT}/planche_teintes.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 92])
print(f"{OUT}/planche_teintes.jpg", sheet.shape)
