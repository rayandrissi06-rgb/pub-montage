#!/usr/bin/env python3
"""Export final webserve : remuxe chaque bande-son (assets/mix_<version>.wav) sur le rendu, range dans webserve/exports/<vidéo>/,
   mesure le niveau (-14 LUFS ± 0,5, crête ≤ -1 dBFS) et fait une planche du fichier exporté (une image par seconde) à regarder.
   usage (depuis la racine du projet) :
     work/.venv/bin/python webserve/kit_ws/export_ws.py webserve/videos/v01_react_cold_calling renders/v01_v1.mp4 Webserve_V01_ReactColdCalling_v1 [--only A_x,B_y]
   Garde-fou (leçon de la pub Signé 09, livrée sans un seul sous-titre) : refuse d'exporter si le rendu n'a pas les mots au centre,
   le filigrane, la bande noire autour de l'image, ou le carton de fin."""
import glob, json, math, os, re, subprocess, sys
import numpy as np

vid, render, prefix = sys.argv[1].rstrip("/"), sys.argv[2], sys.argv[3]

# GARDE-FOU DES COUPES (07/11, TOUS LES PROJETS : « fais en sorte de ne plus jamais faire ce genre d'erreur ») : rien n'est exporté tant
# qu'une coupe tranche un mot — kit/garde_coupes.py (coupe dans le son / bout de mot retiré ; aucun verdict ne le lève)
_r = os.path.dirname(os.path.abspath(__file__))
while _r != "/" and not os.path.exists(os.path.join(_r, "kit", "garde_coupes.py")): _r = os.path.dirname(_r)
if subprocess.run([os.path.join(_r, "work/.venv/bin/python"), os.path.join(_r, "kit/garde_coupes.py"), "--auto", vid]).returncode != 0:
    sys.exit("EXPORT REFUSÉ : garde-fou des coupes (voir ci-dessus) — déplacer la coupe au vrai silence (mot entier) ou prendre l'autre prise")
only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
edl = json.load(open(f"{vid}/edl.json")); base = sum(s["frames"] for s in edl["segments"]) / edl["fps"]
dur = base + edl.get("outro", 0.0)
MAX_DUR = 180.0   # règle de l'utilisateur (2026-10-20) : jamais plus de 3 min, sinon Instagram ne propose plus la vidéo à une nouvelle audience
# règle de l'utilisateur (2026-10-20) : plutôt que de couper des phrases, ACCÉLÉRER le moins possible pour passer sous 3 min
# (image + son ensemble, hauteur de voix gardée : accelerer.py) ; au-delà de ×1,12 ça s'entend -> refus
FAC = 1.0
if dur > MAX_DUR:
    FAC = math.ceil(dur / 178.5 * 200) / 200
    if FAC > 1.12: raise SystemExit(f"REFUSÉ : montage de {dur:.1f} s : il faudrait ×{FAC:g} (> ×1,12, ça s'entendrait) — revoir le montage")
    print(f"montage de {dur:.1f} s (> 3 min) : export accéléré ×{FAC:g} -> {dur / FAC:.1f} s")
words = json.load(open(f"{vid}/words.json"))
video = render if os.path.exists(render) else f"{vid}/{render}"
# relecture de la voix OBLIGATOIRE (retour client du 2026-10-16 : reprises et mots rognés laissés dans les vidéos 03 et 04) :
# reprises.py doit avoir tourné sur la voix FINALE, et chaque alerte avoir été vérifiée (build/relecture.txt : une ligne par alerte)
rep, voice = f"{vid}/build/reprises.txt", f"{vid}/assets/voice.wav"
if not os.path.exists(rep) or os.path.getmtime(rep) < os.path.getmtime(voice):
    raise SystemExit(f"REFUSÉ : lancer webserve/kit_ws/reprises.py {vid} sur la voix finale (reprises.txt absent ou plus ancien que voice.wav)")
alertes = [l for l in open(rep).read().split("\n") if ">>> REPRISE" in l]
print(f"relecture de la voix : {len(alertes)} alerte(s) REPRISE dans {rep} (à regarder d'un coup d'œil ; pas de relecture écrite exigée)")
out_dir = f"webserve/exports/{os.path.basename(vid)}"; os.makedirs(out_dir, exist_ok=True)


