"""Deuxième resserrage, léger, sur une pub déjà montée (retour de l'utilisateur, 04/11 : « cut un tout petit peu plus les blancs, à 1:17
   il y a un chouïa trop de blanc ») : chaque blanc de la voix montée (niveau < crête - 30 dB, pas de 10 ms) ramené à ~0,17 s dans une
   prise (KA après le mot, KB avant le suivant) et à ~0,20 s à un raccord ; on retire le MILIEU du blanc, jamais un bord de mot.
   - dans une prise : seulement si les deux bouts gardent >= 1,3 s (chaque coupe = un changement d'angle : pas de plan qui saute) ;
   - jamais dans un témoignage (bornes posées à l'écoute) ni au tout début / à la fin ;
   - words.json recalé (pas de nouvelle transcription) ; sauvegarde dans build/avant_resserrage_plus/.
   Ensuite : kit/bake_voice.py puis outils/passe_coupes.sh (fins de mots, doublons, reprises, texte complet) et les écoutes.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/resserrer_plus.py" <dossier vidéo> [--appliquer]"""
import json, os, shutil, subprocess, sys
import numpy as np
V = sys.argv[1].rstrip("/"); APP = "--appliquer" in sys.argv; FPS = 30
SEUIL_P, KA, KB = .25, .10, .07           # dans une prise : blanc >= 0,25 s -> 0,17 s
SEUIL_R, RA, RB = .28, .12, .08           # raccord : blanc >= 0,28 s -> 0,20 s
BOUT = 1.3                                # règle des ressauts (fins_de_mots) : pas de bout < 1,3 s entre deux coupes
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json")); S = e["segments"]
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{V}/assets/voice.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                 capture_output=True).stdout, np.float32)
hop = 160; m = len(x) // hop; L = 20 * np.log10(np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9)
sil = L < np.percentile(L, 95) - 30
B = [0.0]
for s in S: B.append(B[-1] + s["frames"] / FPS)
blancs, i = [], 0
while i < m:
    if sil[i]:
        j = i
        while j < m and sil[j]: j += 1
        if .3 < i / 100 and j / 100 < B[-1] - .5: blancs.append((i / 100, j / 100))
        i = j
    else: i += 1
retire = []                               # (temps de sortie, durée retirée) pour recaler les mots
coupe = {}                                # coupe[k] = [(f1, f2)] : images (relatives au morceau k) gardées jusqu'à f1, reprises à f2
trim_fin, trim_debut = {}, {}
for a, b in blancs:
    k = next(n for n in range(len(S)) if B[n] <= a < B[n + 1])
    if b <= B[k + 1] + 1e-6:                                            # dans une prise
        if b - a < SEUIL_P or S[k].get("temoin"): continue
        prec = B[k] + (coupe[k][-1][1] / FPS if coupe.get(k) else 0)    # début du bout (après une coupe déjà posée dans ce morceau)
        if a - prec < BOUT or B[k + 1] - b < BOUT: print(f"  {a:6.2f} {b - a:.2f} s dans une prise : laissé (bout < {BOUT} s)"); continue
        f1 = round((a + KA - B[k]) * FPS); f2 = round((b - KB - B[k]) * FPS)
        if f2 - f1 < 2: continue
        coupe.setdefault(k, []).append((f1, f2)); retire.append((B[k] + f1 / FPS, (f2 - f1) / FPS))
        print(f"  {a:6.2f} {b - a:.2f} s dans une prise -> {b - a - (f2 - f1) / FPS:.2f} s")
    else:                                                               # raccord k | k+1 (le blanc peut déborder d'un seul morceau)
        if k + 2 >= len(B) or b > B[k + 2] or b - a < SEUIL_R or S[k].get("temoin") or S[k + 1].get("temoin"): continue
        pa, pb = B[k + 1] - a, b - B[k + 1]                             # blanc de chaque côté du raccord ; on en garde RA + RB en tout
        ka = min(pa, max(RA, RA + RB - pb)); kb = min(pb, RA + RB - ka)
        df = max(0, round((pa - ka) * FPS)); dd = max(0, round((pb - kb) * FPS))
        if df + dd < 2: continue
        trim_fin[k] = df; trim_debut[k + 1] = dd
        retire.append((B[k + 1] - df / FPS, (df + dd) / FPS))
        print(f"  {a:6.2f} {b - a:.2f} s au raccord -> {b - a - (df + dd) / FPS:.2f} s")
out = []
for k, s in enumerate(S):
    s = dict(s)
    if k in trim_debut: s["in"] = round(s["in"] + trim_debut[k] / FPS, 3); s["frames"] -= trim_debut[k]
    if k in trim_fin: s["frames"] -= trim_fin[k]
    if k in coupe:                                                      # le morceau en plusieurs bouts
        td = trim_debut.get(k, 0); deb = 0; base_in = s["in"]; reste = s["frames"]; n = 0
        for f1, f2 in coupe[k]:
            f1 -= td; f2 -= td
            out.append(dict(s, id=s["id"] + ("" if n == 0 else chr(97 + n)), **{"in": round(base_in + deb / FPS, 3)}, frames=f1 - deb)); deb = f2; n += 1
        out.append(dict(s, id=s["id"] + chr(97 + n), **{"in": round(base_in + deb / FPS, 3)}, frames=reste - deb))
    else: out.append(s)
gain = sum(d for _, d in retire)
print(f"{V} : {len(retire)} blanc(s) raccourci(s), {gain:.2f} s de moins ({B[-1]:.2f} -> {B[-1] - gain:.2f} s)")
if APP and retire:
    sv = f"{V}/build/avant_resserrage_plus"; os.makedirs(sv, exist_ok=True)
    for f in ("edl.json", "words.json"): shutil.copyfile(f"{V}/{f}", f"{sv}/{f}")
    def nt(t):                                                          # temps d'avant -> temps d'après
        dec = 0.0
        for t0, d in sorted(retire):
            if t >= t0 + d: dec += d
            elif t > t0: return round(t0 - dec, 3)
        return round(t - dec, 3)
    for w in W: w["s"], w["e"] = nt(w["s"]), nt(w["e"])
    e["segments"] = out                                                 # plans : un seul provisoire (kit/compose en veut), refaits par plan.py
    e["shots"] = [{"f": [0, sum(s["frames"] for s in out)], "type": "cam", "cam": 2, "zoom": 1.0}]
    json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1); json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=1)
    print(f"  appliqué (sauvegarde : {sv}) -> kit/bake_voice.py puis outils/passe_coupes.sh")
