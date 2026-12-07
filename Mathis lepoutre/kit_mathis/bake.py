#!/usr/bin/env python3
"""Fabrique l'image plein cadre 1080×1920 d'une pub de Mathis d'après edl.json (réalisation à deux caméras).
   usage (racine du projet) : work/.venv/bin/python "Mathis lepoutre/kit_mathis/bake.py" <dossier vidéo> [--only i,j] [--apercu]
   Plans (edl["shots"]) : {"f": [a, b], "type": "cam", "cam": 1 | 3, "zoom": 1.0, "face_y": …, "cx": …}
     - le temps source vient des morceaux (edl["segments"], temps des caméras) : un plan ne chevauche jamais deux morceaux ;
     - caméras horizontales : toujours une fenêtre 9:16 (S.BW × S.BH à zoom 1.0, toute la hauteur) centrée sur le visage
       (face_x, 0,5 par défaut) ; zoom > 1 = fenêtre plus petite, ANCRÉE SUR LE VISAGE ;
       face_y (0-1) impose la hauteur du visage dans le cadre (marge au-dessus de la tête : règle de Reis).
   --apercu : une planche (début / milieu / fin de chaque plan, cadre exact) dans build/apercu.jpg, sans rien fabriquer."""
import json, os, statistics, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sources as S
import etalonnage as G
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit")); from decodage import hw   # décodage matériel des gros rushes (kit/decodage.py)

OW, OH, FPS = 1080, 1920, 30
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
det = cv2.FaceDetectorYN_create(os.path.join(ROOT, "work/models/yunet.onnx"), "", (960, 540), 0.6, 0.3, 50)
GRAIN = "noise=c0s=4:c0f=t+u"


def frame(cam, t, w=960, h=540):
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", S.CAM[cam], "-frames:v", "1", "-vf", f"{S.ROT[cam]},scale={w}:{h}",
                        "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, stdin=subprocess.DEVNULL)
    return np.frombuffer(p.stdout, np.uint8).reshape(h, w, 3).copy() if len(p.stdout) == w * h * 3 else None


def face(cam, t0, t1, n=5):
    """centre du visage (x, y) et hauteur, en pixels de l'image 1920×1080 (médiane sur n images)"""
    pts = []
    for k in range(n):
        im = frame(cam, t0 + (k + 0.5) * (t1 - t0) / n)
        if im is None: continue
        _, f = det.detect(im)
        if f is not None:
            x, y, w, h = max(f, key=lambda r: r[2] * r[3])[:4] * 2; pts.append((x + w / 2, y + h / 2, h))
    if not pts: return None
    return tuple(statistics.median(p[i] for p in pts) for i in range(3))


def crop(sh, t0, t1):
    z = float(sh.get("zoom", 1.0))
    w, h = S.BW / z, S.BH / z
    fc = face(sh["cam"], t0, t1) if "cx" not in sh else (sh["cx"], sh["cy"], 0)
    cx, cy = (fc[0], fc[1]) if fc else (S.SRC_W / 2, S.SRC_H * 0.35)
    x = cx - sh.get("face_x", 0.5) * w                                     # visage centré (ou à face_x) dans la fenêtre
    y = cy - sh["face_y"] * h if "face_y" in sh else cy - (cy / S.SRC_H) * h
    w, h = int(w) - int(w) % 2, int(h) - int(h) % 2
    return int(min(max(x, 0), S.SRC_W - w)), int(min(max(y, 0), S.SRC_H - h)), w, h


def source(edl, sh):
    a, b = sh["f"]; f0 = 0
    for sg in edl["segments"]:
        f1 = f0 + sg["frames"]
        if f0 <= a < f1:
            if b > f1: raise SystemExit(f"le plan {sh['f']} chevauche deux morceaux (frontière à l'image {f1}) : coupe-le")
            return sg["in"] + (a - f0) / FPS, sg["in"] + (b - f0) / FPS
        f0 = f1
    raise SystemExit(f"plan {sh['f']} hors du montage")


def segment(edl, sh):
    f0 = 0
    for sg in edl["segments"]:
        if f0 <= sh["f"][0] < f0 + sg["frames"]: return sg
        f0 += sg["frames"]
    raise SystemExit(f"plan {sh['f']} hors du montage")


CADRE_W, CADRE_Y = 800, 460          # témoignage : vidéo du client dans un cadre arrondi 800 × 1422 (y 460-1882) sur un fond flou d'elle-même
                                     # (zone sûre Meta : en-tête logo + nom à 310-430 au-dessus, preuve.temoin)
