"""Découpe de la voix de Mathis (micro recalé sur l'image) et fabrication de l'edl.json d'une vidéo.
   Les temps donnés ici sont ceux de la TRANSCRIPTION (micro brut) ; le recalage micro -> image (travail/calage.json) est ajouté
   ici, une seule fois : dans edl.json tout est en temps des caméras (= temps de micro_cale.wav).

   mesure(t0, t1)            -> début et fin RÉELS de la parole autour de [t0, t1] + pauses internes (≥ 0,12 s)
   mkedl(vid, morceaux)      morceaux = [(t0, t1, "texte"), …] en temps de transcription ; marges posées dans le silence
       chaque morceau peut avoir un 4e élément dict : {"pre": 0.08, "post": 0.10, "exact": True, "src": "lenny"} — "src" = témoignage
       client (temps de sa vidéo, sources.TEMOINS)"""
import json, os, wave
import numpy as np
import sources as S

FPS = 30
_lev = None


def niveau():
    """niveau du micro brut, en dB par pas de 10 ms (calculé une fois)"""
    global _lev
    if _lev is None:
        # version 16 kHz / 16 bits du micro brut (travail/audio/micro16k.wav, même temps que la transcription) : 8 fois plus légère
        w = wave.open(S.MICRO16); sr = w.getframerate(); n = w.getnframes()
        x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
        hop = sr // 100; m = len(x) // hop
        _lev = 20 * np.log10(np.sqrt((x[:m * hop].reshape(m, hop) ** 2).mean(1)) + 1e-9)
    return _lev


def mesure(t0, t1, seuil=-50.0, marge=0.6):
    """bornes réelles de la parole : premier / dernier pas de 10 ms au-dessus du seuil dans [t0 - marge, t1 + marge]
       (micro de Mathis : fond ≈ -70 dB, voix -30 à -20 dB)."""
    L = niveau(); a, b = int((t0 - marge) * 100), int((t1 + marge) * 100)
    on = np.where(L[a:b] > seuil)[0]
    if not len(on): return None
    s, e = (a + on[0]) / 100, (a + on[-1] + 1) / 100
    pauses, k = [], on[0]
    for i in range(1, len(on)):
        if on[i] - on[i - 1] >= 12: pauses.append(((a + on[i - 1] + 1) / 100, (a + on[i]) / 100))
    return s, e, pauses


def etendre(t0, t1, seuil=-52.0, silence=0.12, maxi=0.35):
    # Mathis : seuil -52 (au lieu de -62) — entre deux phrases son micro reste à -53/-60 dB (souffle, pièce) : à -62 le silence
    # n'était jamais trouvé, chaque bord s'allongeait de 0,35 s et mordait le faux départ suivant (« jamais, et… », pub 1)
    """bornes données (mesurées à -50 dB) -> bornes du SON réel à -62 dB : un « s » initial ou une fin de mot douce sont plus bas que
       -50 dB (« Si tu veux » perdait 0,06 s de son « s »). On s'étend au plus de `maxi` s et on s'arrête au premier silence de
       `silence` s : jamais sur un mot voisin."""
    L = niveau(); a, b = int(t0 * 100), int(t1 * 100)
    k, sil, best = a, 0, a
    while k > a - int(maxi * 100):
        k -= 1
        if L[k] > seuil: best = k; sil = 0
        else:
            sil += 1
            if sil >= silence * 100: break
    k, sil, last = b, 0, b
    while k < b + int(maxi * 100):
        k += 1
        if L[k] > seuil: last = k; sil = 0
        else:
            sil += 1
            if sil >= silence * 100: break
    return best / 100, (last + 1) / 100


def mkedl(vid, morceaux, grade=None):
    segs = []
    for k, m in enumerate(morceaux):
        t0, t1, txt = m[:3]; o = m[3] if len(m) > 3 else {}
        if o.get("src"):                             # témoignage client (preuve) : temps de SA vidéo, son préparé à part, jamais resserré
            wav, video = S.TEMOINS[o["src"]]; pre, post = o.get("pre", 0.06), o.get("post", 0.10)
            n = round((t1 + post - (t0 - pre)) * FPS)
            segs.append({"id": f"S{k + 1}", "src": wav, "in": round(t0 - pre, 3), "frames": n, "text": txt, "temoin": o["src"],
                         "video": video, "reel": True})
            continue
        if o.get("exact"):                           # reprise collée (creux de 40 ms) : bornes données telles quelles
            pre, post = o.get("pre", 0.0), o.get("post", 0.0)
        else:
            t0e, t1 = etendre(t0, t1)                 # (2026-10-20) bornes au son réel, -62 dB
            if not o.get("debut_exact"): t0 = t0e     # reprise collée juste avant (« Et parmi… Et parmi ») : début tel quel
            pre, post = o.get("pre", 0.0 if o.get("debut_exact") else 0.04), o.get("post", 0.6 if k == len(morceaux) - 1 else 0.06)   # fin qui respire (tighten : 0,45 s)
        a = round(t0 - pre + S.calage(t0), 3); n = round((t1 + post - (t0 - pre)) * FPS)   # dérive micro / caméras : décalage propre à chaque morceau
        sg = {"id": f"S{k + 1}", "src": S.VOIX, "in": a, "frames": n, "text": txt}
        segs.append(sg)
    e = {"fps": FPS, "segments": segs}
    if grade: e["grade"] = grade
    p = f"{vid}/edl.json"
    if os.path.exists(p):                       # garder ce qui a été posé ensuite (plans, gains…) si les morceaux n'ont pas changé
        old = json.load(open(p))
        if [(s["in"], s["frames"]) for s in old["segments"]] == [(s["in"], s["frames"]) for s in segs]: e = old | {"segments": segs}
    os.makedirs(vid, exist_ok=True); json.dump(e, open(p, "w"), ensure_ascii=False, indent=1)
    tot = sum(s["frames"] for s in segs)
    print(f"edl : {len(segs)} morceaux, {tot} images = {tot / FPS:.2f} s")
    return e
