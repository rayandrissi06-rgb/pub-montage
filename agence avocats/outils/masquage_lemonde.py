"""Masquage par la musique, pour les pubs ScaleLabs v2 (une seule bande-son livrée : assets/mix_LeMonde.wav).
   kit/masquage_mix.py ne compare que les versions mix_[A-D]_* (ici : les anciennes v1 du 03/11, plus livrées) et veut 2 autres versions
   pour confirmer un mot perdu. Ici : fenêtres de 12 s (pas de 10 s), Whisper large sur la VOIX SEULE, la NOUVELLE bande-son et la bande-son
   PRÉCÉDENTE (déjà livrée, build/mix_LeMonde_chaine_0511.wav). Un mot entendu dans la voix ET dans la précédente mais perdu dans la nouvelle
   (2 mots, ou un mot de ≥ 4 lettres) = masquage apporté par le changement -> code 1. Un mot perdu dans les deux = signalé (déjà livré ainsi).
   usage (racine) : work/.venv/bin/python "agence avocats/outils/masquage_lemonde.py" <dossier vidéo> […]"""
import difflib, os, re, subprocess, sys, tempfile, unicodedata
import mlx_whisper


def norm(t):                                    # mêmes fonctions que kit/masquage_mix.py (qui s'exécute à l'import : recopiées)
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    # pluriels muets : « leur demande » / « leurs demandes » = même son (pub 10, 14/11 : fausse alerte) -> s / x final retiré
    return [re.sub(r"(?<=[a-z]{2})[sx]$", "", w) for w in re.findall(r"[a-z0-9]+", t)]


def tr(src, a, b):
    tmp = os.path.join(tempfile.gettempdir(), f"masq_{os.getpid()}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-to", f"{b:.2f}", "-i", src, "-ac", "1", "-ar", "16000", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False, temperature=0.0)
    return r["text"].strip()


def duree(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)


def bord_de_fenetre(V, voix, neuf, avant, perdu, a, b):
    """pub 13 (14/11) : « premier » à 9,9-10,2 s, coupé par le bord de la fenêtre 10-22 s -> « …mier » pas reconnu dans un mixage.
       Le mot perdu est retrouvé dans words.json, puis retranscrit dans une fenêtre de 8 s CENTRÉE sur lui : s'il y est entendu dans la
       nouvelle bande-son (ou perdu aussi dans la voix seule), ce n'était qu'un bord de fenêtre."""
    import json
    W = json.load(open(f"{V}/words.json")); cible = perdu[0]
    for w in W:
        if norm(w["w"])[:1] == [cible] and a - 0.5 <= w["s"] <= b + 0.5:
            c0, c1 = max(0.0, w["s"] - 4.0), w["e"] + 4.0
            rv, rn = norm(tr(voix, c0, c1)), norm(tr(neuf, c0, c1))
            def contient(r): return any(r[k:k + len(perdu)] == perdu for k in range(len(r)))
            if contient(rn) or not contient(rv): return True
    return False


pb = 0
for V in sys.argv[1:]:
    V = V.rstrip("/"); voix = f"{V}/assets/voice.wav"; neuf = f"{V}/assets/mix_LeMonde.wav"; avant = f"{V}/build/mix_LeMonde_chaine_0511.wav"
    D = duree(voix); t = 0.0; print(f"== {V} ({D:.0f} s) : voix / Le Monde nouvelle voix / Le Monde du 05/11", flush=True)
    while t < D - 0.5:
        a, b = t, min(D, t + 12.0); ref = norm(tr(voix, a, b))
        def gardes(p):
            ok = set()
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, norm(tr(p, a, b))).get_opcodes():
                if op == "equal": ok.update(range(i1, i2))
            return ok
        okn = gardes(neuf); oka = gardes(avant) if os.path.exists(avant) else set(range(len(ref))); i = 0
        while i < len(ref):
            if i in okn: i += 1; continue
            j = i
            while j < len(ref) and j not in okn: j += 1
            perdu = ref[i:j]
            if (len(perdu) >= 2 or max(len(w) for w in perdu) >= 4) and bord_de_fenetre(V, voix, neuf, avant, perdu, a, b):
                print(f"  (bord de fenêtre) {a:6.1f}-{b:5.1f} s : « {' '.join(perdu)} » retrouvé dans une fenêtre centrée sur le mot", flush=True)
            elif len(perdu) >= 2 or max(len(w) for w in perdu) >= 4:
                if all(k in oka for k in range(i, j)):
                    pb += 1; print(f"  MASQUÉ (nouveau) {a:6.1f}-{b:5.1f} s : « {' '.join(perdu)} » perdu dans la nouvelle bande-son", flush=True)
                else:
                    print(f"  (déjà avant)     {a:6.1f}-{b:5.1f} s : « {' '.join(perdu)} » perdu aussi dans la bande-son du 05/11", flush=True)
            i = j
        t += 10.0
print(f"-> {pb} masquage(s) apporté(s) par la nouvelle voix" + ("" if pb else " : aucun"))
sys.exit(1 if pb else 0)
