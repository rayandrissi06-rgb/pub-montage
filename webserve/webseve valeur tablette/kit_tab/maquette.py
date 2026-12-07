"""Maquette fixe de la mise en page (une image) : bande caméra en haut, mot au milieu, tablette nettoyée en bas."""
import sys, cv2, numpy as np
cam = cv2.imread("travail/frames/dji07_100.png"); tab = cv2.imread("travail/frames/sr07_97.png")
TOP, CAM_H, GAP, TAB_H = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), 750
# caméra : visage (2100, 730) à FY de la hauteur de la bande
FY = float(sys.argv[4]); cw = int(1080 / CAM_H * 0); 
ch = int(sys.argv[5]); cw = int(ch * 1080 / CAM_H); cx, cy = 2100, 730
x0 = int(min(max(cx - cw / 2, 0), 3840 - cw)); y0 = int(min(max(cy - FY * ch, 0), 2160 - ch))
band = cv2.resize(cam[y0:y0 + ch, x0:x0 + cw], (1080, CAM_H), interpolation=cv2.INTER_AREA)
# tablette : interface Miro masquée, quadrillage blanchi, encre épaissie
g = cv2.cvtColor(tab, cv2.COLOR_BGR2GRAY).astype(np.float32)
for (a, b, c, d) in [(0, 0, 640, 125), (1590, 0, 2360, 125), (0, 180, 125, 1530), (1850, 1510, 2360, 1640), (0, 1610, 2360, 1640), (2330, 0, 2360, 1640)]:
    g[b:d, a:c] = 245
lo, hi = 70, 215
g = np.clip((g - lo) / (hi - lo), 0, 1)
g = cv2.erode(g, np.ones((3, 3), np.uint8), iterations=2)
paper = np.array([246, 247, 249], np.float32) / 255; ink = np.array([28, 26, 24], np.float32) / 255  # BGR
col = (ink[None, None, :] + (paper - ink)[None, None, :] * g[..., None]) * 255
tb = cv2.resize(col.astype(np.uint8), (1080, TAB_H), interpolation=cv2.INTER_AREA)
can = np.zeros((1920, 1080, 3), np.uint8)
can[TOP:TOP + CAM_H] = band; ty = TOP + CAM_H + GAP; can[ty:ty + TAB_H] = tb
sc = int(sys.argv[6]) / 30; (tw, th), _ = cv2.getTextSize("UPSELL", cv2.FONT_HERSHEY_DUPLEX, sc, 2)
cv2.putText(can, "UPSELL", ((1080 - tw) // 2, TOP + CAM_H + GAP // 2 + th // 2), cv2.FONT_HERSHEY_DUPLEX, sc, (255, 255, 255), 2, cv2.LINE_AA)
cv2.imwrite(sys.argv[7], can); print(sys.argv[7], "caméra", (x0, y0, cw, ch))
