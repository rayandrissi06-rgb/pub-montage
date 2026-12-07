import sys, wave, numpy as np
def load(path):
    w = wave.open(path); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return x, sr
def env_db(x, sr, win=0.010):
    n = int(sr * win); m = len(x) // n
    r = np.sqrt((x[:m * n].reshape(m, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(r), win
def blocks(x, sr, a, b, thr_rel=-32, min_sil=0.12, min_speech=0.06, ref=None):
    """speech blocks within [a,b] : list of (start,end,peak_db)
       KIT_VAD_DB (variable d'environnement) impose le seuil : rushes tournés dehors, bruit de fond haut (webserve : -24)"""
    import os
    if os.environ.get("KIT_VAD_DB"): thr_rel = float(os.environ["KIT_VAD_DB"])
    e, win = env_db(x, sr)
    if ref is None: ref = np.percentile(e, 99.5)
    i0, i1 = int(a / win), int(b / win)
    sp = e[i0:i1] > (ref + thr_rel)
    out = []; i = 0; n = len(sp)
    while i < n:
        if sp[i]:
            j = i
            gap = 0; last = i
            while j < n and gap * win < min_sil:
                if sp[j]: last = j; gap = 0
                else: gap += 1
                j += 1
            s, t = i, last + 1
            if (t - s) * win >= min_speech:
                out.append((a + s * win, a + t * win, float(e[i0 + s:i0 + t].max() - ref)))
            i = j
        else: i += 1
    return out, ref
if __name__ == "__main__":
    x, sr = load(sys.argv[1])
    a, b = float(sys.argv[2]), float(sys.argv[3])
    bl, ref = blocks(x, sr, a, b)
    print("ref %.1f dB" % ref)
    prev = None
    for s, t, p in bl:
        gap = "" if prev is None else "  (gap %.2f)" % (s - prev)
        print("%8.2f - %8.2f  dur %.2f  peak %+.1f%s" % (s, t, t - s, p, gap)); prev = t
