"""Edit « POV: +200€/month gym in Bali » au style webserve : écran noir, bande 4:3 (1080×810, y 555-1365) qui s'ouvre en 1,8 s,
   étalonnage webserve (G_REEL + RENDU), grain, un mot à la fois en Inter (mot-clé en or #FFC83D), coupes sur les temps,
   ralentis / accélérés (rushes iPhone 60 i/s), impacts (zoom + secousse + flash + décalage RVB), coupe au noir sur le dernier coup.
   Rushes : webserve/rush/gym_bali/IMG_149x.MOV (iPhone 4K HLG, convertis en SDR bt709 par VideoToolbox).

   usage (depuis webserve/) : ../work/.venv/bin/python videos/edit_gym_bali/edit.py tronk [--sec | --apercu]
     --sec     contrôles du plan seulement (bornes des rushes, continuité, durée)
     --apercu  planche : 3 images par plan, sans encoder la vidéo"""
import os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

WS = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))      # webserve/
os.chdir(WS); sys.path.insert(0, os.path.join(WS, "kit_ws"))
import grades as G

ICI = "videos/edit_gym_bali"
RUSH = "rush/gym_bali"
FPS, SRC_FPS = 30, 60
W, H, BW, BH, BY = 1080, 1920, 1080, 810, 555
OR, BLANC = (255, 200, 61), (255, 255, 255)

# ---------------------------------------------------------------- musiques (temps mesurés sur les WAV)
MUSIQUES = {
    "tronk": dict(fichier=f"{ICI}/musique/ES_Tronk - Azucares.wav", titre="Tronk – Azucares", temps=0.5, drop=16.0,
                  debut=-12, noir=67.5, fin=68.9),            # en temps relatifs au drop : début 10,0 s, noir sur le coup de 49,75 s
    "inferno": dict(fichier=f"{ICI}/musique/ES_INFERNO - ROONIN.wav", titre="INFERNO – ROONIN", temps=60 / 140, drop=13.635,
                    debut=-12, noir=68, fin=69.0),             # pas de coupure : noir sur le premier temps de la mesure 18
}


def plan_pour(m):
    """le dernier plan (fin) s'arrête sur le coup du noir propre à chaque musique"""
    p = [list(x) for x in PLAN]; p[-1][3] = m["noir"]; return [tuple(x) for x in p]

