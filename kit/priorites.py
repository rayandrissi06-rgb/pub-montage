#!/usr/bin/env python3
"""(14/11 : rang 0 = M.Y Rénovation « Client Mathis/Maykael » ; autres clients de Mathis = rang 5 ; sans consigne de l'utilisateur, c'est Claude qui fixe la priorité)
   Gardien de la machine (16 Go, une étape lourde à la fois) qui fait respecter l'ORDRE DE PRIORITÉ des projets (demandé le 2026-11-04 ; à 13:56 Diagonales passe devant) :
     1 Diagonales (« client Rayan/diag renov / »)   2 avocats (« agence avocats/ » ScaleLabs + « avocat / » SCH)
     3 Mathis Lepoutre   4 contenu organique (webserve, valeur tablette)   5 tous les autres clients
     6 TGC Rénovation (« client Rayan/tgc renovation/ », 05/11 : « tu n'es pas prioritaire, ne gêne pas Reis ni BT Services »)
   Tant qu'un projet a une étape lourde en cours ou attend la machine (attendre_machine.sh), les étapes lourdes des projets MOINS
   prioritaires sont mises en pause (SIGSTOP), puis relancées (SIGCONT) 20 s après la dernière activité au-dessus d'elles.
   Le projet d'un processus se lit dans sa ligne de commande, sinon dans celles de ses parents, sinon dans leur dossier courant.
   Un rendu HyperFrames déjà lancé n'est jamais gelé (Chrome ne survit pas à une pause : délais du protocole dépassés) : il finit.
   usage (racine) : work/.venv/bin/python kit/priorites.py [--demon]   (une seule instance ; journal work/priorites.log)
   arrêt : kill -TERM <pid> (relance tout ce qu'il a gelé) ; secours après un kill -9 : « Mathis lepoutre/outils/degeler.sh »."""
import fcntl, os, re, signal, subprocess, sys, time

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG = f"{ROOT}/work/priorites.log"
RANGS = [(0, r"Client Mathis/Maykael|pub Rayan/"),   # 14/11 : « là, c'est toi qui es en priorité » (M.Y) ; 18/11 : pubs webinaire Signé demandées « en premier »
         (1, r"diag renov"), (2, r"agence avocats|avocat /"), (3, r"Mathis lepoutre"),
         (4, r"webseve valeur tablette|(?<!jordan )webserve/"),
         (5, r"^(?!.*tgc renovation).*(?:client jordan webserve|gatrenov/|Zhamed rawy|pub Rayan/|client Rayan/|Client Mathis/(?!Maykael))"),
         (6, r"tgc renovation")]   # TGC Rénovation (05/11) : derrière tout le monde, ne gêne ni webserve ni BT Services
LOURD = re.compile(r"bake_(cam|band|tab|voice)|bake\.py|hyperframes(@[0-9.]+)? render|chrome-headless|image2pipe|mlx_whisper|whisper"
                   r"|transcri|reprises|make_words|mots\.py|ecoute|ffmpeg|demucs|deep-?filter|fins_de_mots|doublons|bouts\.py|spectre")
RENDU = re.compile(r"hyperframes(@[0-9.]+)? render")
IGNORE = re.compile(r"^(\S*/)?(zsh|bash|sh|grep|ps|lsof|awk|sleep|tail|cat|head)( |$)|attendre_machine|priorites\.py|Code Helper")
ATTENTE = re.compile(r"attendre_machine")
TENUE = 20   # s : un projet reste « actif » 20 s après sa dernière étape lourde (les étapes légères entre deux lourdes)
AGE = 4      # s : on ne gèle qu'un processus qui tourne depuis 4 s (pas les petites commandes de contrôle des autres sessions)


def journal(msg):
    line = f"{time.strftime('%d/%m %H:%M:%S')} {msg}"
    print(line, flush=True)
    with open(LOG, "a") as f: f.write(line + "\n")


def rang_texte(txt):
    # ressources COMMUNES (stock Mixkit, moteur kit_motion) : leur chemin ne dit pas le projet -> on les efface, le rang vient du
    # projet nommé ailleurs dans la commande ou du parent (05/11 : le ffmpeg d'un aperçu TGC qui lisait client Rayan/stock/ était
    # classé rang 5 -> le gardien gelait l'aperçu TGC derrière son propre décodage, blocage sans fin)
    txt = re.sub(r"client Rayan/(?:stock|kit_motion)/\S*", " ", txt)
    r = [n for n, motif in RANGS if re.search(motif, txt)]
    return min(r) if r else None


