#!/usr/bin/env python3
"""Coupe la voix d'après un EDL (segments en images à 30 i/s) et la traite (nettoyage + niveau).
   usage: bake_voice.py <ad_dir>     -> <ad_dir>/build/voice_raw.wav, <ad_dir>/assets/voice.wav"""
import json, subprocess, sys, os
ad = sys.argv[1]; edl = json.load(open(f"{ad}/edl.json")); fps = edl["fps"]
os.makedirs(f"{ad}/build", exist_ok=True)
parts = []; filt = []
srcs = []                                                   # plusieurs rushes possibles : segment["src"] sinon edl["source"]
for s in edl["segments"]:
    src = s.get("src", edl.get("source"))
    if src not in srcs: srcs.append(src)
for i, s in enumerate(edl["segments"]):
    d = s["frames"] / fps; k = srcs.index(s.get("src", edl.get("source")))
    ff = s.get("fondu_fin", 0.012)                         # Signé 16 (07/11) : fin sans silence (« entrepri-z » enchaîné sur « il ») -> le « z » s'éteint sur 35 ms
    fo = max(0.0, d - ff)
    pre = (s["pre"] + ",") if s.get("pre") else ""          # traitement propre à ce morceau (ex. webserve : vidéo jouée par un téléphone)
    filt.append(f"[{k}:a]atrim=start={s['in']}:duration={d},asetpts=PTS-STARTPTS,{pre}"
                f"afade=t=in:d=0.010,afade=t=out:st={fo:.4f}:d={ff},aresample=48000,pan=mono|c0=c0[a{i}]")
    parts.append(f"[a{i}]")
fc = ";".join(filt) + ";" + "".join(parts) + f"concat=n={len(parts)}:v=0:a=1[out]"
raw = f"{ad}/build/voice_raw.wav"
inputs = sum((["-i", p] for p in srcs), [])
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",fc,"-map","[out]",
                "-ar","48000","-c:a","pcm_s24le",raw], check=True)
# gains locaux (webserve, 2026-10-16) : edl["gains"] = [[t0, t1, dB], …] en secondes du montage — un mot prononcé trop bas
# (« La plupart des gens » : le « La » ~10 dB sous la phrase) ; rampes de 30 ms, appliqués avant le traitement.
# Blocs de 10 ms (asetnsamples) : volume n'évalue son expression qu'une fois par bloc, et les blocs du wav font ~85 ms -> le gain
# arrivait jusqu'à 0,1 s en retard (vidéo 05b v2 : le silence du noir de l'accroche commençait tard et mangeait le début de « Salut »)
gains = ("asetnsamples=n=480:p=0," if edl.get("gains") else "") + "".join(
    f"volume='if(between(t,{a - 0.03:.3f},{b + 0.03:.3f}),1+({10 ** (g / 20):.4f}-1)*min(1,min((t-{a - 0.03:.3f})/0.03,({b + 0.03:.3f}-t)/0.03)),1)':eval=frame,"
    for a, b, g in edl.get("gains", []))
