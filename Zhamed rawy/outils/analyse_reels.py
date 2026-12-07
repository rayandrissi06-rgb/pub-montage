"""Analyse des réels Instagram du client : coupes + planche d'images par réel.

Usage (depuis « Zhamed rawy/ ») : ../work/.venv/bin/python outils/analyse_reels.py "Vidéo Insta /kart_group" K
  -> analyse/ref/index.txt     : K01 … (du plus récent au plus ancien) <-> fichier d'origine
  -> analyse/coupes/K01.txt    : instants de coupe détectés (s)
  -> analyse/planches/K01.jpg  : une image par plan (2 s max entre deux images), horodatée
  -> analyse/coupes/resume.tsv : durée, nb de plans, durée moyenne d'un plan
Ne refait pas un réel déjà analysé.
"""
import glob, os, re, subprocess, sys

TW, TH = 216, 384            # vignette 9:16
COLS = 8


def probe(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "default=nw=1", f],
                         capture_output=True, text=True).stdout
    d = dict(l.split("=", 1) for l in out.split() if "=" in l)
    return int(d["width"]), int(d["height"]), float(d["duration"])


def cuts(f, thr=0.28):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-an", "-vf",
                          f"scale=180:-2,select='gt(scene,{thr})',showinfo", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return [float(t) for t in re.findall(r"pts_time:([\d.]+)", err)]


def sample_times(cs, dur, step=2.0):
    bounds = [0.0] + [c for c in cs if 0.2 < c < dur - 0.2] + [dur]
    ts = []
    for a, b in zip(bounds, bounds[1:]):
        n = max(1, int((b - a) // step))
        ts += [a + (b - a) * (i + 0.5) / n for i in range(n)]
    return ts


def sheet(f, ts, out):
    import cv2, numpy as np
    cap = cv2.VideoCapture(f)
    tiles = []
    for t in ts:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, img = cap.read()
        tile = np.full((TH, TW, 3), 40, np.uint8)
        if ok:
            h, w = img.shape[:2]
            k = min(TW / w, TH / h)
            img = cv2.resize(img, (max(1, int(w * k)), max(1, int(h * k))), interpolation=cv2.INTER_AREA)
            y0, x0 = (TH - img.shape[0]) // 2, (TW - img.shape[1]) // 2
            tile[y0:y0 + img.shape[0], x0:x0 + img.shape[1]] = img
        cv2.rectangle(tile, (0, 0), (70, 24), (0, 0, 0), -1)
        cv2.putText(tile, f"{t:.1f}s", (4, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
        tiles.append(tile)
    cap.release()
    while len(tiles) % COLS:
        tiles.append(np.full((TH, TW, 3), 128, np.uint8))
    pad = lambda im: cv2.copyMakeBorder(im, 2, 2, 2, 2, cv2.BORDER_CONSTANT, value=(128, 128, 128))
    grid = np.vstack([np.hstack([pad(t) for t in tiles[r:r + COLS]]) for r in range(0, len(tiles), COLS)])
    cv2.imwrite(out, grid, [cv2.IMWRITE_JPEG_QUALITY, 85])


def main():
    src, prefix = sys.argv[1], sys.argv[2]
    files = sorted(glob.glob(os.path.join(src, "*.mp4")),
                   key=lambda p: int(re.match(r"\d+", os.path.basename(p)).group()), reverse=True)
    os.makedirs("analyse/ref", exist_ok=True)
    idx_path = "analyse/ref/index.txt"
    index = dict(l.rstrip("\n").split("\t") for l in open(idx_path)) if os.path.exists(idx_path) else {}
    known = {v: k for k, v in index.items()}
    n = sum(1 for k in index if k.startswith(prefix))
    for f in files:
        if f not in known:
            n += 1
            known[f] = f"{prefix}{n:02d}"
            index[known[f]] = f
    with open(idx_path, "w") as fh:
        for k in sorted(index):
            fh.write(f"{k}\t{index[k]}\n")

    rows = []
    for f in files:
        k = known[f]
        w, h, dur = probe(f)
        cpath = f"analyse/coupes/{k}.txt"
        if os.path.exists(cpath):
            cs = [float(x) for x in open(cpath).read().split()]
        else:
            cs = cuts(f)
            open(cpath, "w").write("\n".join(f"{c:.2f}" for c in cs) + "\n")
        out = f"analyse/planches/{k}.jpg"
        if not os.path.exists(out):
            sheet(f, sample_times(cs, dur)[:64], out)
        shots = len(cs) + 1
        rows.append((k, os.path.basename(f), f"{w}x{h}", f"{dur:.1f}", shots, f"{dur / shots:.2f}"))
        print(k, rows[-1][2:], flush=True)

    with open("analyse/coupes/resume.tsv", "a+") as fh:
        fh.seek(0)
        have = {l.split("\t")[0] for l in fh}
        for r in rows:
            if r[0] not in have:
                fh.write("\t".join(map(str, r)) + "\n")


if __name__ == "__main__":
    main()