# ---------------------------------------------------------------- plan, en temps relatifs au drop
# (rush, début source s, temps début, temps fin, cy début, cy fin, vitesse, effets)
#   cy = centre vertical de la bande dans l'image 1080×1920 ; vitesse = float ou ("rampe", v0, v1)
#   effets : impact (zoom 1,14 + secousse + flash + RVB), punch (zoom 1,07), rvb (décalage RVB bref), pousse (zoom lent 1 -> 1,06)
PLAN = [
    ("IMG_1495", 1.00, -12, -8, 900, 900, 1.0, ""),               # borne reconnaissance faciale (la bande s'ouvre)
    ("IMG_1495", 10.00, -8, -4, 950, 950, 1.0, "pousse"),         # lounge, vue rizières
    ("IMG_1491", 82.80, -4, 0, 640, 640, 0.75, "pousse"),         # silence : la porte PULL au ralenti
    ("IMG_1491", 121.90, 0, 4, 820, 820, 1.0, "impact"),          # DROP : allée aux lustres
    ("IMG_1491", 91.40, 4, 6, 700, 760, 1.6, "rvb"),              # entrée derrière lui, accéléré
    ("IMG_1492", 10.40, 6, 8, 620, 620, 1.0, ""),                 # de dos sous les lustres
    ("IMG_1491", 98.20, 8, 12, 900, 900, 0.5, "punch pousse"),    # il sourit dans la salle (ralenti)
    ("IMG_1491", 100.60, 12, 14, 1250, 1250, 1.0, "rvb"),         # logo au sol, baies
    ("IMG_1492", 1.40, 14, 16, 650, 650, 1.0, ""),                # il sourit dans la salle, tasse à la main
    ("IMG_1491", 106.20, 16, 18, 800, 800, 1.0, "punch"),         # machine à café
    ("IMG_1491", 117.00, 18, 20, 850, 850, 1.0, ""),              # il boit
    ("IMG_1493", 0.75, 20, 21, 620, 620, 1.0, "rvb"),             # serviette au comptoir
    ("IMG_1492", 21.40, 21, 22, 700, 700, 1.0, "rvb"),            # mur de serviettes
    ("IMG_1491", 86.20, 22, 24, 780, 780, 0.8, ""),               # casiers, sourire
    ("IMG_1491", 88.30, 24, 26, 650, 650, 1.0, ""),               # casiers, geste
    ("IMG_1494", 1.00, 26, 28, 600, 600, 1.0, "rvb"),             # escalier, il se retourne
    ("IMG_1491", 59.60, 28, 30, 650, 650, 1.0, ""),               # escalier, il montre le chemin
    ("IMG_1494", 16.90, 30, 32, 850, 850, 1.0, ""),               # arrivée rooftop
    ("IMG_1494", 23.80, 32, 34, 1000, 1000, 1.0, "impact"),       # rooftop, rig (début de phrase)
    ("IMG_1494", 27.20, 34, 36, 900, 900, 1.0, ""),               # sacs de frappe
    ("IMG_1494", 32.00, 36, 38, 1000, 1000, 1.0, ""),             # jardin rooftop (avant que le ventilateur prenne le centre)
    ("IMG_1491", 28.00, 38, 42, 850, 850, 0.8, "punch"),          # piscine, transats (s'arrête avant l'inconnue en bikini)
    ("IMG_1491", 53.00, 42, 46, 900, 900, 1.0, ""),               # restaurant côté piscine
    ("IMG_1491", 45.60, 46, 48, 800, 800, 1.0, "rvb"),            # menu FUEL STATION
    ("IMG_1491", 2.40, 48, 52, 950, 950, 0.6, "punch pousse"),    # il se retourne en souriant (ralenti)
    ("IMG_1491", 15.00, 52, 56, 810, 810, 1.0, ""),               # il sourit au restaurant (mieux centré)
    ("IMG_1491", 75.00, 56, 60, 600, 600, ("rampe", 1.8, 0.6), ""),   # escalier : accéléré qui ralentit sur son sourire
    ("IMG_1491", 72.00, 60, 67.5, 850, 850, 0.85, "pousse"),      # fin : il pointe la caméra, puis noir sur le coup
]
ACCENTS = [-3, -2, 2, 40, 44, 50, 54, 58]       # petits coups de zoom sur des coups de la musique, dans les plans longs
# mots (un à la fois, au-dessus de la bande) : (texte, temps début, temps fin, couleur, taille, graisse)
MOTS = [("POV", -12, -11, BLANC, 60, 600), ("+200€", -11, -9.5, OR, 112, 800), ("/MONTH", -9.5, -8, BLANC, 60, 600),
        ("GYM", -8, -7, BLANC, 60, 600), ("IN BALI", -7, -4, BLANC, 60, 600)]
Y_MOT = 452

GRADE = re.sub(r",?vignette=[^,]*", "", G.G_REEL) + "," + G.RENDU + ",eq=contrast=1.05:saturation=0.97"
VF = ("transpose_vt=dir=clock,scale_vt=w=1080:h=1920:color_matrix=bt709:color_primaries=bt709:color_transfer=bt709,"
      "hwdownload,format=p010le,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv,"
      "sidedata=mode=delete:type=DISPLAYMATRIX,format=yuv444p," + GRADE + ",format=rgb24")


# ---------------------------------------------------------------- outils
def vitesse_fn(v):
    if isinstance(v, tuple):
        _, v0, v1 = v
        return lambda u: v0 + (v1 - v0) * (3 * u * u - 2 * u * u * u)
    return lambda u: v


