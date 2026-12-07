#!/usr/bin/env python3
"""TGC passe APRÈS tout le monde (rang 6, 05/11 : « ne gêne pas Reis ni BT Services ») : attend qu'AUCUN autre projet n'ait d'étape
   lourde — en cours OU gelée par le gardien (un processus gelé garde sa mémoire : 16 Go) — ni de boucle d'attente
   (attendre_machine), 30 s de suite. Mêmes motifs que kit/priorites.py. Rend 0 quand la voie est libre, 1 après 3 h (on le dit).
   usage (racine) : work/.venv/bin/python "client Rayan/tgc renovation/outils/attendre_tour.py" """
import os, sys, time
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, f"{ROOT}/kit"); import priorites as G
moi, libre_depuis, debut, dernier = os.getpid(), None, time.time(), 0
os.system(f'"{ROOT}/work/.venv/bin/python" "{ROOT}/kit/priorites.py" --demon >/dev/null 2>&1')   # gardien (s'il ne tourne pas)
while True:
    procs = G.instantane(); G._cwd.clear(); occupe = []
    for pid, (pp, st, cmd, age) in procs.items():
        if pid in G.lignee(moi, procs): continue
        exe = cmd.split()[0].rsplit("/", 1)[-1] + cmd[len(cmd.split()[0]):]
        if G.ATTENTE.search(cmd) and not cmd.startswith("grep"):
            r = G.rang(pid, procs, sauter_soi=True)
            if r and r != 6: occupe.append((r, "attente", cmd[:90]))
            continue
        if G.IGNORE.search(exe) or not G.LOURD.search(cmd): continue
        r = G.rang(pid, procs)
        if r and r != 6: occupe.append((r, "gelé" if "T" in st else "en cours", cmd[:90]))
    t = time.time()
    if occupe: libre_depuis = None
    elif libre_depuis is None: libre_depuis = t
    if libre_depuis and t - libre_depuis >= 30: print(f"tour de TGC {time.strftime('%H:%M:%S')}"); sys.exit(0)
    if t - dernier >= 300 and occupe:
        dernier = t; print(f"{time.strftime('%H:%M:%S')} attend : " + " | ".join(f"rang {r} {e} {c}" for r, e, c in occupe[:3]), flush=True)
    if t - debut > 3 * 3600: print("⚠ 3 h d'attente : la machine n'est jamais libre, on ne lance rien"); sys.exit(1)
    time.sleep(5)
