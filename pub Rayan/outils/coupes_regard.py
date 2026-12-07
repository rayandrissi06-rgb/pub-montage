#!/usr/bin/env python3
"""COUPES AU REGARD ET AU VRAI BOUT DU MOT (20/11, Signé pubs 18-23). Retour de l'utilisateur sur les v3 : « le flou c'est nul […] juste
   faut ajuster au niveau des cuts. Quand il est vraiment en train de parler en même temps, tant pis. Mais des fois il est pas en train
   de parler […] je pense que tu prends l'écho, la reverb de la pièce, comme s'il était encore en train de parler, alors qu'il a fini ;
   tu pourrais couper un petit peu avant. Le coupe pas non plus au milieu de son mot. »
   Constat : le resserrage (tighten / serrer_blancs) mesurait la voix BRUTE : dans le bureau (et la villa) l'écho reste au-dessus de
   voix − 30 dB pendant 0,2-0,3 s après chaque phrase -> coupe 0,3 s après le mot, pendant qu'il regarde déjà ses notes.
   Ici, la parole est mesurée sur la voix montée DÉBRUITÉE (DeepFilterNet, comme kit/fins_de_mots.py et kit/garde_coupes.py : l'écho y
   tombe sous −40 dB en 30-60 ms) ; silence = sous voix − 40 dB (voix = P95 local ±1,2 s). Chaque blanc entre deux élans de parole
   (respirations, claquements : élans faibles sans mot -> comptés dans le blanc) est ramené à :
       FIN   : 50 ms de silence gardés après le mot (règle fins_de_mots), l'écho s'éteint en fondu de 35 ms (bake_voice « fondu_fin ») ;
       DÉBUT : 70 ms gardés avant l'attaque (≥ 30 ms de la règle).
   - blanc à un raccord : toujours ramené ainsi (la fenêtre retirée contient le raccord : jamais de bout de silence isolé) ;
   - blanc DANS une prise : retiré s'il dépasse 0,25 s, ou 0,18 s avec un regard hors caméra dedans — jamais si un mot de Whisper
     l'enjambe (pause au milieu d'un mot : « im… prévus »), jamais s'il laisse un bout < 1,3 s entre deux coupes (règle RESSAUT) ;
   - début de la pub : 70 ms avant la 1re attaque ; fin : rien (fin_tenue / fin au regard, à part).
   Regard : work/outils/regard (MediaPipe) sur la bande caméra à 30 i/s (<pub>/regard30.json) ; hors caméra = regard habituel de la pub
   + 0,08 (droite / gauche) ou + 0,15 (bas, yeux ouverts) — seuils stricts « aux bords » de regards_detail.py.
   Le rapport dit, pour chaque blanc, les images hors caméra retirées / restantes, puis ce qui reste PENDANT la parole (laissé).
   ATTENTION (20/11) : kit/fins_de_mots.py --appliquer prend la tenue finale (surtout après un saut) pour un « blanc » et la ramène à
   ~0,2 s (pubs 18, 20 : fin coupée net sur le mot) -> après lui, `pub Rayan/outils/fin_mot.py <pub>` : tenue < 0,35 s = la rendre
   (segment de fin du même rush sur les images où il regarde l'objectif), puis fin_mot.py --appliquer (fin du dernier mot = musique).
   usage (racine) : work/.venv/bin/python "pub Rayan/outils/coupes_regard.py" <pub> [--appliquer]
   --appliquer : edl.json + words.json retouchés (aucun mot retiré, sauvegarde build/avant_coupes_regard_<n>/) ; ensuite bake_voice,
                 fins_de_mots (vérification), garde_coupes, plans.py, bake_video, plan.py…"""
import json, os, shutil, statistics, subprocess, sys
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A = sys.argv[1].rstrip("/"); APP = "--appliquer" in sys.argv
FPS = 30; SR = 16000; ST = 0.01
GARDE_FIN, GARDE_DEB = 0.05, 0.07
SEUIL_PRISE, SEUIL_PRISE_REGARD, RESSAUT = 0.25, 0.18, 1.3
DF = f"{ROOT}/work/outils/deepfilter/deep-filter"

