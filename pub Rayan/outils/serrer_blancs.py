#!/usr/bin/env python3
"""Resserre les PETITS BLANCS de la voix montée (Signé 15-17, retour de l'utilisateur 07/11 : « il y a des moments où il y a des petits
   blancs […] ils quittent pas la vidéo au bon moment »). Le resserrage (kit/tighten.py) laisse ~0,2 s aux raccords et ne touche pas aux
   pauses de moins de 0,40 s dans une prise ; une fois la voix débruitée, on entend des blancs de 0,25 à 0,5 s.
   Mesure sur assets/voice.wav (voix montée débruitée) : blanc = sous voix − 24 dB (souffle compris) ; on ne coupe que dans le VRAI
   silence (sous voix − 30 dB, règle « coupes au vrai silence »), à 50 ms au moins de la fin du mot et 40 ms de l'attaque suivante (règles fins_de_mots / vrai silence).
     raccord existant : blanc > 0,22 s -> ramené à ~0,15 s (la fenêtre englobe le raccord : pas de bout de silence isolé) ;
     dans une prise    : blanc ≥ 0,30 s -> ~0,15 s (nouvelle coupe : le plan est redécoupé par plans.py).
   --sauf-avant T : ne touche à rien avant T s (accroche en une seule prise avec panoramique).
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/serrer_blancs.py" <pub> [--sauf-avant 9.9] [--appliquer]
   -> affiche les fenêtres ; --appliquer lance webserve/kit_ws/retoucher.py --retirer … (puis bake_voice, contrôles, plans…)."""
import json, math, subprocess, sys
import numpy as np
ad = sys.argv[1].rstrip("/"); APPLY = "--appliquer" in sys.argv
SAUF = float(sys.argv[sys.argv.index("--sauf-avant") + 1]) if "--sauf-avant" in sys.argv else 0.0
SR = 16000; ST = 0.01; FPS = 30; CIBLE = 0.15
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{ad}/assets/voice.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
w = int(SR * ST); n = len(x) // w
L = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
REF = np.percentile(L[L > np.percentile(L, 30)], 90)
blanc = L < REF - 24; vrai = L < REF - 30
e = json.load(open(f"{ad}/edl.json")); B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
W = json.load(open(f"{ad}/words.json")); W = W["words"] if isinstance(W, dict) else W


def runs(q, a, b):
    out = []; i = a
    while i < b:
        if q[i]:
            j = i
            while j < b and q[j]: j += 1
            out.append((i, j)); i = j
        else: i += 1
    return out


debut = next(i for i in range(n) if not blanc[i]); fin = max(i for i in range(n) if not blanc[i])
ops = []
for g0, g1 in runs(blanc, debut, fin):
    a, b = g0 * ST, g1 * ST; d = b - a
    if a < SAUF: continue
    coupe = [f for f in B[1:-1] if a - 0.02 <= f / FPS <= b + 0.02]
    if (coupe and d <= 0.22) or (not coupe and d < 0.30): continue
    R = d - CIBLE
    s0, s1 = max(runs(vrai, g0, g1), key=lambda r: r[1] - r[0], default=(g0, g0))
    lo, hi = s0 * ST + 0.05, s1 * ST - 0.04                      # fenêtre permise (secondes du montage)
    if hi - lo < 2 / FPS: print(f"  {a:6.2f}-{b:6.2f} {d:.2f}s : pas assez de vrai silence, laissé"); continue
    flo, fhi = math.ceil(lo * FPS - 1e-6), math.floor(hi * FPS + 1e-6)
    k = min(round(R * FPS), fhi - flo)
    if coupe:
        fc = coupe[0]
        if not (flo <= fc <= fhi): print(f"  {a:6.2f}-{b:6.2f} {d:.2f}s : raccord hors du vrai silence, laissé"); continue
        r0 = max(flo, min(fc - k // 2, fhi - k)); r1 = r0 + k        # centrée sur le raccord, bornée au vrai silence
        assert r0 <= fc <= r1, (r0, fc, r1)
    else:
        mid = (flo + fhi) / 2; r0 = round(mid - k / 2); r1 = r0 + k
    if k < 2: print(f"  {a:6.2f}-{b:6.2f} {d:.2f}s : moins de 2 images à retirer, laissé"); continue
    av = [o["w"] for o in W if o["e"] <= a + 0.15][-2:]; ap = [o["w"] for o in W if o["s"] >= b - 0.15][:2]
    print(f"  {a:6.2f}-{b:6.2f} {d:.2f}s {'RACCORD' if coupe else 'prise  '}  retirer {r0 / FPS:.3f}-{r1 / FPS:.3f} ({k / FPS:.2f} s)"
          f"  -> {d - k / FPS:.2f} s   « {' '.join(av)} | {' '.join(ap)} »")
    ops += ["--retirer", f"{r0 / FPS + 0.001:.3f}", f"{r1 / FPS + 0.001:.3f}"]
print(ad, ":", len(ops) // 3, "blanc(s) à resserrer")
if APPLY and ops:
    # Retouche propre (PAS retoucher.py : il SUPPRIME les mots dont le milieu tombe dans la partie retirée — 07/11, « Aperçu », « 100 »,
    # « extension » perdus dans la liste lue, Whisper les datait dans le blanc). Ici la partie retirée est du vrai silence mesuré :
    # aucun mot n'est retiré, un mot mal daté qui y tombe est recalé sur la coupe.
    import os, shutil
    k = 1
    while os.path.exists(f"{ad}/build/avant_blancs_{k}"): k += 1
    bk = f"{ad}/build/avant_blancs_{k}"; os.makedirs(bk)
    for f in ("edl.json", "words.json"): shutil.copy(f"{ad}/{f}", bk)
    WJ = json.load(open(f"{ad}/words.json")); WL = WJ["words"] if isinstance(WJ, dict) else WJ
    fen = sorted(((round(float(ops[i + 1]) * FPS), round(float(ops[i + 2]) * FPS)) for i in range(0, len(ops), 3)), reverse=True)
    for r0, r1 in fen:                                            # de la fin vers le début : les instants restent valables
        Bs = [0]
        for sg in e["segments"]: Bs.append(Bs[-1] + sg["frames"])
        segs = []
        for sg, b0, b1 in zip(e["segments"], Bs, Bs[1:]):
            if b1 <= r0 or b0 >= r1: segs.append(sg); continue
            if b0 < r0: segs.append(dict(sg, frames=r0 - b0))
            if b1 > r1: segs.append(dict(sg, id=sg["id"] + "'", **{"in": round(sg["in"] + (r1 - b0) / FPS, 4)}, frames=b1 - r1))
        e["segments"] = segs
        t0, t1 = r0 / FPS, r1 / FPS; d = t1 - t0
        for o in WL:
            s_, e_ = o["s"], o["e"]
            o["s"] = round(s_ - d if s_ >= t1 else (t0 if s_ > t0 else s_), 3)
            o["e"] = round(e_ - d if e_ >= t1 else (t0 if e_ > t0 else e_), 3)
            if o["e"] < o["s"] + 0.04: o["e"] = round(o["s"] + 0.04, 3)
        e.setdefault("blancs_retires", []).append([round(t0, 3), round(t1, 3)])
    json.dump(e, open(f"{ad}/edl.json", "w"), ensure_ascii=False, indent=1)
    json.dump(WJ, open(f"{ad}/words.json", "w"), ensure_ascii=False, indent=1)
    print(f"  appliqué : {len(fen)} blanc(s), {len(e['segments'])} morceaux, {len(WL)} mots (aucun retiré) ; sauvegarde {bk}")
