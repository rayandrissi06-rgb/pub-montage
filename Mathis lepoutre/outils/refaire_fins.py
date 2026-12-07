"""Refait la fin (écran de fin tenu, musique éteinte APRÈS le dernier mot) des pubs v2 déjà livrées, une étape lourde à la fois :
   plan.py (queue dans l'edl + nouveau mix) -> bake --only 999 (seule la queue et l'image floue sont refaites) -> chaine fabriquer.
   usage (racine) : work/.venv/bin/python "Mathis lepoutre/outils/refaire_fins.py" s09_… s10_… …"""
import fcntl, os, subprocess, sys
J = "Mathis lepoutre"; PY = "work/.venv/bin/python"
ENV = dict(os.environ, KIT_WORK=f"{J}/travail", KIT_RUSH=f"{J}/rush", HF_HUB_OFFLINE="1")
for d in sys.argv[1:]:
    V = f"{J}/videos/{d}"
    subprocess.run([PY, f"{V}/plan.py"], env=ENV, check=True, capture_output=True)
    with open(f"{J}/travail/.etape_lourde.lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        subprocess.run([PY, f"{J}/kit_mathis/bake.py", V, "--only", "999"], env=ENV, check=True, capture_output=True)
    r = subprocess.run([PY, f"{J}/kit_mathis/chaine.py", "fabriquer", d], env=ENV, capture_output=True, text=True)
    print(d, "\n".join(l for l in (r.stdout + r.stderr).splitlines() if "OK" in l or "ÉCHEC" in l or "ERREUR" in l or "sous-titres vus" in l), flush=True)