# --- voix montée débruitée (cache build/voice_df.wav, refait si voice_raw.wav a changé) ---
raw = f"{A}/build/voice_raw.wav"; dfw = f"{A}/build/voice_df.wav"; sig = f"{A}/build/voice_df.sig"
s_raw = f"{os.path.getsize(raw)}:{os.path.getmtime(raw):.0f}"
if not (os.path.exists(dfw) and os.path.exists(sig) and open(sig).read() == s_raw):
    tmp = f"{A}/build/df_tmp"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-ac", "1", "-ar", "48000", "-af", "volume=-3dB", "-c:a", "pcm_s16le", f"{tmp}/v.wav"], check=True)
    subprocess.run([DF, "-D", "-o", f"{tmp}/o", f"{tmp}/v.wav"], capture_output=True, check=True)
    shutil.move(f"{tmp}/o/v.wav", dfw); shutil.rmtree(tmp); open(sig, "w").write(s_raw)
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", dfw, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
w = int(SR * ST); n = len(x) // w
L = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
# voix = P95 sur ±1,2 s (comme fins_de_mots / garde_coupes), plancher : P95 global − 12 (un passage tout bas ne fait pas « tout voix »)
g95 = np.percentile(L, 95)
REF = np.array([max(np.percentile(L[max(0, i - 120):i + 120], 95), g95 - 12) for i in range(n)])
sil = L < REF - 40

e = json.load(open(f"{A}/edl.json")); WJ = json.load(open(f"{A}/words.json")); W = WJ["words"] if isinstance(WJ, dict) else WJ
B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
DUR = B[-1] / FPS

# --- regard image par image ---
R = json.load(open(f"{A}/regard30.json")); ok = [r for r in R if "droite" in r]
med = {k: statistics.median(r[k] for r in ok) for k in ("droite", "gauche", "bas")}
SD, SG, SB = med["droite"] + 0.08, med["gauche"] + 0.08, med["bas"] + 0.15
hors = np.zeros(int(DUR * FPS) + 2, bool)
for r in R:
    k = int(round(r["t"] * FPS))
    if "droite" in r and k < len(hors) and (r["droite"] >= SD or r["gauche"] >= SG or (r["bas"] >= SB and r["blink"] < 0.45)): hors[k] = True
def n_hors(t0, t1): return int(hors[max(0, int(np.ceil(t0 * FPS - 1e-6))):max(0, int(np.floor(t1 * FPS - 1e-6)) + 1)].sum())

# --- élans de parole (respirations / claquements sans mot = blanc) ---
runs = []; i = 0
while i < n:
    if not sil[i]:
        j = i
        while j < n and not sil[j]: j += 1
        runs.append([i, j]); i = j
    else: i += 1
# un trou de moins de 60 ms entre deux élans : même élan (occlusion d'une consonne)
m = []
for r in runs:
    if m and (r[0] - m[-1][1]) * ST < 0.06: m[-1][1] = r[1]
    else: m.append(r)
def a_un_mot(a, b): return any(a * ST - 0.02 <= (o["s"] + o["e"]) / 2 <= b * ST + 0.02 for o in W)
parole = [r for r in m if (L[r[0]:r[1]] - REF[r[0]:r[1]]).max() >= -25 or a_un_mot(*r)]

ops = []; lignes = []
coupes_exist = [b / FPS for b in B[1:-1]]
# début de la pub
if parole and parole[0][0] * ST - GARDE_DEB > 2 / FPS:
    r1 = int(np.floor((parole[0][0] * ST - GARDE_DEB) * FPS))
    if r1 >= 2: ops.append((0, r1, "début")); lignes.append(f"  début : retire 0.00-{r1 / FPS:.2f} ({n_hors(0, r1 / FPS)} img hors caméra)")
