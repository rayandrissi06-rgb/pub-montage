"""Edit « POV: +200 €/month gym in Bali » — montage calé sur les temps de BALLING (150 bpm, temps = 0,4 s = 12 images à 30 i/s).
   Rushes iPhone 4K HLG (HDR) : décodage + rotation + conversion SDR bt709 par VideoToolbox, puis 1080×1920 30 i/s.
   usage : rendu.py --sec  (contrôles seulement)   |   rendu.py  (plans + assemblage + export)"""
import json, os, subprocess, sys

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ICI)
MUSIQUE = "musique/ES_BALLING (Instrumental Version) - Katori Walker.wav"
DROP, REPRISE = 12.865, 51.268          # attaque du drop / retour du beat après la coupure (mesurés sur le WAV)
TEMPS = (REPRISE - DROP) / 96            # 0,40005 s
INTRO = 8                                # temps avant le drop
DEBUT_MUSIQUE = DROP - INTRO * TEMPS
FPS, IMG_PAR_TEMPS = 30, 12
SORTIE = "exports/POV_gym_Bali_v1.mp4"

# (rush, début dans le rush en s, nombre de temps, note)
PLAN = [
    ("IMG_1495", 1.10, 4, "borne reconnaissance faciale"),
    ("IMG_1495", 10.00, 4, "lounge vue rizières"),
    # ---- drop
    ("IMG_1491", 121.90, 4, "allée centrale lustres dorés (zoom d'impact)"),
    ("IMG_1491", 91.60, 4, "entrée dans la salle derrière Rayan"),
    ("IMG_1491", 98.30, 4, "Rayan sourit dans la salle"),
    ("IMG_1491", 100.60, 2, "logo au sol + baies vitrées"),
    ("IMG_1491", 120.60, 2, "machines devant les baies"),
    ("IMG_1492", 10.40, 4, "Rayan de dos sous les lustres"),
    ("IMG_1491", 106.20, 4, "machine à café"),
    ("IMG_1491", 117.00, 4, "Rayan boit son café"),
    ("IMG_1493", 0.40, 2, "serviette posée au comptoir"),
    ("IMG_1492", 21.40, 2, "mur de serviettes"),
    ("IMG_1491", 82.90, 4, "porte PULL"),
    ("IMG_1491", 86.20, 2, "casiers, sourire"),
    ("IMG_1491", 88.30, 2, "casiers, geste"),
    ("IMG_1494", 1.00, 4, "escalier, regard caméra"),
    ("IMG_1491", 59.40, 4, "escalier, montre le chemin"),
    ("IMG_1494", 16.90, 4, "arrivée rooftop"),
    ("IMG_1494", 23.80, 4, "rooftop, rig"),
    ("IMG_1494", 27.20, 4, "sacs de frappe"),
    ("IMG_1494", 32.20, 4, "jardin rooftop bougainvilliers"),
    ("IMG_1491", 28.00, 4, "piscine, transats"),
    ("IMG_1491", 34.00, 2, "piscine vue du restaurant"),
    ("IMG_1491", 53.00, 4, "restaurant côté piscine"),
    ("IMG_1491", 45.60, 2, "menu FUEL STATION"),
    ("IMG_1491", 41.00, 2, "comptoir, vue lagon"),
    ("IMG_1491", 2.40, 4, "Rayan se retourne, sourire"),
    ("IMG_1491", 7.80, 6, "Rayan salue au restaurant"),
    # ---- coupure de la musique : plan final
    ("IMG_1491", 72.00, 8, "Rayan pointe la caméra (fin)"),
]
ZOOM_IMPACT = {2}                        # index des plans avec zoom d'impact (sur le drop)

