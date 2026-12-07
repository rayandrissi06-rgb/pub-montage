"""Analyse d'un morceau pour un edit calé sur le rythme : énergie par seconde, grille des temps (tempo + phase),
   temps forts (kick) et première montée en régime. usage : analyse_musique.py fichier.mp3 bpm [--json sortie.json]"""
import sys, json, subprocess, numpy as np

SR, HOP = 22050, 256


def charger(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def spectre(x, n=2048):
    w = np.hanning(n); fr = 1 + (len(x) - n) // HOP
    idx = np.arange(n)[None, :] + HOP * np.arange(fr)[:, None]
    return np.abs(np.fft.rfft(x[idx] * w, axis=1))


def main():
    p, bpm = sys.argv[1], float(sys.argv[2])
    x = charger(p); S = spectre(x); f = np.fft.rfftfreq(2048, 1 / SR); fps = SR / HOP
    logS = np.log1p(S * 10)
    flux = np.maximum(np.diff(logS, axis=0), 0).sum(1)
    grave = np.maximum(np.diff(logS[:, f < 160], axis=0), 0).sum(1)
    # tempo affiné autour du bpm annoncé, puis phase de la grille (somme du flux aux temps)
    best = None
    for b in np.arange(bpm - 1.5, bpm + 1.5, 0.02):
        per = 60 / b * fps
        for ph in np.arange(0, per, 0.5):
            idx = (ph + per * np.arange(int((len(flux) - ph) / per))).astype(int)
            s = flux[idx].mean()
            if best is None or s > best[0]: best = (s, b, ph / fps)
    _, b, ph = best
    per = 60 / b
    rms = np.sqrt((S ** 2).sum(1)); E = []
    for j in range(int(len(x) / SR)):
        E.append(20 * np.log10(rms[int(j * fps):int((j + 1) * fps)].mean() + 1e-9))
    E = np.array(E); E -= E.max()
    G = []
    for j in range(int(len(x) / SR)):
        G.append(grave[int(j * fps):int((j + 1) * fps)].mean())
    G = np.array(G); G /= G.max() + 1e-9
    print(f"{p}: {len(x)/SR:.1f} s, tempo affiné {b:.2f} bpm (temps = {per:.4f} s), premier temps à {ph:.3f} s")
    print("seconde : énergie dB / kick (0-9)")
    for j in range(0, len(E), 10):
        print(f"{j:4d}s  " + " ".join(f"{E[k]:4.0f}/{int(G[k]*9)}" for k in range(j, min(j + 10, len(E)))))
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        temps = [round(ph + per * k, 4) for k in range(int((len(x) / SR - ph) / per))]
        json.dump(dict(fichier=p, bpm=round(b, 3), periode=per, phase=ph, temps=temps, energie=[round(float(e), 1) for e in E],
                       kick=[round(float(g), 2) for g in G]), open(out, "w"), indent=1)


main()