_der = [r for r in parole if r[0] * ST <= W[-1]["s"] + 0.3]
FM = _der[-1][1] * ST if _der else 1e9                  # vrai bout du dernier mot : ce qui suit relève de la FIN (plus bas)
for p, q in zip(parole, parole[1:]):
    g0, g1 = p[1] * ST, q[0] * ST                      # fin du mot (silence débruité), attaque suivante
    gap = g1 - g0
    if g0 >= FM - 0.01: break
    if gap < 0.12: continue
    dans = [b for b in B[1:-1] if g0 - 0.02 <= b / FPS <= g1 + 0.02]
    c1 = int(np.ceil((g0 + GARDE_FIN) * FPS - 1e-6)); c2 = int(np.floor((g1 - GARDE_DEB) * FPS + 1e-6))
    av = " ".join([o["w"] for o in W if o["e"] <= g0 + 0.25][-2:]); ap = " ".join([o["w"] for o in W if o["s"] >= g1 - 0.25][:2])
    hh = n_hors(g0, g1)
    if dans:
        if len(dans) > 1: lignes.append(f"  {g0:6.2f}-{g1:6.2f} plusieurs raccords dans le blanc, laissé"); continue
        b = dans[0]; r0, r1 = min(c1, b), max(c2, b)
        if r1 - r0 < 1: continue
        ops.append((r0, r1, "raccord"))
        lignes.append(f"  {g0:6.2f}-{g1:6.2f} RACCORD blanc {gap:.2f} s, {hh} img hors caméra -> retire {r0 / FPS:.2f}-{r1 / FPS:.2f} "
                      f"({(r1 - r0) / FPS:.2f} s), restent {n_hors(g0, r0 / FPS) + n_hors(r1 / FPS, g1)} img hors cam  « {av} | {ap} »")
        continue
    # dans une prise
    if gap < SEUIL_PRISE and not (gap >= SEUIL_PRISE_REGARD and hh): continue
    if any(o["s"] < g0 - 0.05 and o["e"] > g1 + 0.05 for o in W):
        lignes.append(f"  {g0:6.2f}-{g1:6.2f} prise : un mot enjambe la pause (« … »), laissé"); continue
    if c2 - c1 < 2: continue
    lignes.append(f"  {g0:6.2f}-{g1:6.2f} prise   blanc {gap:.2f} s, {hh} img hors caméra -> retire {c1 / FPS:.2f}-{c2 / FPS:.2f} "
                  f"({(c2 - c1) / FPS:.2f} s), restent {n_hors(g0, c1 / FPS) + n_hors(c2 / FPS, g1)} img hors cam  « {av} | {ap} »")
    ops.append((c1, c2, "prise"))

# --- FIN : tenue après le dernier mot (règle « écran de fin tenu ~1,1 s ») seulement sur des images où il regarde l'objectif ---
# vrai bout du dernier mot = fin du dernier élan qui commence avant le dernier mot de Whisper (+0,3 s) ; un bruit plus loin (début de
# mot, claquement fort : pub 20, 50 ms avant la fin) borne la tenue. Si le regard part juste après le mot et revient : saut (coupe)
# jusqu'au retour ; sinon la tenue s'arrête au premier regard parti. Tenue gardée : 0,35 à 1,05 s après le bout du mot.
TENUE_MAX, TENUE_MIN = 1.05, 0.35
fin_info = None
derniers = [r for r in parole if r[0] * ST <= W[-1]["s"] + 0.3]
if derniers:
    fm = derniers[-1][1] * ST
    apres = [r for r in parole if r[0] * ST > fm + 0.05]
    lim = min(B[-1], int(np.floor((apres[0][0] * ST - 0.06) * FPS)) if apres else B[-1])
    c0 = int(np.ceil((fm + GARDE_FIN) * FPS - 1e-6))
    mauv = [bool(hors[k]) and (bool(hors[k - 1]) or bool(hors[min(k + 1, len(hors) - 1)])) for k in range(len(hors))]   # image isolée : ignorée
    runs_ok = []; k = c0
    while k < lim:
        if not mauv[k]:
            j = k
            while j < lim and not mauv[j]: j += 1
            runs_ok.append((k, j)); k = j
        else: k += 1
    choix = None
    if runs_ok and runs_ok[0][0] == c0 and (runs_ok[0][1] - c0) / FPS + GARDE_FIN >= TENUE_MIN: choix = runs_ok[0]
    else:
        bons = [r for r in runs_ok if (r[1] - r[0]) / FPS >= 0.4]
        choix = bons[0] if bons else (max(runs_ok, key=lambda r: r[1] - r[0]) if runs_ok else None)
    if choix:
        saut = choix[0] > c0
        tenue = GARDE_FIN + (choix[1] - choix[0]) / FPS
        fin_k = min(choix[1], choix[0] + int(round((TENUE_MAX - GARDE_FIN) * FPS)))
        fin_k = max(fin_k, min(lim, choix[0] + int(round((TENUE_MIN - GARDE_FIN) * FPS))))
        if saut and choix[0] - c0 >= 1: ops.append((c0, choix[0], "fin"))
        if B[-1] - fin_k >= 1: ops.append((fin_k, B[-1], "fin"))
        fin_info = (fm, 0.0); fin_c0 = c0                 # décalage calculé APRÈS la règle ressaut (20/11 : sinon dernier mot daté 0,5 s trop tôt)
        lignes.append(f"  FIN : bout du mot {fm:.2f}, vidéo {B[-1] / FPS:.2f} ; regard bon {[(round(a / FPS, 2), round(b / FPS, 2)) for a, b in runs_ok]}"
                      f" -> {'saut ' + f'{c0 / FPS:.2f}-{choix[0] / FPS:.2f}, ' if saut else ''}tenue jusqu'à {fin_k / FPS:.2f} "
                      f"({GARDE_FIN + (fin_k - choix[0]) / FPS:.2f} s d'image après le mot)")

