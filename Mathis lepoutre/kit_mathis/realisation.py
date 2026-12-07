"""Réalisation à deux caméras (calculée à partir des mots et des morceaux, jamais en numéros d'image tapés à la main).
   Angles : F = face (caméra 2), T = face serrée (caméra 2, zoom ancré sur le visage), C = trois-quarts (caméra 1).
   Règles :
   - chaque raccord du montage (reprise retirée, blanc resserré) tombe sur un changement d'angle -> aucun saut d'image ;
   - dans une longue prise, on change d'angle aux fins de phrase / respirations, un plan dure 1,6 à 4,5 s ;
   - l'ACCROCHE s'ouvre de face serrée (il nous regarde), l'APPEL FINAL est de face (bouton face caméra : règle Signé) ;
   - le trois-quarts (il regarde la caméra 1, donc à côté de nous) reste minoritaire et jamais sur une phrase adressée « tu ».
   plans(edl, words, …) -> liste de plans {"f": [a, b], "type": "cam", "cam": 2|1, "zoom": z}"""
import re

FPS = 30
ANGLES = {"F": dict(cam=2, zoom=1.1), "T": dict(cam=2, zoom=1.3), "C": dict(cam=1, zoom=1.1), "CT": dict(cam=1, zoom=1.2)}
# Mathis (2026-11-04) : caméras horizontales -> fenêtre 9:16 recadrée sur le visage (bake.crop) ; zoom 1 = toute la hauteur, déjà serré
# (la tête fait un tiers du cadre) ; ×1,25 au plus (agrandissement ×2,2 d'une source 1080). face_y 0,44 : de l'air au-dessus des cheveux
# pour les titres (YT 160).
# Caméra 1 = trois-quarts : il regarde vers la droite du cadre -> visage à 0,42 (de la place devant lui).
ANGLES_REF = {"S": dict(cam=2, zoom=1.25, face_x=0.5, face_y=0.44), "L": dict(cam=2, zoom=1.0, face_x=0.5),
              "C": dict(cam=1, zoom=1.0, face_x=0.42), "CS": dict(cam=1, zoom=1.25, face_x=0.44, face_y=0.44),
              "M": dict(cam=2, zoom=1.12, face_x=0.5, face_y=0.42)}


def bornes(edl):
    b = [0]
    for s in edl["segments"]: b.append(b[-1] + s["frames"])
    return b


def respirations(wav, seuil_rel=-28.0, min_len=0.10):
    """pauses de la voix montée (secondes) : niveau sous (crête à 95 % + seuil_rel) pendant au moins min_len"""
    import subprocess, numpy as np
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True).stdout, np.float32)
    h = 160; m = len(x) // h; L = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-9)
    low = L < np.percentile(L, 95) + seuil_rel; out, i = [], 0
    while i < m:
        if low[i]:
            j = i
            while j < m and low[j]: j += 1
            if (j - i) / 100 >= min_len: out.append((i / 100, j / 100))
            i = j
        else: i += 1
    return out


def points_de_coupe(words, a, b, lmin=1.5, lmax=4.5, cible=3.0, pauses=()):
    """instants (en images) où changer d'angle à l'intérieur de [a, b] : débuts de mots qui suivent une fin de phrase ou une
       respiration (≥ 0,16 s), choisis pour que les plans durent ~cible s (lmin..lmax)."""
    cands = []
    for i in range(1, len(words)):
        s = words[i]["s"] * FPS
        if not (a + lmin * FPS <= s <= b - lmin * FPS): continue
        gap = max([words[i]["s"] - words[i - 1]["e"]] + [p1 - p0 for p0, p1 in pauses if words[i]["s"] - 0.2 <= p1 <= words[i]["s"] + 0.08])
        fin = re.search(r"[.,;:?!…]$", words[i - 1]["w"]) is not None
        if gap >= 0.16 or fin:
            cands.append((round(s - 2), (2 if fin else 0) + min(gap, 0.5) * 4))      # 2 images avant le mot : la coupe précède la voix
    out, last = [], a
    while b - last > lmax * FPS:
        best = None
        for f, score in cands:
            d = (f - last) / FPS
            if lmin <= d <= lmax and b - f >= lmin * FPS:
                val = score - abs(d - cible)
                if best is None or val > best[1]: best = (f, val)
        if best is None:                    # aucune respiration à la bonne distance : la plus proche de la cible, même au-delà de lmax
            for f, score in cands:
                d = (f - last) / FPS
                if d >= lmin and b - f >= lmin * FPS and (best is None or abs(d - cible) < best[1]): best = (f, abs(d - cible))
        if best is None: break
        out.append(best[0]); last = best[0]
    return out


