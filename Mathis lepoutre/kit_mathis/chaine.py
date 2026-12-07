#!/usr/bin/env python3
"""Enchaîne les pubs de Mathis Lepoutre (moteur repris de l'agence avocats / Jordan), une étape lourde à la fois (machine de 16 Go) ;
   PRIORITAIRE : lancer via « Mathis lepoutre/outils/prioritaire.sh » (les étapes lourdes des autres projets attendent).
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/kit_mathis/chaine.py" preparer|fabriquer <dossier vidéo> […]
   preparer  : coupes (variante.py) -> voix -> mots (Whisper large-v3, chaque morceau seul) -> resserrage des blancs -> voix ->
               relecture fine des reprises (kit/reprises_fines.py). Écrit build/prep.txt (mots + alertes) : À RELIRE avant de fabriquer
               (alertes vérifiées en contexte -> build/relecture.txt ; mots mal entendus -> word_fixes.json + make_words --no-transcribe).
   fabriquer : plan.py -> image (bake.py) -> lint -> rendu (-w 2) -> export (refusé sans relecture.txt) -> planche du fichier exporté.
   Les dossiers vidéo sont « Mathis lepoutre/videos/pN_… » ; leur module et leur clé se lisent dans videos/variantes.txt."""
import json, os, subprocess, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = "Mathis lepoutre"; PY = "work/.venv/bin/python"
ENV = dict(os.environ, KIT_WORK=f"{J}/travail", KIT_RUSH=f"{J}/ressource", KIT_WHISPER="mlx-community/whisper-large-v3-mlx",
           KIT_VAD_DB="-29",                   # resserrage : mi-chemin fond (-70) / voix (-28) sous la crête (-19,4) du micro
           HF_HUB_OFFLINE="1", HYPERFRAMES_TELEMETRY_DISABLED="1")
VAR = {l.split()[2]: (l.split()[0], l.split()[1]) for l in open(f"{ROOT}/{J}/videos/variantes.txt") if l.strip()}
# export : un dossier par vidéo, fichiers Mathis_Pub<n>_<Accroche>_v1_<musique> ; versions musicales : celles du plan.py (les 4 sur
# la pub 1 pour choisir, une sur les autres ; on remonte la musique choisie ensuite sans refaire l'image)


def run(cmd, log=None, heavy=False, cwd=ROOT, attendre=False):
    lock = None
    if heavy:                                  # verrou entre MES chaînes (préparer / fabriquer en parallèle) ; les autres projets : le
        # gardien commun kit/priorites.py (rang 3 depuis le 04/11 ~05:00) met nos étapes lourdes en pause quand un projet au-dessus travaille
        import fcntl; lock = open(f"{ROOT}/{J}/travail/.etape_lourde.lock", "w"); fcntl.flock(lock, fcntl.LOCK_EX)
    if attendre:                               # rendu HyperFrames : le gardien ne le gèle jamais (Chrome ne survit pas à une pause) ->
        # il ne part que machine libre (attendre_machine ignore les processus en pause ; demandé par la session des avocats, 04/11)
        subprocess.run(["zsh", "client jordan webserve/outils/attendre_machine.sh"], cwd=ROOT, stdout=subprocess.DEVNULL)
    t = time.time(); r = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True)
    if lock: lock.close()
    out = "\n".join(l for l in (r.stdout + r.stderr).splitlines() if "WARN" not in l and "global" not in l and "Fetching" not in l)
    if log: open(log, "a").write(f"$ {' '.join(cmd)}  ({time.time() - t:.0f} s)\n{out}\n")
    if r.returncode: raise SystemExit(f"ÉCHEC ({r.returncode}) : {' '.join(cmd)}\n{out[-2000:]}")
    return out


