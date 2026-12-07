"""Voix v3 (2026-11-14) : refait la voix d'une pub déjà montée avec la chaîne v3 (agence avocats/voix_chaine.txt + videos/sNN/voix_chaine.txt),
   SANS toucher au montage ni à l'image, puis exporte une nouvelle version.
   Pourquoi : « la voix est encore bizarre » après la correction du 05/11 ; mesuré contre la voix isolée de l'autre monteur (réfs Pub5/Pub7) :
   la différence était la dynamique (compresseur 4:1 rapide -> voix « pompée »), pas l'égaliseur. Voir l'en-tête de voix_chaine.txt.
   Étapes : sauvegarde (build/voice_chaine_0511.wav, build/voice.reprises_chaine_0511.txt, build/mix_LeMonde_chaine_0511.wav)
   -> kit/bake_voice.py -> plan.py (mix ; « plans modifiés » = arrêt, le rendu ne correspondrait plus) -> lint -> coupes_animations
   -> reprises_fines sur la nouvelle voix, alertes comparées à celles du 05/11 (déjà écoutées) -> masquage par la musique
   -> export ScaleLabs_PubNN_<Accroche>_V3 (8-14) / _V2 (15-20) sur le rendu existant (renders/sNN_v2.mp4).
   Une alerte NOUVELLE : rien n'est noté ni exporté (écoute isolée d'abord).
   usage (racine) : work/.venv/bin/python "agence avocats/outils/voix_v3.py" s08_… s09_… …"""
import fcntl, os, re, shutil, subprocess, sys, time
J = "agence avocats"; PY = "work/.venv/bin/python"
ENV = dict(os.environ, KIT_WORK=f"{J}/travail", KIT_RUSH=f"{J}/rush", KIT_WHISPER="mlx-community/whisper-large-v3-mlx",
           HF_HUB_OFFLINE="1", HYPERFRAMES_TELEMETRY_DISABLED="1")


def alertes(p):
    """[(t, texte)] des lignes « >>> » d'un voice.reprises.txt"""
    out = []
    for l in open(p):
        m = re.match(r"\s*([0-9.]+)-\s*[0-9.]+ \[m\d+\] (.*>>>.*)", l)
        if m: out.append((float(m.group(1)), re.sub(r"\s+", " ", m.group(2).split(">>>")[1]).strip()))
    return out


def run(cmd, heavy=False, ok_codes=(0,), **kw):
    lock = None
    if heavy:                                   # une étape lourde à la fois (machine de 16 Go), comme chaine.py
        lock = open(f"{J}/travail/.etape_lourde.lock", "w"); fcntl.flock(lock, fcntl.LOCK_EX)
        subprocess.run([f"{J}/outils/attendre_machine.sh"], stdout=subprocess.DEVNULL)
    r = subprocess.run(cmd, env=ENV, capture_output=True, text=True, **kw)
    if lock: lock.close()
    if r.returncode not in ok_codes: raise SystemExit(f"ÉCHEC : {' '.join(cmd)}\n{(r.stdout + r.stderr)[-1500:]}")
    return r.returncode, r.stdout + r.stderr


def dur(p): return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])[1])