# débruitage fort, sur demande : <ad>/debruitage.json = {"atten_db": 36} (webserve 2026-10-21, hall du Fairmont : brouhaha, gens
# qui parlent derrière). DeepFilterNet3 (work/outils/deepfilter/deep-filter, -D = sans décalage des mots) sur la voix brute, AVANT
# compression (sinon le compresseur remonte le bruit) ; les morceaux "reel" (vidéo réagie) gardent leur son d'origine (fondus de 20 ms).
# Le léger afftdn de la chaîne est alors retiré (inutile, et il ajoutait des artefacts sur un fond déjà à -70 dB).
dn = f"{ad}/debruitage.json"
# {"aucun": true} : AUCUN débruitage, ni DeepFilterNet ni le léger afftdn de la chaîne (webserve 09/11, vidéos tournées chez lui :
# « il n'y avait pas besoin de débruiteur… faut absolument pas que ça affecte quoi que ce soit » — le débruiteur mangeait les fins de mots)
aucun = os.path.exists(dn) and bool(json.load(open(dn)).get("aucun"))
if os.path.exists(dn) and not aucun:
    import numpy as np
    cfg = json.load(open(dn)); root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    tmp = f"{ad}/build/debruitage"; os.makedirs(tmp, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "volume=-3dB", "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
                    f"{tmp}/voix.wav"], check=True)   # 3 dB de marge : le rush écrête déjà (0044-0049 : 0,2 à 0,8 % d'échantillons au plafond)
    os.makedirs(f"{tmp}/out", exist_ok=True)
    if cfg.get("moteur", "deepfilter") == "ffmpeg":           # filtres intégrés seulement : enlève le souffle, PAS le brouhaha ni les voix
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/voix.wav", "-af",
                        "afftdn=nr=30:nf=-36:tn=1,anlmdn=s=0.0005:p=0.004:r=0.008", "-c:a", "pcm_s16le", f"{tmp}/out/voix.wav"], check=True)
    else:
        subprocess.run([f"{root}/work/outils/deepfilter/deep-filter", "-D", "-a", str(cfg.get("atten_db", 36)), "-o", f"{tmp}/out",
                        f"{tmp}/voix.wav"], check=True, capture_output=True)
    rd = lambda p: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    x, y = rd(f"{tmp}/voix.wav"), rd(f"{tmp}/out/voix.wav")
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]           # -D rend la sortie ~30 ms plus courte (fin)
    m = np.ones(len(x), np.float32); t = 0
    # FINS DE MORCEAU EN SON D'ORIGINE (webserve, 09/11) : DeepFilterNet prend la queue faible d'un mot final (« r » de Carrefour,
    # « s » de fixe / business : souffle aigu à -40 dB) pour du bruit et l'efface (mesuré : -13 à -15 dB sur le corps du « r », il ne
    # reste que le sifflement) -> « on n'entend pas le mot en entier, c'est coupé ». debruitage.json {"brut_fins": 0.2} : les 0,2
    # dernières secondes de chaque morceau gardent la voix NON débruitée (mise au niveau de la voix débruitée du morceau, fondus de
    # 20 ms) ; edl["brut"] = [[t0, t1], …] (secondes du montage) pour une plage choisie à la main.
    bf = float(cfg.get("brut_fins", 0)); xs = x.copy()
    for s in edl["segments"]:
        a, b = round(t * 48000), round((t + s["frames"] / fps) * 48000); t += s["frames"] / fps
        if s.get("reel"): m[a:b] = 0; continue
        if bf and b > a:
            ry = np.sqrt(np.mean(y[a:b] ** 2)) + 1e-9; rx = np.sqrt(np.mean(x[a:b] ** 2)) + 1e-9
            c = max(a, b - round(bf * 48000)); m[c:b] = 0; xs[c:b] = x[c:b] * min(1.0, ry / rx)
    for t0, t1 in edl.get("brut", []):
        a, b = round(t0 * 48000), round(t1 * 48000); m[a:b] = 0
    k = np.ones(960, np.float32) / 960; m = np.convolve(m, k, "same")   # fondus de 20 ms
    (m * y + (1 - m) * xs).astype("<f4").tofile(f"{tmp}/mix.f32")
    raw = f"{tmp}/voix_debruitee.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", f"{tmp}/mix.f32", "-c:a", "pcm_f32le", raw],
                   check=True)
# traitement voix : coupe-bas, léger débruitage, présence, compression douce, limiteur, niveau
chain = (gains + "highpass=f=85," + ("" if os.path.exists(dn) else "afftdn=nr=8:nf=-52:tn=0,") +
         "equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1.0:g=2.5,equalizer=f=9000:t=h:w=6000:g=1.5,"
         "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3dB,"
         "loudnorm=I=-15.5:TP=-1.5:LRA=7:linear=true,alimiter=limit=0.84:attack=3:release=60:level=disabled")
# chaîne propre à un client : voix_chaine.txt dans un dossier parent de la pub (agence avocats, 2026-11-05 : micro très sourd,
# chaîne calée sur la voix des vidéos de réf). Une ligne de filtres ffmpeg qui remplace la chaîne ci-dessus (les gains restent).
d = os.path.dirname(os.path.abspath(f"{ad}/edl.json"))
while d != os.path.dirname(d):
    if os.path.exists(f"{d}/voix_chaine.txt"):
        chain = gains + "".join(l.strip() for l in open(f"{d}/voix_chaine.txt") if l.strip() and not l.startswith("#"))
        print(f"chaîne de voix : {d}/voix_chaine.txt"); break
    d = os.path.dirname(d)
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-af",chain,"-ar","48000","-c:a","pcm_s16le",
                f"{ad}/assets/voice.wav"], check=True)
tot = sum(s["frames"] for s in edl["segments"])
print(f"voix montée : {tot} images = {tot/fps:.2f}s")