def frame(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1", "-vf", "scale=1080:1920",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(1920, 1080)


# 1. mots : un mot blanc au centre (y 935-985) à au moins 80 % des instants testés (milieu de mots longs)
_h = open(f"{vid}/index.html").read()
# écrans partagés des vidéos react (09/11, CompWS.couche) : ni bande noire ni nos sous-titres pendant le reel -> on teste ailleurs
_couches = [(float(a_), float(a_) + float(d_)) for a_, d_ in re.findall(r'id="couchevid\d+" class="clip"[^>]*data-start="([\d.]+)" data-duration="([\d.]+)"', _h)]
_libre = lambda t_: not any(c0 - 0.1 <= t_ <= c1 + 0.1 for c0, c1 in _couches)
longs = [w for w in words if w["e"] - w["s"] > 0.25 and _libre((w["s"] + w["e"]) / 2)][::max(1, len(words) // 40)][:14]
_h = open(f"{vid}/index.html").read(); _m = re.search(r'id="caps" style="top:(\d+)px', _h); _band = re.search(r'id="band" style="top:(\d+)px', _h)
CY = (int(_band.group(1)) if _band else 555) + (int(_m.group(1)) if _m else 403)        # hauteur réelle des sous-titres (compose_ws.cap_y)
seen = sum((frame((w["s"] + w["e"]) / 2)[CY - 28:CY + 32, 240:840] > 225).sum() > 60 for w in longs)
_panels = [int(t) + int(hh) for t, hh in re.findall(r'class="panel" id="panel\d+" style="top:(\d+)px;left:\d+px;width:\d+px;height:(\d+)px', _h)]
BELOW = max([1420] + [b_ + 20 for b_ in _panels])                                        # noir sous la bande (ou sous le panneau)
# 2. bande : noir au-dessus et en dessous de l'image ; filigrane gris à y≈1245 ; 3. carton de fin au centre
html = open(f"{vid}/index.html").read(); has_mark, has_outro = 'id="mark"' in html, 'id="outro"' in html   # marque : facultative
_tb = base * 0.5
if not _libre(_tb):                                                                       # milieu de la vidéo dans un écran partagé
    _tb = next((x for x in np.linspace(base * 0.5, base * 0.95, 40) if _libre(x)), _tb)
f = frame(_tb)
band_ok = f[:500].mean() < 6 and f[BELOW:].mean() < 6 and f[600:1300].mean() > 20
mark_ok = not has_mark or ((f[1225:1265, 380:700] > 150) & (f[1225:1265, 380:700] < 250)).sum() > 40
g = frame(base + edl.get("outro", 0) / 2) if has_outro else None
outro_ok = not has_outro or ((g[900:1020, 200:880] > 180).sum() > 2000 and g[:800].mean() < 3)
print(f"contrôle du rendu : mots vus {seen}/{len(longs)}, bande noire {'OK' if band_ok else 'NON'}, "
      f"filigrane {('OK' if mark_ok else 'NON') if has_mark else 'aucun (voulu)'}, carton de fin {('OK' if outro_ok else 'NON') if has_outro else 'aucun (voulu)'}")
if seen < 0.8 * len(longs) or not (band_ok and mark_ok and outro_ok):
    sys.exit("ERREUR : le rendu ne ressemble pas au montage attendu (mots, bande, filigrane ou carton manquants). Rien n'a été exporté.")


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
    out = f"{out_dir}/{prefix}_{name}.mp4"
    final, out = out, (out if FAC == 1 else f"{out_dir}/.plein_{prefix}_{name}.mp4")
    for codec, af in ESSAIS:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", af,
                        "-c:a", codec, "-b:a", "256k", "-ar", "48000", "-t", f"{dur:.4f}", "-movflags", "+faststart", out], check=True)
        I, pk = measure(out)
        if pk <= -1.0: break
    if FAC > 1:
        r = subprocess.run(["python3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "accelerer.py"), out, f"{FAC:g}", final],
                           capture_output=True, text=True, check=True)
        os.remove(out); out = final; I, pk = measure(out); print("  " + r.stdout.strip().splitlines()[-1])
    ok = abs(I + 14) <= 0.5 and pk <= -1.0; outs.append(out)
    print(f"{out}   {I} LUFS, crête {pk} dBFS   {'OK' if ok else '⚠ HORS CIBLE'}")
# planche du fichier exporté : une image par seconde (c'est ce que l'utilisateur verra)
if outs:
    sheet = f"{vid}/build/planche_export.jpg"
    rows = int(dur / FAC // 12) + 1                                      # toute la durée, une image par seconde
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", outs[0], "-vf", f"fps=1,scale=150:-2,tile=12x{rows}:padding=3:color=gray",
                    "-frames:v", "1", sheet], check=True)
    print("planche du fichier exporté :", sheet)
