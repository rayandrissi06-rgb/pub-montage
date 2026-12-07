#!/usr/bin/env python3
"""Accélère un export fini (image + son) pour passer sous 3 minutes — règle de l'utilisateur (2026-10-20) : au-delà de 3 min,
   Instagram ne propose plus la vidéo à une nouvelle audience. La hauteur de la voix est conservée (atempo), toutes les images
   sont gardées (la cadence passe de 30 à 30×facteur i/s : ×1,1 -> 33 i/s, aucune image sautée) ; mots, plans et musique
   restent synchronisés puisque tout est accéléré ensemble. Facteur raisonnable : 1,05 à 1,1 (au-delà, ça s'entend).
   Mesure ensuite la durée, le niveau (-14 LUFS) et la crête du fichier produit.
   usage (racine) : python3 webserve/kit_ws/accelerer.py <export.mp4> <facteur> <sortie.mp4>
   ex. : python3 webserve/kit_ws/accelerer.py webserve/exports/v03_show_up_rate/Webserve_V03_ShowUpRate_v8_A_AlwaysBeside.mp4 1.1 \
                 webserve/exports/v03_show_up_rate/Webserve_V03_ShowUpRate_v9_A_AlwaysBeside.mp4"""
import re, subprocess, sys

src, fac, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
if not 1.0 < fac <= 1.25: sys.exit("facteur attendu entre 1,0 et 1,25 (au-delà de 1,1 la voix s'entend accélérée)")


def probe(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration",
                        "-of", "default=nw=1", p], capture_output=True, text=True).stdout
    num, den = re.search(r"r_frame_rate=(\d+)/(\d+)", r).groups()
    return float(re.search(r"duration=([\d.]+)", r).group(1)), int(num) / int(den)


def measure(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    z = r[r.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", z).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", z).group(1))


d0, fps0 = probe(src)
fps = fps0 * fac
print(f"{src} : {d0:.2f} s à {fps0:g} i/s -> ×{fac:g} : {d0 / fac:.2f} s à {fps:g} i/s")
codec = "aac_at" if "aac_at" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout else "aac"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"setpts=PTS/{fac}", "-r", f"{fps:.6g}", "-af", f"atempo={fac}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-profile:v", "high",
                "-c:a", codec, "-b:a", "256k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
d1, fps1 = probe(out); I, pk = measure(out)
ok = d1 < 180 and abs(I + 14) <= 0.5 and pk <= -1.0
print(f"{out} : {d1:.2f} s ({int(d1 // 60)} min {d1 % 60:04.1f}) à {fps1:g} i/s, {I} LUFS, crête {pk} dBFS   {'OK' if ok else '⚠ À VÉRIFIER'}")
if d1 >= 180: print("⚠ encore ≥ 3 min : facteur plus grand, ou retirer des phrases entières")