def source_temps(plan_v, d_out, n):
    """temps source (s, depuis le début du plan) de chaque image de sortie, + vitesse locale"""
    f = vitesse_fn(plan_v); pas = 1 / FPS; t, ts, vs = 0.0, [], []
    for k in range(n):
        u = k / max(n - 1, 1); v = f(u); ts.append(t); vs.append(v); t += v * pas
    return ts, vs, t


def duree(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def police(taille, graisse):
    f = ImageFont.truetype("kit_ws/fonts/Inter.ttf", taille); f.set_variation_by_axes([min(32, taille), graisse]); return f


def calque_mot(texte, couleur, taille, graisse):
    """mot centré à Y_MOT, contour sombre serré + halo (comme style_ws.css)"""
    f = police(taille, graisse); im = Image.new("RGBA", (W, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    esp = 0.04 * taille
    largeurs = [d.textlength(c, font=f) for c in texte]; tot = sum(largeurs) + esp * (len(texte) - 1)
    asc, desc = f.getmetrics(); y = 150 - (asc - desc) / 2 - desc * 0.3

    def ecrire(dr, fill):
        x = (W - tot) / 2
        for c, l in zip(texte, largeurs): dr.text((x, y), c, font=f, fill=fill); x += l + esp
    ombre = Image.new("RGBA", im.size, (0, 0, 0, 0)); ecrire(ImageDraw.Draw(ombre), (0, 0, 0, 200))
    halo = ombre.filter(ImageFilter.GaussianBlur(8)); serre = ombre.filter(ImageFilter.GaussianBlur(1.5))
    im = Image.alpha_composite(Image.alpha_composite(halo, serre), im); ecrire(ImageDraw.Draw(im), couleur + (255,))
    return im, Y_MOT - 150


def vignette_masque():
    yy, xx = np.mgrid[0:BH, 0:BW].astype(np.float32)
    r = np.sqrt(((xx - BW / 2) / (BW / 2)) ** 2 + ((yy - BH / 2) / (BH / 2)) ** 2) / np.sqrt(2)
    return (1 - 0.28 * np.clip(r - 0.35, 0, 1) ** 1.6 / 0.65 ** 1.6)[..., None].astype(np.float32)


class Lecteur:
    """images 60 i/s d'un plan (1080×1920 RVB étalonné), lues dans l'ordre depuis ffmpeg, avec petit tampon"""
    def __init__(self, rush, t0, dur):
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-noautorotate", "-hwaccel", "videotoolbox", "-hwaccel_output_format",
                                   "videotoolbox_vld", "-ss", f"{t0:.4f}", "-t", f"{dur + 0.2:.4f}", "-i", f"{RUSH}/{rush}.MOV",
                                   "-an", "-vf", VF + f",fps={SRC_FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                  stdout=subprocess.PIPE)
        self.buf, self.n = {}, 0

    def image(self, i):
        taille = W * H * 3
        while self.n <= i:
            b = self.p.stdout.read(taille)
            if len(b) < taille: break
            self.buf[self.n] = np.frombuffer(b, np.uint8).reshape(H, W, 3); self.n += 1
            for k in [k for k in self.buf if k < self.n - 8]: del self.buf[k]
        return self.buf[min(i, self.n - 1)]

    def fermer(self):
        self.p.kill(); self.p.stdout.close(); self.p.wait()


# ---------------------------------------------------------------- contrôles
def controles(m):
    err, durees = [], {}
    prec = m["debut"]
    for i, (r, s, b0, b1, *_ , v, eff) in enumerate(plan_pour(m)):
        if b0 != prec: err.append(f"plan {i} : commence au temps {b0}, le précédent finit à {prec}")
        prec = b1
        n = round((b1 - b0) * m["temps"] * FPS)
        _, _, src = source_temps(v, (b1 - b0) * m["temps"], n)
        durees.setdefault(r, duree(f"{RUSH}/{r}.MOV"))
        if s + src > durees[r] - 0.1: err.append(f"plan {i} {r} : {s}+{src:.2f}s dépasse {durees[r]:.2f}")
        print(f"{i:2d} {(b0 - m['debut']) * m['temps']:5.1f}-{(b1 - m['debut']) * m['temps']:5.1f}s  {r} {s:6.2f}-{s + src:6.2f}  "
              f"v={v} {eff}")
    if abs(prec - m["noir"]) > 1e-6: err.append(f"le dernier plan finit au temps {prec}, le noir est au temps {m['noir']}")
    total = (m["fin"] - m["debut"]) * m["temps"]
    print(f"durée {total:.2f} s ; musique {m['drop'] + m['debut'] * m['temps']:.3f} -> {m['drop'] + m['fin'] * m['temps']:.3f}")
    if total >= 60: err.append("plus d'une minute")
    return err


# ---------------------------------------------------------------- rendu
def rendu(nom, m, apercu=False):
    T = m["temps"]; t_debut = m["drop"] + m["debut"] * T
    n_total = round((m["fin"] - m["debut"]) * T * FPS)
    vign = vignette_masque()
    rng = np.random.default_rng(7); grains = [rng.normal(0, 4.2, (BH, BW, 1)).astype(np.float32) for _ in range(6)]
    mots = [(calque_mot(t, c, s, g), round((b0 - m["debut"]) * T * FPS), round((b1 - m["debut"]) * T * FPS))
            for t, b0, b1, c, s, g in MOTS]
    accents = [round((a - m["debut"]) * T * FPS) for a in ACCENTS]
    sortie = f"exports/edit_gym_bali/POV_gym_Bali_v2_{nom}.mp4"
    audio = f"{ICI}/travail/audio_{nom}.wav"
    if not apercu: preparer_audio(m, audio)
    enc = None if apercu else subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", audio, "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-profile:v", "high", "-color_primaries", "bt709", "-color_trc", "bt709",
         "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", sortie], stdin=subprocess.PIPE)
    planche, k_global = [], 0
    for i, (r, s, b0, b1, cy0, cy1, v, eff) in enumerate(plan_pour(m)):
        k0 = round((b0 - m["debut"]) * T * FPS); k1 = round((b1 - m["debut"]) * T * FPS); n = k1 - k0
        ts, vs, src = source_temps(v, n / FPS, n)
        lec = Lecteur(r, s, src + 0.1)
        voir = {0, n // 2, n - 1} if apercu else None
        for k in range(n):
            kg = k0 + k
            if apercu and k not in voir:
                continue
            # image source (flou de bougé si accéléré : moyenne des images couvertes pendant 1/30 s)
            j = ts[k] * SRC_FPS
            nb = max(1, int(round(vs[k] * SRC_FPS / FPS))) if vs[k] > 1.25 else 1
            if nb > 1:
                img = np.mean([lec.image(int(j) + q) for q in range(nb)], axis=0).astype(np.uint8)
            else:
                img = lec.image(int(round(j)))
            u = k / max(n - 1, 1); cy = cy0 + (cy1 - cy0) * u
            # zoom / secousse
            z, dx, dy, flash, rvb = 1.0, 0.0, 0.0, 0.0, 0
            if "pousse" in eff: z *= 1 + 0.06 * u
            if "impact" in eff and k < 12:
                e = np.exp(-k / 3.2); z *= 1 + 0.14 * e
                dx, dy = 22 * e * np.sin(k * 2.7), 16 * e * np.cos(k * 3.3)
                flash = 0.85 * np.exp(-k / 1.6); rvb = int(round(10 * np.exp(-k / 2.0)))
            if "punch" in eff and k < 8: z *= 1 + 0.07 * np.exp(-k / 2.2)
            if "rvb" in eff and k < 4: rvb = max(rvb, int(round(7 * (1 - k / 4))))
            t_vid = kg / FPS
            if t_vid < 1.8: z *= 1.1 - 0.1 * t_vid / 1.8
            for a in accents:
                if 0 <= kg - a < 6: z *= 1 + 0.035 * np.exp(-(kg - a) / 1.8)
            bw, bh = BW / z, BH / z
            cx = min(max(W / 2 + dx, bw / 2), W - bw / 2); cyy = min(max(cy + dy, bh / 2), H - bh / 2)
            box = (cx - bw / 2, cyy - bh / 2, cx + bw / 2, cyy + bh / 2)
            bande = np.asarray(Image.fromarray(img).resize((BW, BH), Image.BILINEAR, box=box), np.float32)
            if rvb:
                bande[..., 0] = np.roll(bande[..., 0], rvb, axis=1); bande[..., 2] = np.roll(bande[..., 2], -rvb, axis=1)
            bande = bande * vign + grains[kg % len(grains)]
            if flash > 0.01: bande = bande + (255 - bande) * flash
            bande = np.clip(bande, 0, 255).astype(np.uint8)
            # ouverture de la bande (1,8 s, comme les vidéos webserve) puis pose sur l'écran noir
            ecran = np.zeros((H, W, 3), np.uint8)
            if t_vid < 1.8:
                hb = int(round(270 + (BH - 270) * t_vid / 1.8)); hb -= hb % 2
                ecran[960 - hb // 2:960 + hb // 2] = bande[(BH - hb) // 2:(BH - hb) // 2 + hb]
            else:
                ecran[BY:BY + BH] = bande
            # mots
            for (calque, y), m0, m1 in mots:
                if m0 <= kg < m1:
                    base = Image.fromarray(ecran).convert("RGBA"); base.alpha_composite(calque, (0, y)); ecran = np.asarray(base.convert("RGB"))
            if apercu:
                planche.append((Image.fromarray(ecran).resize((216, 384)), f"{i} {t_vid:.1f}s"))
            else:
                enc.stdin.write(ecran.tobytes())
            k_global += 1
        lec.fermer()
        print(f"plan {i:2d} ok", flush=True)
    # noir final (musique qui s'éteint)
    if not apercu:
        noir = np.zeros((H, W, 3), np.uint8).tobytes()
        k_noir = round((m["noir"] - m["debut"]) * T * FPS)
        for _ in range(n_total - k_noir): enc.stdin.write(noir)
        enc.stdin.close(); enc.wait()
        print("export :", sortie)
    else:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 22); COL = 12
        sh = Image.new("RGB", (COL * 220, ((len(planche) - 1) // COL + 1) * 388), "black"); d = ImageDraw.Draw(sh)
        for j, (im, lab) in enumerate(planche):
            x, y = (j % COL) * 220, (j // COL) * 388; sh.paste(im, (x, y)); d.text((x + 4, y + 4), lab, font=font, fill="yellow")
        sh.save(f"{ICI}/apercu_{nom}.jpg", quality=80); print("planche :", f"{ICI}/apercu_{nom}.jpg")


def preparer_audio(m, out):
    T = m["temps"]; t0 = m["drop"] + m["debut"] * T; d = (m["fin"] - m["debut"]) * T
    t_noir = (m["noir"] - m["debut"]) * T
    ext = ["-ss", f"{t0:.4f}", "-t", f"{d:.4f}", "-i", m["fichier"]]
    mes = subprocess.run(["ffmpeg", "-hide_banner", *ext, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    import json
    j = json.loads(mes[mes.rindex("{"):mes.rindex("}") + 1])
    # musique pleine jusqu'au noir ; après le dernier coup, extinction courte en cosinus (fin de la queue du coup)
    af = (f"afade=t=in:d=0.015,afade=t=out:st={t_noir + 0.35:.3f}:d={d - t_noir - 0.35:.3f}:curve=qsin,"
          f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
          f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ext, "-af", af, "-c:a", "pcm_s16le", out], check=True)


if __name__ == "__main__":
    nom = sys.argv[1]; m = MUSIQUES[nom]
    err = controles(m)
    if err: print("\n".join("ERREUR " + e for e in err)); sys.exit(1)
    print("contrôles ok")
    if "--sec" in sys.argv: sys.exit(0)
    os.makedirs("exports/edit_gym_bali", exist_ok=True)
    rendu(nom, m, apercu="--apercu" in sys.argv)
