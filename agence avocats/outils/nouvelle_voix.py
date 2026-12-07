"""Refait la voix d'une pub déjà montée avec la chaîne de agence avocats/voix_chaine.txt (2026-11-05), sans toucher au montage :
   sauvegarde (build/voice_avant_chaine_ref.wav, build/voice.reprises_avant_chaine_ref.txt) -> kit/bake_voice.py -> plan.py (mix)
   -> lint -> coupes_animations -> reprises_fines sur la nouvelle voix -> alertes comparées aux anciennes (déjà écoutées).
   Aucune alerte nouvelle : la relecture est notée (build/relecture.txt) et la pub est prête pour `chaine.py fabriquer`.
   Une alerte nouvelle : elle est listée, la pub n'est PAS notée (écoute isolée d'abord).
   usage (racine) : work/.venv/bin/python "agence avocats/outils/nouvelle_voix.py" s09_… s10_… …"""
import os, re, shutil, subprocess, sys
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


def run(cmd, **kw):
    r = subprocess.run(cmd, env=ENV, capture_output=True, text=True, **kw)
    if r.returncode: raise SystemExit(f"ÉCHEC : {' '.join(cmd)}\n{(r.stdout + r.stderr)[-800:]}")
    return r.stdout + r.stderr


for d in sys.argv[1:]:
    V = f"{J}/videos/{d}"; A = f"{V}/assets"
    if not os.path.exists(f"{V}/build/voice_avant_chaine_ref.wav"):
        shutil.copy2(f"{A}/voice.wav", f"{V}/build/voice_avant_chaine_ref.wav")
        shutil.copy2(f"{A}/voice.reprises.txt", f"{V}/build/voice.reprises_avant_chaine_ref.txt")
    dur = lambda p: float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
    run([PY, "kit/bake_voice.py", V])
    ecart = dur(f"{A}/voice.wav") - dur(f"{V}/build/voice_avant_chaine_ref.wav")
    p = run([PY, f"{V}/plan.py"])
    att = [l for l in p.splitlines() if "ATTENTION" in l or "modifiés" in l]
    lint = run(["npx", "--yes", "hyperframes@0.6.81", "lint"], cwd=V)
    ca = run([PY, f"{J}/outils/coupes_animations.py", V]).strip().splitlines()[-1]
    run([PY, "kit/reprises_fines.py", f"{A}/voice.wav"])
    avant, apres = alertes(f"{V}/build/voice.reprises_avant_chaine_ref.txt"), alertes(f"{A}/voice.reprises.txt")
    neuves = [(t, x) for t, x in apres if not any(abs(t - t2) < .4 and x == x2 for t2, x2 in avant)]
    ok = "0 errors, 0 warnings" in lint and " 0 coupe" in ca and abs(ecart) < .05
    print(f"{d} : durée {ecart:+.3f} s, lint {'OK' if '0 errors, 0 warnings' in lint else 'À VOIR'}, {ca.split(' : ')[-1]}, "
          f"alertes {len(avant)} -> {len(apres)}" + "".join(f"\n   {l.strip()}" for l in att), flush=True)
    for t, x in neuves: print(f"   NOUVELLE alerte {t:.2f} s : {x}", flush=True)
    if ok and not neuves:
        with open(f"{V}/build/relecture.txt", "a") as f:
            f.write(f"\n2026-11-05 : nouvelle chaîne de voix (agence avocats/voix_chaine.txt), montage inchangé ; reprises_fines relancé : "
                    f"{len(apres)} alerte(s), toutes déjà écoutées et écartées avant (reprises_verifiees.json).\n")
        print(f"   -> prête (relecture notée)", flush=True)
    else:
        print(f"   -> À VÉRIFIER avant le rendu", flush=True)
