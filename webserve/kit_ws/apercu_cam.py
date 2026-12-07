#!/usr/bin/env python3
"""Aperçu des plans FACE CAMÉRA d'une vidéo, avant de fabriquer la bande (complément d'apercu_brolls.py) : pour chaque plan « cam »
   de edl["shots"], l'image du milieu recadrée exactement comme bake_band.py le fera (kit_ws/cadre.py) -> <vidéo>/build/apercu_cam.jpg.
   Sert à vérifier la marge au-dessus de la tête (règle de Reis) et le cadrage des plans larges recadrés (zoom > 1).
   usage (racine) : KIT_RUSH=webserve/rush work/.venv/bin/python webserve/kit_ws/apercu_cam.py <dossier vidéo>"""
import json, os, subprocess, sys, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cadre as C
vid = sys.argv[1].rstrip("/"); e = json.load(open(f"{vid}/edl.json")); fps = e["fps"]
starts = []; f0 = 0
for s in e["segments"]:
    starts.append((f0, f0 + s["frames"], s["in"], s["src"])); f0 += s["frames"]
tiles = []
for k, sh in enumerate(e["shots"]):
    if sh["type"] != "cam": continue
    src, t0, t1 = C.source(sh, starts, fps); x, y, w, h = C.crop(sh, src, t0, t1); tm = (t0 + t1) / 2
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{tm:.3f}", "-i", src, "-frames:v", "1", "-vf", f"crop={w}:{h}:{x}:{y},scale=480:360",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    im = np.frombuffer(raw, np.uint8).reshape(360, 480, 3).copy()
    cv2.putText(im, f"{k} {sh['f'][0] / fps:.1f}s z{sh.get('zoom', 1.0)}", (6, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 2)
    tiles.append(im)
rows = [np.hstack(tiles[i:i + 4] + [np.zeros_like(tiles[0])] * (4 - len(tiles[i:i + 4]))) for i in range(0, len(tiles), 4)]
cv2.imwrite(f"{vid}/build/apercu_cam.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 80])
print(f"{vid}/build/apercu_cam.jpg ({len(tiles)} plans face caméra)")
