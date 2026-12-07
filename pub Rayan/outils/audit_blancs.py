#!/usr/bin/env python3
"""BLANCS ET BRUITS AUX BORDS DES PRISES (19/11, Signé : « à 9 s sur la pub 21 il se reprend, il y a un blanc ») — dans la voix montée,
   pour chaque morceau : temps entre la coupe et le vrai début de la parole (son continu ≥ 0,12 s au-dessus de voix − 18 dB), bruit
   isolé (claquement, souffle fort) dans ce temps, idem en fin de morceau ; et toutes les pauses > 0,35 s à l'intérieur d'un morceau.
   usage : audit_blancs.py <pub> [<pub> …]"""
import json, subprocess, sys
import numpy as np

def niveaux(wav):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32); n = 160; m = len(x) // n
    return 10 * np.log10((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12)          # 10 ms

for A in sys.argv[1:]:
    A = A.rstrip("/"); e = json.load(open(f"{A}/edl.json")); S = e["segments"]; B = [0]
    for s in S: B.append(B[-1] + s["frames"])
    L = niveaux(f"{A}/assets/voice.wav"); ref = np.percentile(L, 95); on = L > ref - 18
    print(f"== {A} (voix {ref:.0f} dB)")
    alertes = 0
    for j, s in enumerate(S):
        a, b = int(round(B[j] * 10 / 3)), int(round(B[j + 1] * 10 / 3))         # en pas de 10 ms (image = 3,33 pas)
        seg = on[a:b]
        # vraie parole = au moins 12 pas de 10 ms d'affilée au-dessus du seuil
        runs = []; k = 0
        while k < len(seg):
            if seg[k]:
                q = k
                while q < len(seg) and seg[q]: q += 1
                runs.append((k, q)); k = q
            else: k += 1
        parole = [(x, y) for x, y in runs if y - x >= 12]
        if not parole: continue
        p0, p1 = parole[0][0], parole[-1][1]
        bruits_avant = [(x, y) for x, y in runs if y <= p0]; bruits_apres = [(x, y) for x, y in runs if x >= p1]
        lead, tail = p0 / 100, (len(seg) - p1) / 100
        msg = []
        if lead > 0.30 or (bruits_avant and lead > 0.15): msg.append(f"début : {lead:.2f} s avant la parole{' + bruit isolé à ' + ', '.join(f'{(a + x) / 100:.2f}' for x, y in bruits_avant) if bruits_avant else ''}")
        if tail > 0.45 and j < len(S) - 1 or (bruits_apres and tail > 0.15 and j < len(S) - 1): msg.append(f"fin : {tail:.2f} s après la parole{' + bruit isolé à ' + ', '.join(f'{(a + x) / 100:.2f}' for x, y in bruits_apres) if bruits_apres else ''}")
        for (x0, y0), (x1, y1) in zip(parole, parole[1:]):
            if (x1 - y0) / 100 > 0.35: msg.append(f"pause de {(x1 - y0) / 100:.2f} s à {(a + y0) / 100:.2f}")
        if msg:
            alertes += 1
            print(f"  {s['id']:5s} {B[j] / 30:6.2f}-{B[j + 1] / 30:6.2f} (rush {s['in']:.2f}) : " + " ; ".join(msg) + f"  « {s.get('text', '')[:50]} »")
    print(f"-> {alertes} morceau(x) à regarder")