def preparer(d):
    s, L = VAR[d]; V = f"{J}/videos/{d}"; log = f"{ROOT}/{V}/build/chaine.log"
    os.makedirs(f"{ROOT}/{V}/build", exist_ok=True); os.makedirs(f"{ROOT}/{V}/assets", exist_ok=True)
    e = f"{ROOT}/{V}/edl.json"
    if os.path.exists(e) and "timemap" in json.load(open(e)):
        print(d, ": déjà préparée (resserrée)"); return
    run([PY, f"{J}/kit_mathis/variante.py", V, f"{J}/videos/{s}_commun.py", L], log)
    run(["python3", "kit/bake_voice.py", V], log)
    out = run([PY, "kit/make_words.py", V], log, heavy=True)
    ed = json.load(open(e)); ed["shots"] = [{"f": [0, sum(x["frames"] for x in ed["segments"])], "type": "cam", "cam": 2, "zoom": 1.0}]
    json.dump(ed, open(e, "w"), ensure_ascii=False, indent=1)
    tig = run([PY, "kit/tighten.py", V], log) if True else ""
    # (pas de fin_respire.py : il prolongeait la voix jusqu'au souffle d'après « audit gratuit » ; l'écran de fin, image tenue 1,1 s
    #  sous la musique pleine — style_ref.QUEUE —, fait respirer la fin)
    run(["python3", "kit/bake_voice.py", V], log)
    rep = run([PY, "kit/reprises_fines.py", f"{V}/assets/voice.wav"], log, heavy=True)
    cc = run([PY, f"{J}/outils/controle_coupes.py", V], log)          # voix juste à côté d'une coupe = mot rogné / prise mal bornée
    W = json.load(open(f"{ROOT}/{V}/words.json"))
    import re as _re                          # mots « étirés » : Whisper efface une reprise et étire le mot d'avant (CEE 5, script 4)
    etir = []
    for i in range(len(W) - 1):
        span = W[i + 1]["s"] - W[i]["s"]; lim = 0.35 + 0.09 * len(_re.sub(r"\W", "", W[i]["w"])) + (0.35 if _re.search(r"[.?!,;:]$", W[i]["w"]) else 0)
        if span > max(lim, 0.85): etir.append(f'{W[i]["w"]}@{W[i]["s"]:.2f}->{W[i + 1]["w"]} ({span:.2f} s)')
    txt = (f"{d} (script {s}, accroche {L})\n{tig}\n\nCOUPES (voix juste à côté ; > voix-20 dB = à corriger) :\n{cc}\n\nMOTS ÉTIRÉS (reprise cachée ? écouter le profil + bouts isolés) : {' | '.join(etir) or 'aucun'}\n\nMOTS :\n" + " ".join(f"{i}:{w['w']}@{w['s']:.2f}" for i, w in enumerate(W))
           + "\n\n" + "\n".join(l for l in out.splitlines() if "ATTENTION" in l or "contrôle" in l)
           + "\n\nREPRISES :\n" + "\n".join(l for l in rep.splitlines() if ">>>" in l or "signalé" in l) + "\n")
    open(f"{ROOT}/{V}/build/prep.txt", "w").write(txt)
    print(f"{d} : préparée -> {V}/build/prep.txt", flush=True)


def fabriquer(d):
    s, L = VAR[d]; V = f"{J}/videos/{d}"; log = f"{ROOT}/{V}/build/chaine.log"
    if not os.path.exists(f"{ROOT}/{V}/build/relecture.txt"): raise SystemExit(f"{d} : relecture.txt absent (vérifier les alertes d'abord)")
    p = run([PY, f"{V}/plan.py"], log)
    att = [l for l in p.splitlines() if "ATTENTION" in l]
    if any("introuvable" in l or "visible avant" in l or "tl.call" in l for l in att): raise SystemExit(f"{d} : plan à corriger\n" + "\n".join(att))
    if "plans modifiés" in p or not os.path.exists(f"{ROOT}/{V}/assets/cam.mp4") or not os.path.exists(f"{ROOT}/{V}/assets/cam_flou.mp4"):   # image déjà fabriquée pour ces plans : on la garde
        run([PY, f"{J}/kit_mathis/bake.py", V], log, heavy=True)
    lint = run(["npx", "--yes", "hyperframes@0.6.81", "lint"], log, cwd=f"{ROOT}/{V}")
    if "0 errors, 0 warnings" not in lint: raise SystemExit(f"{d} : lint\n{lint[-800:]}")
    mixes = sorted(f for f in os.listdir(f"{ROOT}/{V}/assets") if f.startswith("mix_") and f != "mix.wav")
    import shutil; shutil.copyfile(f"{ROOT}/{V}/assets/{mixes[0]}", f"{ROOT}/{V}/assets/mix.wav")
    run(["npx", "--yes", "hyperframes@0.6.81", "render", ".", "-q", "high", "-f", "30", "-w", "2", "-o", f"renders/{d}_v1.mp4"], log,
        heavy=True, cwd=f"{ROOT}/{V}", attendre=True)
    nom = "".join(x.capitalize() for x in d.split("_")[1:])
    ex = run([PY, f"{J}/kit_mathis/export_jordan.py", V, f"renders/{d}_v1.mp4", f"Mathis_Pub{d[1]}_{nom}_v1"], log)
    print(f"{d} : livrée\n" + "\n".join(l for l in ex.splitlines() if "LUFS" in l or "vus" in l), flush=True)


if __name__ == "__main__":
    action, dirs = sys.argv[1], sys.argv[2:]
    if action == "file":                       # fabriquer chaque vidéo dès que sa relecture est validée (build/relecture.txt)
        for d in dirs:
            d = d.rstrip("/").split("/")[-1]
            while not os.path.exists(f"{ROOT}/{J}/videos/{d}/build/relecture.txt"): time.sleep(30)
            try: fabriquer(d)
            except SystemExit as e: print(f"!! {d} : {e}", flush=True)
        sys.exit(0)
    for d in dirs:
        try: (preparer if action == "preparer" else fabriquer)(d.rstrip("/").split("/")[-1])
        except SystemExit as e: print(f"!! {d} : {e}", flush=True)