def plans(edl, words, ordre="TFCFTCF", accroche_fin=None, appel_debut=None, forcer=None, voix=None, ref=False):
    """ordre : cycle des angles ; accroche_fin = image de fin de l'accroche (le 1er plan du corps change d'angle) ;
       appel_debut = image où commence l'appel final (de face jusqu'au bout) ; forcer = {image: "F"|"T"|"C"} angle imposé à un
       plan qui commence à cette image."""
    B = bornes(edl); cuts = set(B)
    tem = [(B[i], B[i + 1], s["temoin"]) for i, s in enumerate(edl["segments"]) if s.get("temoin")]   # témoignages : un seul plan
    if accroche_fin: cuts.add(accroche_fin)
    if appel_debut: cuts.add(appel_debut)
    pauses = respirations(voix) if voix else ()
    for a, b in zip(sorted(cuts), sorted(cuts)[1:]):
        if any(x <= a and b <= y for x, y, _ in tem): continue
        for f in points_de_coupe(words, a, b, pauses=pauses): cuts.add(f)
    cuts = sorted(c for c in cuts if 0 <= c <= B[-1])
    # pas de plan de moins de 0,9 s : fusionner avec le suivant (sauf frontière de morceau, obligatoire)
    seg_b = set(B) | {x for x in (accroche_fin, appel_debut) if x}; clean = [cuts[0]]
    for c in cuts[1:]:
        if c - clean[-1] < 27:
            if c not in seg_b: continue                                  # coupe facultative trop proche : on la saute
            if clean[-1] not in seg_b: clean[-1] = c; continue           # la coupe obligatoire remplace la facultative
        clean.append(c)
    shots, k, prev = [], 0, None
    if ref: ordre = ["L", "C", "S", "L", "CS", "S"] if ordre == "TFCFTCF" else ordre
    AN = ANGLES_REF if ref else ANGLES
    for a, b in zip(clean, clean[1:]):
        if b <= a: continue
        nom = next((n for x, y, n in tem if x <= a < y), None)
        if nom:                                                          # la vidéo du client, d'un seul tenant
            shots.append({"f": [a, b], "type": "temoin", "nom": nom, "angle": "TEM"}); prev = "TEM"; continue
        if forcer and a in forcer: ang = forcer[a]
        elif appel_debut is not None and a >= appel_debut: ang = ("S" if prev == "L" else "L") if ref else ("T" if prev == "F" else "F")
        elif a == 0: ang = "S" if ref else "T"
        else:
            ang = ordre[k % len(ordre)]; k += 1
            if ang == prev: ang = ordre[k % len(ordre)]; k += 1
        shots.append(dict({"f": [a, b], "type": "cam"}, **AN[ang], angle=ang)); prev = ang
    for x, y in zip(shots, shots[1:]):
        assert x["f"][1] == y["f"][0]
        if x["angle"] == y["angle"]: print(f"  ATTENTION même angle de part et d'autre de l'image {x['f'][1]}")
    for s in shots:
        if s["f"][1] - s["f"][0] < 24: print(f"  ATTENTION plan court ({(s['f'][1] - s['f'][0]) / FPS:.2f} s) à {s['f'][0] / FPS:.2f} s")
    return shots
