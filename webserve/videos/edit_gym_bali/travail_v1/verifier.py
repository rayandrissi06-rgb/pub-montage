"""Contrôle de l'export : format, durée, rotation, niveau sonore, et planche d'une image au milieu de chaque plan."""
import importlib.util, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ICI)
spec = importlib.util.spec_from_file_location("r", "travail/rendu.py"); r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
f = sys.argv[1] if len(sys.argv) > 1 else r.SORTIE
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height,r_frame_rate,"
                                  "color_transfer,sample_rate:stream_side_data=rotation", "-of", "json", f], capture_output=True, text=True).stdout)
print(json.dumps(info, indent=0)[:900])
lu = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\n".join(l.strip() for l in lu.splitlines()[-12:] if any(k in l for k in ("I:", "LRA:", "Peak:"))))
font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 26)
t, ims = 0.0, []
for i, (rush, s, n, note) in enumerate(r.PLAN):
    d = n * r.IMG_PAR_TEMPS / r.FPS
    for k, frac in enumerate((0.15, 0.85)):
        out = f"apercus/verif_{i:02d}_{k}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t + d * frac:.3f}", "-i", f, "-frames:v", "1", "-vf", "scale=216:384", out], check=True)
        ims.append((out, f"{i} {t + d * frac:.1f}s"))
    t += d
COL = 12; W, H = 216, 384
sheet = Image.new("RGB", (COL * (W + 4), ((len(ims) - 1) // COL + 1) * (H + 4)), "black"); dr = ImageDraw.Draw(sheet)
for j, (p, lab) in enumerate(ims):
    x, y = (j % COL) * (W + 4), (j // COL) * (H + 4); sheet.paste(Image.open(p), (x, y))
    dr.rectangle([x, y + H - 34, x + 150, y + H], fill="black"); dr.text((x + 4, y + H - 32), lab, font=font, fill="yellow")
    os.remove(p)
sheet.save("apercus/verif_export.jpg", quality=80); print("planche : apercus/verif_export.jpg")