VF_BASE = ("transpose_vt=dir=clock,scale_vt=w=1080:h=1920:color_matrix=bt709:color_primaries=bt709:color_transfer=bt709,"
           "hwdownload,format=p010le,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709,format=yuv420p,"
           "sidedata=mode=delete:type=DISPLAYMATRIX,fps=30,eq=contrast=1.04:saturation=1.06")


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def controles():
    erreurs = []
    durees = {r: duree(f"rush/{r}.MOV") for r in {p[0] for p in PLAN}}
    t = 0.0
    for i, (r, s, n, note) in enumerate(PLAN):
        d = n * IMG_PAR_TEMPS / FPS
        if s < 0 or s + d > durees[r] - 0.05: erreurs.append(f"plan {i} {r} {s}+{d} dépasse {durees[r]:.2f}")
        print(f"{i:2d} {t:5.1f}-{t + d:5.1f}s  {r} {s:7.2f}-{s + d:7.2f}  {note}")
        t += d
    total = sum(p[2] for p in PLAN)
    if total != 104: erreurs.append(f"{total} temps au lieu de 104 (8 intro + 88 plein + 8 coupure)")
    fin_musique = DEBUT_MUSIQUE + total * IMG_PAR_TEMPS / FPS
    print(f"durée {t:.2f} s ; musique {DEBUT_MUSIQUE:.3f} -> {fin_musique:.3f} (reprise du beat à {REPRISE})")
    if abs(fin_musique - REPRISE) > 0.04: erreurs.append(f"fin de musique {fin_musique:.3f} loin de la reprise {REPRISE}")
    for p in ["travail/texte_pov.png", MUSIQUE]:
        if not os.path.exists(p): erreurs.append(f"manque {p}")
    if t >= 60: erreurs.append("plus d'une minute")
    return erreurs, t


def fabriquer_plans():
    os.makedirs("travail/plans", exist_ok=True)
    for i, (r, s, n, note) in enumerate(PLAN):
        out = f"travail/plans/p{i:02d}.mp4"
        vf = VF_BASE
        if i in ZOOM_IMPACT:   # 1,12 -> 1 sur 9 images, ensuite plan normal
            vf += (",zoompan=z='if(lt(on,9),1.12-0.12*on/9,1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                   ":d=1:s=1080x1920:fps=30")
        cmd = ["ffmpeg", "-v", "error", "-y", "-noautorotate", "-hwaccel", "videotoolbox", "-hwaccel_output_format",
               "videotoolbox_vld", "-ss", f"{s:.3f}", "-i", f"rush/{r}.MOV", "-an", "-vf", vf,
               "-frames:v", str(n * IMG_PAR_TEMPS), "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-pix_fmt", "yuv420p",
               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-r", "30", out]
        subprocess.run(cmd, check=True)
        nb = int(subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                 "stream=nb_read_frames,width,height", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip().strip(",").split(",")[2])
        if nb != n * IMG_PAR_TEMPS: raise SystemExit(f"plan {i} : {nb} images au lieu de {n * IMG_PAR_TEMPS}")
        print(f"plan {i:2d} ok ({nb} images) {note}", flush=True)


def assembler(total):
    with open("travail/plans/liste.txt", "w") as f:
        for i in range(len(PLAN)): f.write(f"file 'p{i:02d}.mp4'\n")
    # musique : extrait, petit fondu d'entrée (20 ms) et de sortie (60 ms, avant le retour du beat), gain fixe vers -14 LUFS
    extrait = ["-ss", f"{DEBUT_MUSIQUE:.4f}", "-t", f"{total:.4f}", "-i", MUSIQUE]
    mes = subprocess.run(["ffmpeg", "-hide_banner", *extrait, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(mes[mes.rindex("{"):mes.rindex("}") + 1])
    af = (f"afade=t=in:d=0.02,afade=t=out:st={total - 0.06:.4f}:d=0.06:curve=qsin,"
          f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
          f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    os.makedirs("exports", exist_ok=True)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "travail/plans/liste.txt",
           "-loop", "1", "-i", "travail/texte_pov.png", *extrait,
           "-filter_complex", f"[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]{af}[a]",
           "-map", "[v]", "-map", "[a]", "-t", f"{total:.4f}",
           "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", SORTIE]
    subprocess.run(cmd, check=True)
    print("export :", SORTIE)


if __name__ == "__main__":
    err, total = controles()
    if err:
        print("\n".join("ERREUR " + e for e in err)); sys.exit(1)
    print("contrôles ok")
    if "--sec" in sys.argv: sys.exit(0)
    if "--assembler" not in sys.argv: fabriquer_plans()
    assembler(total)