def une(d):
    V = f"{J}/videos/{d}"; A = f"{V}/assets"; B = f"{V}/build"; t0 = time.time()
    for src, dst in [(f"{A}/voice.wav", f"{B}/voice_chaine_0511.wav"), (f"{A}/voice.reprises.txt", f"{B}/voice.reprises_chaine_0511.txt"),
                     (f"{A}/mix_LeMonde.wav", f"{B}/mix_LeMonde_chaine_0511.wav")]:
        if not os.path.exists(dst): shutil.copy2(src, dst)
    out = run([PY, "kit/bake_voice.py", V])[1]
    chaine = re.search(r"chaîne de voix : (.*)", out).group(1)
    ecart = dur(f"{A}/voice.wav") - dur(f"{B}/voice_chaine_0511.wav")
    if abs(ecart) > 0.05: raise SystemExit(f"{d} : durée de la voix changée de {ecart:+.3f} s")
    p = run([PY, f"{V}/plan.py"])[1]
    if "plans modifiés" in p: raise SystemExit(f"{d} : plan.py dit « plans modifiés » — le rendu existant ne correspond plus")
    att = [l.strip() for l in p.splitlines() if "ATTENTION" in l]
    lint = run(["npx", "--yes", "hyperframes@0.6.81", "lint"], cwd=V)[1]
    if "0 errors, 0 warnings" not in lint: raise SystemExit(f"{d} : lint\n{lint[-600:]}")
    ca = run([PY, f"{J}/outils/coupes_animations.py", V])[1].strip().splitlines()[-1]
    if " 0 coupe" not in ca: raise SystemExit(f"{d} : {ca}")
    run([PY, "kit/reprises_fines.py", f"{A}/voice.wav"], heavy=True)
    avant, apres = alertes(f"{B}/voice.reprises_chaine_0511.txt"), alertes(f"{A}/voice.reprises.txt")
    # déjà écoutées : alertes du 05/11 (même texte) ou verdict écrit après écoute isolée du rush (reprises_verifiees.json, t ± 0,4 s)
    import json
    vf = f"{V}/reprises_verifiees.json"; verdicts = [v["t"] for v in json.load(open(vf))] if os.path.exists(vf) else []
    neuves = [(t, x) for t, x in apres if not any(abs(t - t2) < .4 and x == x2 for t2, x2 in avant)
              and not any(abs(t - t2) < .4 for t2 in verdicts)]
    print(f"{d} : chaîne {os.path.relpath(chaine, J)}, durée {ecart:+.3f} s, lint OK, {ca.split(' : ')[-1]}, alertes {len(avant)} -> {len(apres)}"
          + "".join(f"\n   {l}" for l in att), flush=True)
    if neuves:
        for t, x in neuves: print(f"   NOUVELLE alerte {t:.2f} s : {x}", flush=True)
        print(f"   -> À ÉCOUTER avant l'export (rien d'exporté)", flush=True); return False
    # kit/masquage_mix.py ne regarde que les anciennes versions v1 (mix_A-D, plus livrées) : contrôle propre à la bande-son Le Monde
    code, m = run([PY, f"{J}/outils/masquage_lemonde.py", V], heavy=True, ok_codes=(0, 1))
    masq = [l.strip() for l in m.splitlines() if "MASQUÉ" in l or "déjà avant" in l or l.startswith("->")]
    for l in masq:
        if "déjà avant" in l: print(f"   {l}", flush=True)
    if code:
        print(f"   MASQUAGE par la musique :\n   " + "\n   ".join(masq) + "\n   -> rien d'exporté", flush=True); return False
    with open(f"{B}/relecture.txt", "a") as f:
        f.write(f"\n2026-11-14 : voix v3 ({os.path.relpath(chaine, J)} : compresseur doux et continu calé sur la voix isolée de la réf), montage "
                f"inchangé ; reprises_fines relancé : {len(apres)} alerte(s), toutes déjà écoutées et écartées avant (reprises_verifiees.json) ; "
                f"masquage par la musique : aucun.\n")
    n = int(d[1:3]); nom = "".join(x.capitalize() for x in d.split("_")[1:])
    ex = run([PY, f"{J}/kit_agence/export_jordan.py", V, f"renders/{d}_v2.mp4", f"ScaleLabs_Pub{n}_{nom}_{'V3' if n <= 14 else 'V2'}",
              "--only", "LeMonde", "--nom-seul"], heavy=True)[1]
    print("   " + "\n   ".join(l for l in ex.splitlines() if "LUFS" in l or "vus" in l or "REFUS" in l or "ERREUR" in l)
          + f"\n   -> exportée ({time.time() - t0:.0f} s)", flush=True)
    return True


if __name__ == "__main__":
    for d in sys.argv[1:]:
        d = d.rstrip("/").split("/")[-1]
        try: une(d)
        except SystemExit as e: print(f"!! {e}", flush=True)