# visage du témoin au-dessus du sous-titre (y 1150) : Steve a les yeux à 45 % de sa vidéo, la bouche à 55 % -> image grossie ×1,3 et
# calée en bas (le plafond de la voiture sort) : yeux ~865, bouche ~1050 ; Lenny (bouche ~990) tel quel. nom : (zoom, ancrage 0-1)
TEMOIN_CADRAGE = {"steve": (1.3, 1.0)}


def masque(vid, w, h, r=44):
    p = f"{vid}/build/plans/masque_{w}x{h}.png"
    if not os.path.exists(p):
        m = np.zeros((h, w), np.uint8); cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
        for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)): cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
        cv2.imwrite(p, m)
    return p


def autre(vid, edl, sh, n, out):
    """plan qui n'est pas une caméra du studio : « temoin » (la vidéo du client, son temps = celui du morceau) ou « broll » (plan
       d'illustration : src, t0 ; mode « plein » = recadré plein cadre, « cadre » = comme un témoignage)"""
    miroir = False
    if sh["type"] == "temoin":
        t0, _ = source(edl, sh); sg = segment(edl, sh); src = sg["video"]; mode = "cadre"; miroir = sg["temoin"] in S.MIROIR
    else:
        src, t0, mode = sh["src"], float(sh.get("t0", 0.0)), sh.get("mode", "plein")
    base = f"setpts=PTS-STARTPTS,fps={FPS}" + (",hflip" if miroir else "")
    if mode == "cadre":
        cw = CADRE_W; ch = round(cw * 16 / 9 / 2) * 2; m = masque(vid, cw, ch)
        z, fy = TEMOIN_CADRAGE.get(sg["temoin"], (1.0, 0.5)) if sh["type"] == "temoin" else (1.0, 0.5)
        zw, zh = round(cw * z / 2) * 2, round(ch * z / 2) * 2
        fc = (f"[0:v]{base},split[a][b];"
              f"[a]scale={OW}:{OH}:force_original_aspect_ratio=increase,crop={OW}:{OH},gblur=sigma=30:steps=2,eq=brightness=-0.17:saturation=1.15[bg];"
              f"[b]scale={zw}:{zh}:force_original_aspect_ratio=increase:flags=lanczos,crop={cw}:{ch}:(iw-{cw})/2:(ih-{ch})*{fy},{G.TEMOIN},format=rgba[fg0];"
              f"[1:v]format=gray[m];[fg0][m]alphamerge[fg];"
              f"[bg][fg]overlay=(W-w)/2:{sh.get('y', CADRE_Y)}:format=auto,format=yuv444p,{G.RENDU},format=yuv420p[v]")
        inputs = ["-ss", f"{t0:.4f}", "-i", src, "-loop", "1", "-i", m]
    else:
        cx = sh.get("cx", 0.5)
        fc = (f"[0:v]{base},scale={OW}:{OH}:force_original_aspect_ratio=increase:flags=lanczos,crop={OW}:{OH}:(iw-{OW})*{cx}:(ih-{OH})/2,"
              f"format=yuv444p,{sh.get('grade', G.BROLL)},{G.RENDU},format=yuv444p,{GRAIN},format=yuv420p[v]")
        inputs = ["-ss", f"{t0:.4f}", "-i", src]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n), "-an",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p",
                    "-video_track_timescale", "30000", out], check=True, stdin=subprocess.DEVNULL)
    print(f"plan {sh['f'][0]}-{sh['f'][1]} ({n / FPS:.2f}s)  {sh['type']} {os.path.basename(src)} à {t0:.2f}s  ({mode})", flush=True)


