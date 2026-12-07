#!/usr/bin/env python3
"""Export final des pubs de l'agence d'avocats : remuxe chaque bande-son (assets/mix_<version>.wav) sur le rendu, range dans
   « agence avocats/exports/<vidéo>/ », mesure le niveau (-14 LUFS ± 0,5, crête ≤ -1 dBFS) et fait une planche du FICHIER
   EXPORTÉ (une image par seconde) à regarder.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/kit_mathis/export_jordan.py" <vidéo> <rendu.mp4> <préfixe> [--only A_x,B_y]
   Garde-fous : relecture des reprises faite sur la voix finale (build/relecture.txt plus récent que voice.wav) ; sous-titres
   visibles dans le rendu (leçon de la pub Signé 09, livrée sans un sous-titre) ; durée du rendu = durée du montage."""
import glob, json, os, re, subprocess, sys
import numpy as np

vid, render, prefix = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", vid]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
dossier = sys.argv[sys.argv.index("--dossier") + 1] if "--dossier" in sys.argv else None   # un dossier par script (toutes ses accroches)
edl = json.load(open(f"{vid}/edl.json")); dur = (sum(s["frames"] for s in edl["segments"]) + edl.get("queue", 0)) / edl["fps"]    # + écran de fin tenu (style réf)
video = render if os.path.exists(render) else f"{vid}/{render}"
rel, voice = f"{vid}/build/relecture.txt", f"{vid}/assets/voice.wav"
rep = os.path.splitext(voice)[0] + ".reprises.txt"
if not os.path.exists(rep) or os.path.getmtime(rep) < os.path.getmtime(voice):
    sys.exit(f"REFUSÉ : lancer kit/reprises_fines.py {voice} sur la voix finale")
if not os.path.exists(rel) or os.path.getmtime(rel) < os.path.getmtime(rep):
    sys.exit(f"REFUSÉ : vérifier chaque alerte de {rep} et le noter dans {rel}")
vd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video], capture_output=True, text=True).stdout)
if abs(vd - dur) > 0.1: sys.exit(f"ERREUR : rendu de {vd:.2f} s pour un montage de {dur:.2f} s")
CLIENT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out_dir = f"{CLIENT}/exports/{dossier or os.path.basename(vid)}"; os.makedirs(out_dir, exist_ok=True)


def frame(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", "-vf", "scale=1080:1920",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080)


# sous-titres : texte blanc dans la bande y 1110-1250 (CAP_Y = 1180) au milieu de mots longs, comparé à la même zone sans sous-titre (rendu brut :
# assets/cam.mp4) — au moins 80 % des instants testés
def cam(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", f"{vid}/assets/cam.mp4", "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080)


words = json.load(open(f"{vid}/words.json"))
longs = [w for w in words if w["e"] - w["s"] > 0.25][::max(1, len(words) // 30)][:12]
seen = 0
for w in longs:
    y0, y1 = (1110, 1192) if edl.get("style") == "ref" else (1110, 1250)      # zone sûre Meta : une ligne centrée sur 1150 (style_ref.YS)
    t = (w["s"] + w["e"]) / 2; a, b = frame(t)[y0:y1, 80:1000].astype(int), cam(t)[y0:y1, 80:1000].astype(int)
    seen += ((a > 175) & (a - b > 40)).sum() > 300          # blanc OU jaune (#FFC83D ≈ 200 en gris : un mot-clé seul passait inaperçu)
print(f"contrôle du rendu : sous-titres vus {seen}/{len(longs)}")
if seen < 0.8 * len(longs): sys.exit("ERREUR : le rendu n'a pas ses sous-titres. Rien n'a été exporté.")


def measure(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    z = r[r.rindex("Summary"):]
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", z).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", z).group(1))


has_at = "aac_at" in subprocess.run(["ffmpeg", "-hide_banner", "-encoders"], capture_output=True, text=True).stdout
ESSAIS = ([("aac_at", "anull")] if has_at else []) + [("aac", "anull"), ("aac", "alimiter=limit=0.76:attack=2:release=50:level=disabled"),
                                                      ("aac", "alimiter=limit=0.70:attack=1:release=40:level=disabled")]
outs = []
for mix in sorted(glob.glob(f"{vid}/assets/mix_*.wav")):
    name = os.path.basename(mix)[4:-4]
    if only and name not in only: continue
    out = f"{out_dir}/{prefix}.mp4" if "--nom-seul" in sys.argv else f"{out_dir}/{prefix}_{name.split('_', 1)[-1]}.mp4"
    for codec, af in ESSAIS:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
                        "-c:a", codec, "-b:a", "256k", "-ar", "48000", "-t", f"{dur:.4f}", "-movflags", "+faststart", out], check=True)
        I, pk = measure(out)
        if pk <= -1.0: break
    ok = abs(I + 14) <= 0.5 and pk <= -1.0; outs.append(out)
    print(f"{os.path.relpath(out)}   {I} LUFS, crête {pk} dBFS   {'OK' if ok else '⚠ HORS CIBLE'}")
if outs:
    sheet = f"{vid}/build/planche_export.jpg"; rows = int(dur // 10) + 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", outs[0], "-vf", f"fps=1,scale=180:-2,tile=10x{rows}:padding=3:color=gray",
                    "-frames:v", "1", sheet], check=True)
    print("planche du fichier exporté :", sheet)
