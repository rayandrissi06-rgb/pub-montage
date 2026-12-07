#!/usr/bin/env python3
"""FINS DE MOTS (règle de tous les projets, kit/fins_de_mots.py) pour une voix montée PAR MORCEAUX (kit_diag/voix.py : chaque morceau
   gardé = un extrait [a, b] du rush, build/voix_segments.json « raw ») — fins_de_mots.py ne lit que les edl.json de webserve.
   Mêmes seuils : rush DÉBRUITÉ (DeepFilterNet, work/outils/deepfilter), niveaux 10 ms, silence = voix (95e centile) − 40 dB ;
     FIN   : au moins 50 ms de silence entre la fin du dernier son et la borne b (sinon « FIN au ras ») ; son encore présent à b et
             morceau suivant pas collé dans le rush -> « FIN coupée » ;
     DÉBUT : au moins 30 ms de silence entre a et la première attaque (sinon « DÉBUT au ras ») ; son déjà présent à a -> « DÉBUT entamé ».
   Une alerte = à corriger dans voix.json (« a » / « b » forcés, au silence trouvé) puis voix.py, ou à trancher à l'oreille.
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/outils/fins_morceaux.py" <rush> <pub> …   (code 1 s'il reste un défaut)"""
import json, os, subprocess, sys, tempfile
import numpy as np
src, pubs = sys.argv[1], sys.argv[2:]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DF = f"{ROOT}/work/outils/deepfilter/deep-filter"; ST = 0.01
def debruite(src):
    """rush débruité (DeepFilterNet), gardé en cache à côté du rush de travail : travail/<nom>_debruite.wav"""
    cache = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(src))), "travail", os.path.splitext(os.path.basename(src))[0] + "_debruite.wav")
    if not os.path.exists(cache) or os.path.getmtime(cache) < os.path.getmtime(src):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "48000", "-af", "volume=-3dB", "-c:a", "pcm_s16le", f"{tmp}/w.wav"], check=True)
            subprocess.run([DF, "-D", "-o", f"{tmp}/o", f"{tmp}/w.wav"], capture_output=True)
            if not os.path.exists(f"{tmp}/o/w.wav"): sys.exit("DeepFilterNet n'a rien rendu")
            os.replace(f"{tmp}/o/w.wav", cache)
    return cache
y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", debruite(src), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
n = int(ST * 16000); m = len(y) // n
L = 20 * np.log10(np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9)
ref = np.percentile(L, 95); thr = ref - 40; q = L < thr
print(f"rush débruité : voix {ref:.1f} dB, silence < {thr:.1f} dB")
fr = lambda t: min(max(int(round(t / ST)), 0), m - 1)
bad = 0
for pub in pubs:
    S = json.load(open(f"{pub}/build/voix_segments.json"))["segments"]; out = []
    for k, s in enumerate(S):
        a, b = s["raw"]; i, j = fr(a), fr(b)
        prev_b = S[k - 1]["raw"][1] if k else None; next_a = S[k + 1]["raw"][0] if k + 1 < len(S) else None
        # FIN
        if q[j:j + 2].all():
            last = next((x for x in range(j - 1, max(0, j - 150), -1) if not q[x]), None)
            gap = (j - (last + 1)) * ST if last is not None else 1.0
            if gap < 0.045: out.append(f"  m{s['k']:<4} FIN au ras    : {gap * 1000:.0f} ms de silence avant la borne {b:.2f} (« …{s['text'][-28:]} »)")
        elif not (next_a is not None and abs(next_a - b) < 0.06):
            end = next((x for x in range(j, min(m, j + 80)) if q[x:x + 3].all()), None)
            if end and end - j > 20 and L[j:end].max() < -38: pass          # respiration après le mot (longue, faible) : exclue à dessein
            else: out.append(f"  m{s['k']:<4} FIN coupée    : son à {L[j]:.0f} dB à la borne {b:.2f}, silence à {end * ST if end else '?'} (« …{s['text'][-28:]} »)")
        # DÉBUT
        if q[max(0, i - 1):i + 1].all():
            first = next((x for x in range(i, min(m, i + 150)) if not q[x]), None)
            gap = (first - i) * ST if first is not None else 1.0
            if gap < 0.025: out.append(f"  m{s['k']:<4} DÉBUT au ras  : {gap * 1000:.0f} ms avant l'attaque, borne {a:.2f} (« {s['text'][:28]}… »)")
        elif not (prev_b is not None and abs(a - prev_b) < 0.06):
            beg = next((x for x in range(i, max(0, i - 80), -1) if q[max(0, x - 2):x + 1].all()), None)
            out.append(f"  m{s['k']:<4} DÉBUT entamé  : son à {L[i]:.0f} dB à la borne {a:.2f}, silence à {beg * ST if beg else '?'} (« {s['text'][:28]}… »)")
    bad += len(out)
    print(f"== {pub} : {len(S)} morceaux, {len(out)} alerte(s)"); print("\n".join(out))
sys.exit(1 if bad else 0)