# règle RESSAUT : pas de bout < 1,3 s entre deux coupes quand une coupe ne retire qu'une pause dans une prise (on retire la moins utile)
chg = True
while chg:
    chg = False
    pts = sorted([(b, "raccord") for b in B[1:-1]] + [(o[0], o[2]) for o in ops if o[2] == "prise"] + [(o[1], o[2]) for o in ops if o[2] == "prise"])
    for o in sorted([o for o in ops if o[2] == "prise"], key=lambda o: n_hors(o[0] / FPS, o[1] / FPS)):
        prev = max([p for p, _ in pts if p <= o[0] - 1] + [0]); nxt = min([p for p, _ in pts if p >= o[1] + 1] + [B[-1]])
        # longueur montée des bouts voisins (retraits déjà comptés grossièrement : on mesure sur le montage actuel)
        if (o[0] - prev) / FPS < RESSAUT or (nxt - o[1]) / FPS < RESSAUT:
            ops.remove(o); lignes.append(f"  {o[0] / FPS:6.2f} prise : laissé (bout < {RESSAUT} s, règle ressaut)"); chg = True; break

if fin_info: fin_info = (fin_info[0], sum(o[1] - o[0] for o in ops if o[2] != "fin" and o[1] <= fin_c0) / FPS)
print(f"== {A} : voix montée {DUR:.2f} s ; regard habituel droite {med['droite']:.2f} gauche {med['gauche']:.2f} bas {med['bas']:.2f}")
for l in lignes: print(l)
tot = sum(o[1] - o[0] for o in ops) / FPS
# ce qui reste hors caméra PENDANT la parole (laissé, consigne : « quand il parle en même temps, tant pis »)
garde = np.ones(len(hors), bool)
for r0, r1, _ in ops: garde[r0:r1] = False
reste = [k for k in range(len(hors)) if hors[k] and garde[k]]
print(f"-> {len(ops)} retrait(s), {tot:.2f} s retirées ; images hors caméra : {int(hors.sum())} avant, {len(reste)} gardées "
      f"(pendant la parole ou contre un mot)")

if APP and ops:
    k = 1
    while os.path.exists(f"{A}/build/avant_coupes_regard_{k}"): k += 1
    bk = f"{A}/build/avant_coupes_regard_{k}"; os.makedirs(bk)
    for f in ("edl.json", "words.json"): shutil.copy(f"{A}/{f}", bk)
    for r0, r1, _ in sorted(ops, reverse=True):                       # de la fin vers le début : les instants restent valables
        Bs = [0]
        for sg in e["segments"]: Bs.append(Bs[-1] + sg["frames"])
        segs = []
        for sg, b0, b1 in zip(e["segments"], Bs, Bs[1:]):
            if b1 <= r0 or b0 >= r1: segs.append(sg); continue
            if b0 < r0: segs.append(dict(sg, frames=r0 - b0, fondu_fin=max(sg.get("fondu_fin", 0.012), 0.035)))
            if b1 > r1: segs.append(dict(sg, id=sg["id"] + "'", **{"in": round(sg["in"] + (r1 - b0) / FPS, 4)}, frames=b1 - r1))
        e["segments"] = segs
        t0, t1 = r0 / FPS, r1 / FPS; d = t1 - t0
        for o in W:
            s_, e_ = o["s"], o["e"]
            o["s"] = round(s_ - d if s_ >= t1 else (t0 if s_ > t0 else s_), 3)
            o["e"] = round(e_ - d if e_ >= t1 else (t0 if e_ > t0 else e_), 3)
            if o["e"] < o["s"] + 0.04: o["e"] = round(o["s"] + 0.04, 3)
        e.setdefault("coupes_regard", []).append([round(t0, 3), round(t1, 3)])
    if fin_info:                                   # fin du dernier mot = vrai bout (Whisper l'étire jusqu'à 0,9 s dans la tenue)
        nf = round(fin_info[0] - fin_info[1] + 0.03, 3)
        W[-1]["e"] = min(W[-1]["e"], max(nf, W[-1]["s"] + 0.1))
        e["fin_voix"] = W[-1]["e"]
    json.dump(e, open(f"{A}/edl.json", "w"), ensure_ascii=False, indent=1)
    json.dump(WJ, open(f"{A}/words.json", "w"), ensure_ascii=False, indent=1)
    print(f"  appliqué : {len(ops)} retrait(s), {len(e['segments'])} morceaux, {len(W)} mots (aucun retiré) ; sauvegarde {bk}")
