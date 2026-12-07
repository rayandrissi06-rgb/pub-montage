"""Contrôle des coupes AVANT tout rendu (retours de l'utilisateur sur la V3 v2, 2026-10-20 : reprise à 0:58, fins de mots coupées à
   1:10 et 1:30 — « tu peux pas faire des erreurs comme ça encore »).
   1. COUPE DANS LA VOIX : chaque début / fin de morceau doit tomber dans un vrai silence (niveau ≤ SEUIL dB sous la voix, mesuré sur
      40 ms au point de coupe). Un « creux » à -24 dB est encore un son de la voix : la fin du mot est rognée (« changer », « l'upsell »).
   2. MOT COLLÉ : voix qui continue juste après une fin de morceau (< 60 ms) = le mot suivant était collé, la coupe est au ras.
   3. MOT ÉTIRÉ : un mot que Whisper fait durer anormalement (> 0,85 s, ou > 0,16 s par lettre) cache presque toujours une reprise
      (« c'est un méca… mécanisme » -> « mécanisme » de 1,4 s) : à écouter.
   python3 kit_tab/controle_coupes.py videos/v03_upsell_onboarding   (lit edl.json et words.json s'ils existent, sinon coupes.py)"""
import sys, os, re, json, wave, numpy as np
SEUIL = -30.0                  # au-dessus : on est encore dans la voix (fond de la pièce ≈ -46 dB)
vid = sys.argv[1].rstrip("/")
_aud = {}


def lev(n):
    if n not in _aud:
        w = wave.open(f"travail/audio/{n}.wav"); sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        hop = sr // 200; e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9)
        _aud[n] = (e, np.percentile(e, 99.5))
    return _aud[n]


def at(n, t0, t1):
    e, ref = lev(n); a, b = int(t0 / 0.005), max(int(t0 / 0.005) + 1, int(t1 / 0.005))
    return float(e[a:b].max() - ref)


muets = []
if os.path.exists(f"{vid}/edl.json"):
    E = json.load(open(f"{vid}/edl.json")); muets = [(g0, g1) for g0, g1, g in E.get("gains", []) if g <= -40]
    segs = [(re.search(r"_(\d{4})_D", s["src"]).group(1), s["in"], s["in"] + s["frames"] / 30) for s in json.load(open(f"{vid}/edl.json"))["segments"]]
else:
    segs = [(m.group(1), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'(?m)^\s*\("(\d{4})", ([\d.]+), ([\d.]+)', open(f"{vid}/coupes.py").read())]
alertes = []; fin_montage = 0.0
for k, (n, a, b) in enumerate(segs):
    fin_montage += b - a
    if any(g0 <= fin_montage - 0.05 <= g1 for g0, g1 in muets): continue        # fin rendue muette exprès (« ok ? » final)
    prev_end = segs[k - 1][2] if k else None; nxt = segs[k + 1][1] if k + 1 < len(segs) else None
    if not (prev_end is not None and abs(prev_end - a) < 0.02 and segs[k - 1][0] == n):        # vraie coupe (pas un simple découpage du resserrage)
        la = at(n, a - 0.005, a + 0.015)                     # au point de coupe (15-20 ms)
        if la > SEUIL: alertes.append(f"morceau {k} ({n}) DÉBUT {a:.2f} s dans la voix ({la:+.0f} dB) : début de mot rogné ou reste du mot précédent")
    if not (nxt is not None and abs(nxt - b) < 0.02 and segs[k + 1][0] == n):
        lb = at(n, b - 0.015, b + 0.005); la2 = at(n, b, b + 0.06)
        if lb > SEUIL: alertes.append(f"morceau {k} ({n}) FIN {b:.2f} s dans la voix ({lb:+.0f} dB) : fin de mot rognée")
        elif la2 > SEUIL + 6 and lb > -38 and k + 1 < len(segs): alertes.append(f"morceau {k} ({n}) FIN {b:.2f} s : la voix reprend {la2:+.0f} dB moins de 60 ms après — mot collé, coupe au ras")
if os.path.exists(f"{vid}/words.json"):
    for w in json.load(open(f"{vid}/words.json")):
        d = w["e"] - w["s"]; L = len(re.sub(r"[^\wÀ-ÿ]", "", w["w"]))
        if d > 0.85 or (L and d > 0.16 * L + 0.25):
            alertes.append(f"mot étiré « {w['w']} » {d:.2f} s à {w['s']:.2f} s du montage : reprise cachée possible, à écouter")

# 4. PAROLE SANS MOT (règle « reprises invisibles », 2026-10-20) : de la voix dans le montage là où la transcription n'a aucun mot
#    pendant > 0,35 s = aparté chuchoté, juron marmonné, reprise effacée -> à écouter. Et écart > 0,9 s entre deux débuts de mots courts.
if os.path.exists(f"{vid}/words.json") and os.path.exists(f"{vid}/assets/voice.wav"):
    W = json.load(open(f"{vid}/words.json"))
    w_ = wave.open(f"{vid}/assets/voice.wav"); sr = w_.getframerate(); nch = w_.getnchannels()
    y = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(np.float32) / 32768
    if nch > 1: y = y.reshape(-1, nch).mean(1)
    hop = sr // 20; ev = 20 * np.log10(np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, "same")[::hop]) + 1e-9); ev -= np.percentile(ev, 99.5)
    cover = np.zeros(len(ev), bool)
    for w in W: cover[max(0, int((w["s"] - 0.15) * 20)):int((w["e"] + 0.15) * 20) + 1] = True
    run = 0
    for k in range(len(ev)):
        if ev[k] > -32 and not cover[k]: run += 1
        else:
            if run >= 7: alertes.append(f"parole sans mot transcrit {run / 20:.2f} s vers {(k - run) / 20:.2f} s du montage (aparté, juron, reprise ?) : à écouter")
            run = 0
    for a, b in zip(W, W[1:]):
        L = len(re.sub(r"[^\wÀ-ÿ]", "", a["w"]))
        if b["s"] - a["s"] > 0.9 + 0.08 * max(0, L - 6) and not re.search(r"[.,;:?!…]$", a["w"]) and b["s"] - a["e"] < 0.2:
            alertes.append(f"écart {b['s'] - a['s']:.2f} s entre « {a['w']} » et « {b['w']} » à {a['s']:.2f} s (mot étiré sans pause) : à écouter")
for a in alertes: print("  ALERTE", a)
print(f"{vid} : {len(segs)} morceaux, {len(alertes)} alerte(s)")