def instantane():
    out = subprocess.run(["ps", "-Ao", "pid=,ppid=,stat=,etime=,command="], capture_output=True, text=True).stdout
    procs = {}
    for l in out.splitlines():
        p = l.split(None, 4)
        if len(p) == 5: procs[int(p[0])] = (int(p[1]), p[2], p[4], secondes(p[3]))
    return procs


def secondes(etime):   # [[jj-]hh:]mm:ss
    j, _, hms = etime.rpartition("-"); t = 0
    for x in hms.split(":"): t = t * 60 + int(x)
    return t + int(j or 0) * 86400


_cwd = {}
def cwd(pid):
    if pid not in _cwd:
        o = subprocess.run(["lsof", "-a", "-p", str(pid), "-d", "cwd", "-Fn"], capture_output=True, text=True).stdout
        _cwd[pid] = next((l[1:] for l in o.splitlines() if l.startswith("n")), "")
    return _cwd[pid]


def lignee(pid, procs):
    chaine = []
    while pid in procs and pid > 1 and len(chaine) < 30:
        chaine.append(pid); pid = procs[pid][0]
    return chaine


def rang(pid, procs, sauter_soi=False):
    ch = lignee(pid, procs)[1 if sauter_soi else 0:]
    for p in ch:
        r = rang_texte(procs[p][2])
        if r: return r
    for p in ch:
        r = rang_texte(cwd(p) + "/")
        if r: return r
    return None


def main():
    os.makedirs(f"{ROOT}/work", exist_ok=True)
    verrou = open(f"{ROOT}/work/.priorites.lock", "w")
    try: fcntl.flock(verrou, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: print("gardien déjà en marche"); return
    gel = {}            # pid -> (rang, commande) : gelés par NOUS
    vu = {}             # rang -> dernière fois qu'il avait une étape lourde ou une attente

    def relancer(*_):
        for pid in list(gel):
            try: os.kill(pid, signal.SIGCONT); journal(f"▶ relancé {pid} (arrêt du gardien)")
            except ProcessLookupError: pass
        gel.clear()
        if _: sys.exit(0)
    for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP): signal.signal(s, relancer)
    journal(f"gardien en marche (pid {os.getpid()}) : 1 Diagonales > 2 avocats > 3 Mathis > 4 organique > 5 autres > 6 TGC")
    moi = os.getpid()
    try:
        while True:
            procs = instantane(); maintenant = time.time()
            _cwd.clear()
            lourds = []
            for pid, (pp, st, cmd, age) in procs.items():
                if pid == moi or pp == moi: continue
                exe = cmd.split()[0].rsplit("/", 1)[-1] + cmd[len(cmd.split()[0]):]
                if ATTENTE.search(cmd) and not cmd.startswith("grep"):
                    r = rang(pid, procs, sauter_soi=True)
                    if r: vu[r] = maintenant
                    continue
                if IGNORE.search(exe) or not LOURD.search(cmd): continue
                r = rang(pid, procs)
                if not r: continue
                lourds.append((pid, r, age, cmd))
                if "T" not in st: vu[r] = maintenant
            actifs = [r for r, t in vu.items() if maintenant - t <= TENUE]
            haut = min(actifs) if actifs else 99
            for pid, r, age, cmd in lourds:
                if r <= haut or age < AGE and pid not in gel: continue
                if any(RENDU.search(procs[p][2]) for p in lignee(pid, procs)): continue   # rendu en cours : il finit
                try:
                    os.kill(pid, signal.SIGSTOP)
                    if pid not in gel: journal(f"⏸ gelé {pid} (priorité {r}, derrière {haut}) {cmd[:140]}")
                    gel[pid] = (r, cmd)
                except ProcessLookupError: pass
            for pid, (r, cmd) in list(gel.items()):
                if pid not in procs: del gel[pid]; continue
                if r <= haut:
                    try: os.kill(pid, signal.SIGCONT); journal(f"▶ relancé {pid} (rang {r}) {cmd[:100]}")
                    except ProcessLookupError: pass
                    del gel[pid]
            time.sleep(3)
    finally:
        relancer()


def demon():
    if os.fork(): return
    os.setsid()
    if os.fork(): os._exit(0)
    fd = os.open(os.devnull, os.O_RDWR); os.dup2(fd, 0)
    out = os.open(f"{ROOT}/work/priorites.out", os.O_WRONLY | os.O_CREAT | os.O_APPEND); os.dup2(out, 1); os.dup2(out, 2)
    main(); os._exit(0)


if __name__ == "__main__":
    demon() if "--demon" in sys.argv else main()
