#!/usr/bin/env python3
"""Export final « valeur tablette » : remuxe chaque bande-son (assets/mix_<version>.wav) sur le rendu, range dans
   « webseve valeur tablette/exports/<vidéo>/ », mesure le niveau (-14 LUFS ± 0,5, crête ≤ -1 dBFS) et fait la planche du fichier
   exporté (une image par seconde) à regarder.
   usage (racine) : work/.venv/bin/python "webseve valeur tablette/kit_tab/export_tab.py" <dossier vidéo> renders/x.mp4 <Préfixe> [--only A_x]
   Refuse si : reprises_fines n'a pas tourné sur la voix finale ; pas de mot sous la bande caméra ; pas de tablette en écran partagé ;
   pas de noir en haut et en bas."""
import math, glob, json, os, re, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compose_tab import CAM_TOP, CAM_H, TAB_TOP, TAB_H, HOOK_TOP, CAP_OFF

vid, render, prefix = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", vid]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
edl = json.load(open(f"{vid}/edl.json")); dur = sum(s["frames"] for s in edl["segments"]) / edl["fps"]
MAX_DUR = 180.0   # règle de l'utilisateur (2026-10-20) : jamais plus de 3 min, sinon Instagram ne propose plus la vidéo à une nouvelle audience
# règle de l'utilisateur (2026-10-20, valeur tablette) : plutôt que de couper des phrases, ACCÉLÉRER le moins possible pour passer sous
# 3 min (image + son ensemble, hauteur de voix gardée : webserve/kit_ws/accelerer.py) ; au-delà de ×1,12 ça s'entend -> refus
FAC = 1.0
if dur > MAX_DUR:
    FAC = math.ceil(dur / 178.5 * 200) / 200
    if FAC > 1.12: raise SystemExit(f"REFUSÉ : montage de {dur:.1f} s : il faudrait ×{FAC:g} (> ×1,12, ça s'entendrait) — revoir le montage")
    print(f"montage de {dur:.1f} s (> 3 min) : export accéléré ×{FAC:g} -> {dur / FAC:.1f} s")
words = json.load(open(f"{vid}/words.json"))
video = render if os.path.exists(render) else f"{vid}/{render}"
voice = f"{vid}/assets/voice.wav"; rep = f"{vid}/assets/voice.reprises.txt"
if not os.path.exists(rep) or os.path.getmtime(rep) < os.path.getmtime(voice):
    raise SystemExit(f"REFUSÉ : lancer kit/reprises_fines.py {voice} (voice.reprises.txt absent ou plus ancien que la voix)")
html = open(f"{vid}/index.html").read()
ts = float(re.search(r'tl\.fromTo\("#tabwrap".*?\},([\d.]+)\);', html).group(1)) - 0.3
out_dir = os.path.join(os.path.dirname(os.path.dirname(vid)), "exports", os.path.basename(vid)); os.makedirs(out_dir, exist_ok=True)


def frame(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", "-vf", "scale=1080:1920",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080)


longs = [w for w in words if w["e"] - w["s"] > 0.25][::max(1, len(words) // 40)][:14]
seen = 0
for w in longs:
    t = (w["s"] + w["e"]) / 2; y = (CAM_TOP if t > ts + 1 else HOOK_TOP) + CAP_OFF
    seen += (frame(t)[y - 25:y + 25, 200:880] > 225).sum() > 60
f = frame(min(dur - 1, ts + (dur - ts) * 0.6))
tab_ok = f[TAB_TOP + 20:TAB_TOP + TAB_H - 20].mean() > 200
black_ok = f[:CAM_TOP - 10].mean() < 6 and f[TAB_TOP + TAB_H + 10:].mean() < 6
print(f"contrôle du rendu : mots vus {seen}/{len(longs)}, tablette {'OK' if tab_ok else 'NON'}, noir haut/bas {'OK' if black_ok else 'NON'}")
if seen < 0.8 * len(longs) or not (tab_ok and black_ok):
    sys.exit("ERREUR : le rendu ne ressemble pas au montage attendu. Rien n'a été exporté.")


def measure(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    z = r[r.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", z).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", z).group(1))


has_at = "aac_at" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
ESSAIS = ([("aac_at", "anull")] if has_at else []) + [("aac", "anull"), ("aac", "alimiter=limit=0.76:attack=2:release=50:level=disabled")]
outs = []
for mix in sorted(glob.glob(f"{vid}/assets/mix_*.wav")):
    name = os.path.basename(mix)[4:-4]
    if only and name not in only: continue
    out = f"{out_dir}/{prefix}_{name}.mp4"
    final, out = out, (out if FAC == 1 else f"{out_dir}/.plein_{prefix}_{name}.mp4")
    for codec, af in ESSAIS:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
                        "-c:a", codec, "-b:a", "256k", "-ar", "48000", "-t", f"{dur:.4f}", "-movflags", "+faststart", out], check=True)
        I, pk = measure(out)
        if pk <= -1.0: break
    if FAC > 1:
        r = subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit_ws", "accelerer.py"),
                            out, f"{FAC:g}", final], capture_output=True, text=True, check=True)
        os.remove(out); out = final; I, pk = measure(out); print("  " + r.stdout.strip().splitlines()[-1])
    outs.append(out); print(f"{out}   {I} LUFS, crête {pk} dBFS   {'OK' if abs(I + 14) <= 0.5 and pk <= -1.0 else '⚠ HORS CIBLE'}")
if outs:
    sheet = f"{vid}/build/planche_export.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", outs[0], "-vf", f"fps=1,scale=150:-2,tile=12x{int(dur / FAC // 12) + 1}:padding=3:color=gray",
                    "-frames:v", "1", sheet], check=True)
    print("planche du fichier exporté :", sheet)
