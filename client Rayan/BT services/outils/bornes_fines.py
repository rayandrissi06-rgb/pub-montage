#!/usr/bin/env python3
"""Pose les bornes de chaque morceau gardé (voix.json : options « a » / « b ») au VRAI silence du rush DÉBRUITÉ (règle fins de mots,
   tous les projets) : fin = dernier son du mot (> voix − 40 dB ; occlusion « t », traîne « r » gardées, respiration exclue), + 50 ms ; début = attaque − 50 ms. Jamais dans le
   morceau voisin du rush (± 30 ms), jamais plus de 0,35 s au-delà de la borne de morceaux_brut (au-delà : alerte, à écouter).
   Les autres options (gap…) sont gardées. Ensuite : voix_enregistree.sh (voix.py, mots.py, contrôles) puis fins_morceaux.py.
   usage (racine) : work/.venv/bin/python "client Rayan/BT services/outils/bornes_fines.py" <pub> …"""
import json, os, subprocess, sys
import numpy as np
ST = 0.01; SIL = 3     # 30 ms de silence (voix − 40 dB) ; les occlusions et les respirations sont reconnues à la fin (06/11)
for pub in sys.argv[1:]:
    pub = pub.rstrip("/"); cfg = json.load(open(f"{pub}/voix.json")); M = json.load(open(cfg["morceaux"]))
    den = os.path.join(os.path.dirname(os.path.dirname(cfg["src"])), "travail", os.path.splitext(os.path.basename(cfg["src"]))[0] + "_debruite.wav")
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", den, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    n = int(ST * 16000); m = len(y) // n
    L = 20 * np.log10(np.sqrt((y[:m * n].reshape(m, n) ** 2).mean(1)) + 1e-9); thr = np.percentile(L, 95) - 40; q = L < thr
    fr = lambda t: min(max(int(round(t / ST)), 0), m - 1)
    alertes = []
    for e in cfg["keep"]:
        k = e[0]; opt = e[2] if len(e) > 2 else {}
        a0, b0 = M[k]["a"], M[k]["b"]
        lo = M[k - 1]["b"] + 0.03 if k > 0 else 0.0; hi = M[k + 1]["a"] - 0.03 if k + 1 < len(M) else m * ST
        # fin : suivre la parole depuis la borne brute ; à chaque silence (30 ms), regarder ce qui suit dans les 120 ms :
        #   son fort (> -35 dB) = occlusion dans le mot (« vi-t-e », « Au-b-e ») -> on continue ;
        #   bout bref (≤ 0,2 s) puis silence = traîne du mot (« r » final, relâchement) -> gardé, on continue ;
        #   son long et faible = RESPIRATION (-42 à -55 dB, 0,3-0,5 s, que DeepFilterNet laisse) -> fin avant elle ; rien -> fin.
        pos, lim = fr(b0 - 0.05), fr(hi); end = None
        while pos < lim:
            while pos < lim and not q[pos:pos + 3].all(): pos += 1
            qf = pos
            ns = next((x for x in range(qf + 3, min(lim, qf + 12)) if not q[x]), None)
            if ns is None: end = qf; break
            be = next((x for x in range(ns, min(lim, ns + 60)) if q[x:x + 3].all()), min(lim, ns + 60))
            if L[ns:be].max() > -35 or be - ns <= 20: pos = be; continue
            end = qf; break
        if end is None: end = lim; alertes.append(f"m{k} fin : parole jusqu'au morceau voisin ({hi:.2f})")
        b = min(hi, end * ST + 0.05)
        if "b_fixe" in opt: b = opt["b_fixe"]          # tranché à l'écoute / au profil (ex. « rénovation ? » collé à la prise suivante)
        # début : depuis la borne brute, reculer jusqu'à 30 ms de silence
        i = fr(a0 + 0.05); lim = fr(max(lo, a0 - 0.35))
        while i > lim and not q[max(0, i - SIL + 1):i + 1].all(): i -= 1
        if i <= lim: alertes.append(f"m{k} début : pas de silence après {max(lo, a0 - 0.35):.2f} -> borne {max(lo, a0 - 0.35):.2f}")
        first = i + 1
        while first < fr(a0 + 0.6) and q[first]: first += 1                     # attaque
        a = max(lo, first * ST - 0.05)
        if "a_fixe" in opt: a = opt["a_fixe"]
        opt = dict(opt, a=round(a, 2), b=round(b, 2))
        e[:] = [k, e[1], opt]
    # deux morceaux voisins dans le rush, gardés tous les deux : jamais de chevauchement (un bout entendu deux fois) -> coupe commune
    # au point le plus bas du silence qui les sépare (rush débruité)
    K = cfg["keep"]
    for x, y2 in zip(K, K[1:]):
        if y2[0] == x[0] + 1 and x[2]["b"] > y2[2]["a"]:
            i0, i1 = fr(M[x[0]]["b"]), fr(M[y2[0]]["a"])
            c = (i0 + int(np.argmin(L[i0:i1 + 1]))) * ST if i1 > i0 else (M[x[0]]["b"] + M[y2[0]]["a"]) / 2
            x[2]["b"] = y2[2]["a"] = round(c, 2)
            alertes.append(f"m{x[0]} | m{y2[0]} voisins : coupe commune à {c:.2f} ({L[fr(c)]:.0f} dB)")
    with open(f"{pub}/voix.json", "w") as f:
        f.write("{" + ", ".join(f"{json.dumps(x)}: {json.dumps(v, ensure_ascii=False)}" for x, v in cfg.items() if x != "keep") + ', "keep": [\n')
        f.write(",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in cfg["keep"]) + "\n]}\n")
    print(f"== {pub} : {len(cfg['keep'])} morceaux bornés au silence débruité" + ("".join("\n  ⚠ " + x for x in alertes) or ""))