def main():
    vid = sys.argv[1].rstrip("/"); edl = json.load(open(f"{vid}/edl.json"))
    only = set(map(int, sys.argv[sys.argv.index("--only") + 1].split(","))) if "--only" in sys.argv else None
    os.makedirs(f"{vid}/build/plans", exist_ok=True); os.makedirs(f"{vid}/assets", exist_ok=True)
    if "--apercu" in sys.argv:
        tiles = []
        for i, sh in enumerate(edl["shots"]):
            if sh.get("type", "cam") != "cam":
                im = np.zeros((320, 540, 3), np.uint8)
                cv2.putText(im, f"{i} {sh['type']} {sh.get('nom', os.path.basename(sh.get('src', '')))[:28]}", (8, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 255), 1)
                tiles.append(im); continue
            t0, t1 = source(edl, sh); x, y, w, h = crop(sh, t0, t1); row = []
            for t in (t0 + 0.05, (t0 + t1) / 2, t1 - 0.05):
                im = frame(sh["cam"], t, S.SRC_W, S.SRC_H)
                im = cv2.resize(im[y:y + h, x:x + w], (180, 320)) if im is not None else np.zeros((320, 180, 3), np.uint8)
                cv2.putText(im, f"{i} c{sh['cam']} z{sh.get('zoom', 1)}", (4, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
                cv2.putText(im, f"{sh['f'][0] / FPS:.1f}s", (4, 312), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1)
                row.append(im)
            tiles.append(np.hstack(row))
        cols = 4; blank = np.zeros_like(tiles[0]); tiles += [blank] * (-len(tiles) % cols)
        sheet = np.vstack([np.hstack(tiles[k:k + cols]) for k in range(0, len(tiles), cols)])
        cv2.imwrite(f"{vid}/build/apercu.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 82]); print("->", f"{vid}/build/apercu.jpg"); return
    grade = G.REF if edl.get("style") == "ref" else edl.get("grade", G.RETENU); lst = []
    for i, sh in enumerate(edl["shots"]):
        a, b = sh["f"]; n = b - a; out = f"{vid}/build/plans/p{i:02d}.mp4"; lst.append(out)
        if only is not None and i not in only and os.path.exists(out): continue
        if sh.get("type", "cam") != "cam": autre(vid, edl, sh, n, out); continue
        t0, t1 = source(edl, sh); x, y, w, h = crop(sh, t0, t1); sh["crop"] = [x, y, w, h]
        cr = f"crop={w}:{h}:{x}:{y}," if (w, h) != (S.SRC_W, S.SRC_H) else ""
        vf = (f"{S.ROT[sh['cam']]},{cr}scale={OW}:{OH}:flags=lanczos,format=yuv444p,{grade},{G.RENDU},format=yuv444p,{GRAIN},"
              f"setpts=PTS-STARTPTS,fps={FPS},format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *hw(S.CAM[sh["cam"]]), "-ss", f"{t0:.4f}", "-i", S.CAM[sh["cam"]], "-frames:v", str(n), "-vf", vf, "-an",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p",
                        "-video_track_timescale", "30000", out], check=True, stdin=subprocess.DEVNULL)
        print(f"plan {i:02d}  images {a}-{b} ({n / FPS:.2f}s)  caméra {sh['cam']} à {t0:.2f}s  zoom {sh.get('zoom', 1.0)}  cadre {w}x{h}+{x}+{y}", flush=True)
    dl = [(sh['f'][1] - sh['f'][0]) / FPS for sh in edl["shots"]]
    q = edl.get("queue", 0)
    if q:       # écran de fin : la dernière image tenue q images (voix muette, musique qui s'éteint ; sous la carte de fin, floue)
        out = f"{vid}/build/plans/queue.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", lst[-1], "-vf", f"tpad=stop_mode=clone:stop={q}", "-an",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-g", "15", "-pix_fmt", "yuv420p",
                        "-video_track_timescale", "30000", out], check=True, stdin=subprocess.DEVNULL)
        lst[-1] = out; dl[-1] += q / FPS
        print(f"queue : dernière image tenue {q} images ({q / FPS:.2f} s)")
    open(f"{vid}/build/plans/liste.txt", "w").write("".join(f"file '{os.path.basename(p)}'\nduration {d:.6f}\n" for p, d in zip(lst, dl)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{vid}/build/plans/liste.txt", "-c", "copy",
                    "-movflags", "+faststart", f"{vid}/assets/cam.mp4"], check=True)
    json.dump(edl, open(f"{vid}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("->", f"{vid}/assets/cam.mp4")
    if edl.get("style") == "ref":
        # fond des scènes de cartes (style de la réf) : la même image, très floue et assombrie, en demi-définition (le flou la cache)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{vid}/assets/cam.mp4", "-vf",
                        "scale=540:960,gblur=sigma=20:steps=3,eq=saturation=1.12,colorlevels=romax=0.46:gomax=0.44:bomax=0.42,format=yuv420p",
                        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-g", "15", "-video_track_timescale", "30000",
                        "-movflags", "+faststart", f"{vid}/assets/cam_flou.mp4"], check=True)
        print("->", f"{vid}/assets/cam_flou.mp4")


if __name__ == "__main__":
    main()
