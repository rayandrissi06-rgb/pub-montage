"""Décodage matériel (VideoToolbox du Mac) pour les GROS rushes seulement — commun à tous les clients.
   Mesuré le 2026-10-20 : DJI HEVC 10 bits 4K 60 i/s (webserve, valeur tablette) -> bande caméra ×3,6 plus rapide, image identique
   (SSIM 1,000) ; mais 1080p 8 bits (Jordan) : aucun gain, et l'enregistrement d'écran de l'iPad (1640×2360 60 i/s) : 2× plus LENT.
   Règle : matériel si HEVC / H.264 / ProRes en 10 bits ou ≥ 3000 px de côté, sinon processeur.
   usage : subprocess.run(["ffmpeg", "-v", "error", "-y", *hw(src), "-ss", f"{t0:.4f}", "-i", src, ...])"""
import functools, subprocess


@functools.lru_cache(maxsize=None)
def hw(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height,pix_fmt",
                        "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().split(",")
    try:
        codec, w, h, pix = r[0], int(r[1]), int(r[2]), r[3]
    except (IndexError, ValueError):
        return ()
    gros = max(w, h) >= 3000 or "10" in pix
    return ("-hwaccel", "videotoolbox") if codec in ("hevc", "h264", "prores") and gros else ()
