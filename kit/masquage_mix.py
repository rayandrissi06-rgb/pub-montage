#!/usr/bin/env python3
"""MASQUAGE PAR LA MUSIQUE — TOUS LES PROJETS (09/11, webserve v28 : « Carrefour » entendu « à 4 ans » sur la version Winning, la
   musique de l'accroche 6 dB au-dessus de la fin du mot ; la voix seule était bonne). Compare, fenêtre par fenêtre, la transcription
   de la VOIX SEULE (assets/voice.wav) et celle de CHAQUE BANDE-SON livrée (assets/mix_*.wav) : un mot reconnu dans la voix mais
   perdu / changé dans un mixage = la musique le masque à cet endroit (baisser la musique là : intro, creux, under_voice_db).
   Fenêtres de 12 s qui se chevauchent de 2 s, Whisper large ; ne compte que les écarts répétés sur 2 mots ou un mot de ≥ 4 lettres.
   usage (racine) : work/.venv/bin/python kit/masquage_mix.py <dossier vidéo> [<dossier vidéo> …]   -> code 1 s'il y a un masquage"""
import difflib, glob, os, re, subprocess, sys, tempfile, unicodedata
import mlx_whisper

def norm(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", t)

def tr(src, a, b):
    tmp = os.path.join(tempfile.gettempdir(), f"masq_{os.getpid()}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-to", f"{b:.2f}", "-i", src, "-ac", "1", "-ar", "16000", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", condition_on_previous_text=False, temperature=0.0)
    return r["text"].strip()

def duree(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

# Whisper varie d'une transcription à l'autre (« long terme » -> « l'enfer » sur les 4 versions) : un mot n'est MASQUÉ que s'il est
# perdu dans une version alors qu'au moins 2 AUTRES versions l'entendent (le défaut tient à cette musique-là, pas à Whisper).
pb = 0
for V in sys.argv[1:]:
    V = V.rstrip("/"); voix = f"{V}/assets/voice.wav"; mixes = sorted(glob.glob(f"{V}/assets/mix_[A-D]_*.wav"))
    D = duree(voix); t = 0.0; print(f"== {V} ({D:.0f} s, {len(mixes)} bandes-son)", flush=True)
    while t < D - 0.5:
        a, b = t, min(D, t + 12.0); ref = norm(tr(voix, a, b)); garde = {}
        for m in mixes:                                    # pour chaque version : indices des mots de la voix retrouvés
            got = norm(tr(m, a, b)); ok = set()
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, got).get_opcodes():
                if op == "equal": ok.update(range(i1, i2))
            garde[m] = (ok, got)
        for m in mixes:
            ok, got = garde[m]; i = 0
            while i < len(ref):
                if i in ok: i += 1; continue
                j = i
                while j < len(ref) and j not in ok: j += 1
                perdu = ref[i:j]; autres = sum(1 for m2 in mixes if m2 != m and all(k in garde[m2][0] for k in range(i, j)))
                if (len(perdu) >= 2 or max(len(w) for w in perdu) >= 4) and autres >= 2:
                    pb += 1
                    print(f"  MASQUÉ {os.path.basename(m)[4:-4]:14s} {a:6.1f}-{b:5.1f} s : « {' '.join(perdu)} » perdu (entendu dans {autres} autres versions)", flush=True)
                i = j
        t += 10.0
print(f"-> {pb} écart(s) voix / mixage" + (" : écouter, baisser la musique à ces endroits" if pb else " : aucun mot masqué par la musique"))
sys.exit(1 if pb else 0)
