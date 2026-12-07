#!/usr/bin/env python3
"""GARDE-FOU DES COUPES — TOUS LES PROJETS, AVANT TOUT RENDU (2026-11-07).
   Pourquoi : Signé pub 16, « faire grandir votre entre- | il vous manque » livré DEUX fois. kit/fins_de_mots.py avait bien signalé la
   coupe, mais un verdict écrit à la main dans coupes_verifiees.json l'a fait taire (j'avais pris le « pr » pour le « z » final et le
   « i » pour le mot « il »). Et Whisper sur le bout gardé entend « entreprise » : il COMPLÈTE un mot coupé, il ne prouve rien.
   Consigne de l'utilisateur : « fais en sorte de ne plus jamais faire ce genre d'erreur pour aucun des projets ».
   Deux règles MESURÉES qu'AUCUN verdict ne lève :
     A. COUPE DANS LE SON — rush DÉBRUITÉ (DeepFilterNet, comme la voix montée), au temps EXACT (un .m4a de téléphone est décodé en
        entier : « -ss » y tombe ~40 ms plus tard) : les 20 ms RETIRÉES contre la coupe doivent être à voix − 30 dB ou moins (règle
        « coupes au vrai silence ») ; si le son continue à travers la coupe et que c'est de la parole (voisée, sifflante ou forte), un
        mot est tranché. Un claquement de bouche isolé par un silence, une respiration coupée en deux ne comptent pas.
     B. BOUT DE MOT RETIRÉ — si la parole reprend moins de 0,30 s après une FIN (s'arrête moins de 0,30 s avant un DÉBUT) dans une partie
        RETIRÉE, on regarde ce premier élan retiré : simple souffle (ni voisé ni sifflante, faible ou détaché) -> rien à craindre ; sinon
        le gardé, le retiré et les deux ensemble sont transcrits SÉPARÉMENT. Les DEUX mots du bord doivent se retrouver côte à côte dans
        le contexte (ou le retiré est une reprise du gardé) ; un bout de mot (« -prise » transcrit seul « prise ») y disparaît, recollé
        au mot voisin -> mot coupé. Rien d'entendu (ou « Merci. », hallucination de Whisper) sur un son voisé -> indécis -> bloquant.
   Seule exception : une entrée de <vidéo>/coupes_verifiees.json avec "valide_par": "utilisateur" (l'utilisateur a écouté LUI-MÊME la
   vidéo et dit que ce raccord est bon). Claude n'écrit JAMAIS ce champ de lui-même. Depuis le 09/11 (l'utilisateur : « t'as pas besoin
   de moi ») : "valide_par": "claude_preuves" + "preuve" (≥ 40 caractères : mesures syllabe par syllabe, deux fenêtres, logique du texte).
   Résultats de B gardés dans <vidéo>/build/garde_coupes.json (rush, côté, instant) : pas de Whisper à chaque passe.
   usage (racine) :
     work/.venv/bin/python kit/garde_coupes.py <dossier vidéo> […]                     montages edl.json (Signé, webserve, avocats, Mathis, Jordan)
     work/.venv/bin/python kit/garde_coupes.py --morceaux <rush> <dossier pub> […]     voix montées par morceaux (build/voix_segments.json, kit_diag/voix.py)
     work/.venv/bin/python kit/garde_coupes.py --auto <dossier>                          choisit seul (appelé par TOUS les exports : export refusé si code ≠ 0)
   code 2 s'il reste une coupe BLOQUANTE (on ne rend pas), 0 sinon. kit/fins_de_mots.py l'appelle aussi (lignes « BLOQUANT »).
   Remède : déplacer la coupe au vrai silence (fin du mot entier), ou prendre l'autre prise ; jamais un verdict."""
import difflib, json, os, re, subprocess, sys, tempfile, unicodedata
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DF = f"{ROOT}/work/outils/deepfilter/deep-filter"; SR = 16000; ST = 0.01
SON_DB, VOIX_DB, SIL_DB, REPRISE = 30.0, 25.0, 40.0, 0.30
LANGUE = os.environ.get("KIT_LANGUE", "fr")
VERSION = 7          # logique de décision (cache build/garde_coupes.json : une entrée d'une autre version est recalculée)

_debut, _entier = {}, {}
def debut_audio(src):
    """instant du 1er échantillon audio (ffprobe start_time). ≠ 0 sur les .m4a enregistrés au téléphone (0,044 s) : là, « -ss t -i »
       tombe ~40 ms plus tard que la seconde t du fichier décodé en entier (mesuré le 07/11 sur bt_voix.m4a : +35 à +42 ms)."""
    if src not in _debut:
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=start_time", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout.strip()
        try: _debut[src] = float(r)
        except ValueError: _debut[src] = 0.0
    return _debut[src]


_niv = {}
SEEK_ENTREE = False      # voix montée par l'ANCIEN voix.py (« -ss a -i » : ~40 ms plus tard sur un .m4a) : mesurer pareil
def niveaux(src, a, d):
    """rush débruité sur [a, a+d] -> (début réel, échantillons 16 kHz, niveaux 10 ms en dB). Temps EXACT = celui du fichier décodé en
       entier, comme kit/bake_voice.py (atrim) et kit_diag/voix.py (découpe dans le décodage entier depuis le 07/11)."""
    if not os.path.exists(src): raise FileNotFoundError(src)
    a = round(max(0.0, a), 2); k = (src, a, round(d, 2), SEEK_ENTREE)
    if k in _niv: return _niv[k]
    with tempfile.TemporaryDirectory() as tmp:
        if SEEK_ENTREE or abs(debut_audio(src)) < 1e-4:   # rush vidéo DJI, .wav : « -ss » d'entrée exact (vérifié : 0,0 ms) et rapide
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-map", "0:a:0", "-ac", "1", "-ar", "48000",
                            "-af", "volume=-3dB", "-c:a", "pcm_s16le", f"{tmp}/w.wav"], check=True)
        else:                                       # .m4a (voix off) : découpe dans le décodage entier
            if src not in _entier:
                _entier[src] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-map", "0:a:0", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                                                            capture_output=True).stdout, np.float32)
            seg = _entier[src][int(a * 48000):int((a + d) * 48000)]
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-af", "volume=-3dB",
                            "-c:a", "pcm_s16le", f"{tmp}/w.wav"], input=seg.tobytes(), check=True)
        if os.path.exists(DF): subprocess.run([DF, "-D", "-o", f"{tmp}/o", f"{tmp}/w.wav"], capture_output=True)
        f = f"{tmp}/o/w.wav" if os.path.exists(f"{tmp}/o/w.wav") else f"{tmp}/w.wav"
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                         capture_output=True).stdout, np.float32)
    w = int(SR * ST); n = len(x) // w
    W = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    _niv[k] = (a, x, W); return _niv[k]


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", t)


def transcrire(src, a, b, mots=False):
    import mlx_whisper
    with tempfile.TemporaryDirectory() as tmp:
        if SEEK_ENTREE or abs(debut_audio(src)) < 1e-4:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a):.3f}", "-to", f"{b:.3f}", "-i", src, "-map", "0:a:0", "-ac", "1",
                            "-ar", "16000", "-af", "adelay=300,apad=pad_dur=0.6", f"{tmp}/x.wav"], check=True)
        else:                                       # .m4a découpé au temps exact : même découpe que la mesure
            niveaux(src, a, 0.1)
            seg = _entier[src][int(max(0, a) * 48000):int(b * 48000)]
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "1", "-i", "-", "-ar", "16000",
                            "-af", "adelay=300,apad=pad_dur=0.6", f"{tmp}/x.wav"], input=seg.tobytes(), check=True)
        r = mlx_whisper.transcribe(f"{tmp}/x.wav", path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language=LANGUE,
                                   condition_on_previous_text=False, temperature=0.0, word_timestamps=mots)
        if not mots: return r["text"].strip()
        a0 = max(0, a) - 0.3                                           # 0,3 s de silence ajoutés devant
        return r["text"].strip(), [(w["word"].strip(), a0 + w["start"], a0 + w["end"]) for sg in r["segments"] for w in sg.get("words", [])]


def nature(x, W, j0, j1, ref):
    """élan [j0, j1[ (images de 10 ms) : 'voix' (voisé : vibration 80-400 Hz) / 'sifflante' (s, ch, f : énergie > 4 kHz) / 'souffle'"""
    # 07/11 (calibrage BT) : une respiration (-24 / -26 dB sous la voix) passait pour « voix » avec un seuil de 0,45 ; une voyelle
    # est forte (≤ 22 dB sous la voix) et nettement périodique (> 0,6)
    w = int(SR * ST); voise = sifl = 0
    for j in range(max(0, j0), min(len(W), j1)):
        if W[j] < ref - 25: continue
        seg = x[max(0, (j - 1) * w):(j + 2) * w]
        if len(seg) < 3 * w: continue
        seg = seg - seg.mean()
        lo, hi = int(SR / 400), int(SR / 80)              # périodicité NORMALISÉE sur la partie commune (les voix graves ne sont plus sous-estimées)
        per = max(float(np.dot(seg[:-L], seg[L:]) / (np.sqrt(np.dot(seg[:-L], seg[:-L]) * np.dot(seg[L:], seg[L:])) + 1e-12)) for L in range(lo, hi))
        if per > 0.6 and W[j] > ref - 22: voise += 1
        S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; fr = np.fft.rfftfreq(len(seg), 1 / SR)
        if 10 * np.log10(S[fr > 4000].sum() / (S[(fr > 100) & (fr < 4000)].sum() + 1e-12) + 1e-12) > 8: sifl += 1
    return "voix" if voise >= 3 else "sifflante" if sifl >= 3 else "souffle"


HALLU = ("merci", "merci beaucoup", "merci a tous", "sous titrage", "sous titres", "amara", "abonnez vous", "musique")
def feq(a, b): return len(a) > 1 and len(b) > 1 and difflib.SequenceMatcher(None, a, b).ratio() >= 0.8
def pres(w, c, lo, hi):
    """le mot w est-il dans c[lo:hi] (orthographe proche, ou deux mots collés : « plutôt » = « plus tôt ») ?"""
    for j in range(max(0, lo), min(len(c), hi)):
        if feq(w, c[j]) or (j + 1 < len(c) and feq(w, c[j] + c[j + 1])) or (j > 0 and feq(w, c[j - 1] + c[j])): return True
    return False


def decide(cote, k, r, c):
    """k = gardé (seul), r = élan retiré (seul), c = les deux ensemble (contexte) -> 'ok' / 'coupé' / 'indécis'.
       FIN : le 1er mot du retiré doit se retrouver dans le contexte juste après le dernier mot gardé (mot suivant), ou être une REPRISE
       (déjà dans la fin du gardé). Un bout de mot (« prise » après « entreprise ») n'est ni l'un ni l'autre. DÉBUT : symétrique."""
    # Les DEUX mots du bord doivent exister en contexte : Whisper « complète » le côté qui finit en bout de mot (FIN : le gardé
    # « entre- » -> « entreprise » ; DÉBUT : le retiré), jamais l'autre (« prise » transcrit seul n'existe pas dans « …entreprise, il… »).
    if " ".join(r) in HALLU: r = []
    if not r or not k: return "indécis"
    # REPRISE écartée (calibrage Voltancre 07/11) : le retiré répète le début du gardé (DÉBUT : « Contrat de maintenance et devi… » puis
    # « contrat de maintenance et devis rapide ») ou la fin du gardé (FIN) : c'est une prise, pas un bout de mot
    n_ = min(len(r), len(k), 8)
    if n_ >= 2:
        ka, rb_ = (k[:n_ + 2], r[-n_:]) if cote == "DÉBUT" else (k[-n_ - 2:], r[:n_])
        egaux = sum(any(feq(w, y) or w == y for y in ka) for w in rb_)
        if egaux >= max(2, 0.5 * len(rb_)): return "ok"
    if cote == "FIN":
        # FIN : le côté gardé, Whisper le complète (« entre- » -> « entreprise ») ; l'indice décisif est le 1er mot RETIRÉ. On se cale sur
        # le dernier mot gardé reconnu en contexte (seul, « des charges » a pu devenir « d'échange » : calibrage BT 07/11)
        jk = None
        for back in range(min(4, len(k))):
            w0 = k[-1 - back]
            if len(w0) < 2: continue
            js = [j for j in range(len(c)) if feq(w0, c[j])]
            if js: jk = min(js, key=lambda j: abs(j - (len(k) - 1 - back))) + back; break
        if jk is None: return "indécis"
        w = r[0]
        if any(feq(w, y) for y in k[-6:]): return "ok"                                    # reprise de la fin du gardé
        return "ok" if pres(w, c, jk + 1, jk + 4) or (len(r) > 1 and pres(r[0] + r[1], c, jk + 1, jk + 4)) else "coupé"
    # DÉBUT : c'est le 1er mot GARDÉ qui trahit un bout de mot (« prise » n'existe pas en contexte) : strict. Cherché dans tout le
    # contexte (une reprise retirée y est souvent fondue : « Sur un site pro » dit deux fois, écrit une fois), au plus près de sa place
    m = len(c) - len(k)
    js = [j for j in range(len(c)) if feq(k[0], c[j]) or (j + 1 < len(c) and feq(k[0], c[j] + c[j + 1]))]
    if not js: return "coupé"                                                             # le 1er mot gardé n'existe pas en contexte
    jk = min(js, key=lambda j: abs(j - m))
    w = r[-1]
    if any(feq(w, y) for y in k[:6]): return "ok"                                         # le gardé reprend ce qui est retiré
    return "ok" if pres(w, c, jk - 3, jk) or (len(r) > 1 and pres(r[-2] + r[-1], c, jk - 3, jk)) else "coupé"


def elan(W, j, sens, ref):
    """premier élan de parole depuis j (vers l'avant : jusqu'au prochain silence ≥ 80 ms ; vers l'arrière : depuis le précédent), ≤ 1,5 s"""
    q = W < ref - SIL_DB; k = j
    if sens > 0:
        while k < len(W) and not q[k:k + 8].all() and (k - j) * ST < 1.5: k += 1
        return j, max(k, j + 1)
    while k > 0 and not q[max(0, k - 8):k].all() and (j - k) * ST < 1.5: k -= 1
    return min(k, j - 1), j


def bout_de_mot(src, cote, t, gap, cache, lim):
    """lim = (lo, hi) : la partie RETIRÉE du rush autour de la coupe (bornée par les morceaux voisins gardés du même rush) ; l'élan
       étudié n'en sort jamais (calibrage BT 07/11 : il remontait jusque dans le morceau gardé d'avant)"""
    key = f"{os.path.basename(src)}|{cote}|{t:.3f}"
    if key in cache and cache[key].get("v") == VERSION: return cache[key]
    a, x, W = niveaux(src, t - 2.0, 4.4); ref = np.percentile(W, 95); i0 = int(round((t - a) / ST))
    if cote == "FIN":
        j0, j1 = elan(W, i0 + int(round(gap / ST)), +1, ref); j1 = min(j1, max(j0 + 1, int((lim[1] - a) / ST)))
    else:
        j0, j1 = elan(W, i0 - int(round(gap / ST)), -1, ref); j0 = max(j0, min(j1 - 1, int(np.ceil((lim[0] - a) / ST))))
    ra, rb = a + j0 * ST - 0.03, a + j1 * ST + 0.03
    nat = nature(x, W, j0, j1, ref); crete = float(W[j0:j1].max() - ref)
    res = {"v": VERSION, "seek": SEEK_ENTREE, "nature": nat, "crete_db": round(crete, 1), "ecart": round(gap, 3), "elan": [round(ra, 3), round(rb, 3)]}
    # bruit sans voix (ni voisé ni sifflante) : souffle FAIBLE (≥ 15 dB sous la voix), ou bruit DÉTACHÉ de la coupe (≥ 0,10 s : clap,
    # claquement de bouche avant le 1er mot — Whisper y invente « Non, non. »). Un éclat de consonne (« t » relâché après son
    # occlusion) est plus fort ET colle à la coupe : il passe par la transcription.
    if nat == "souffle" and (crete < -15 or gap >= 0.10):
        res["verdict"] = "ok"
    else:
        if cote == "FIN": K, R, (C, MC) = transcrire(src, t - 1.6, t), transcrire(src, ra, rb), transcrire(src, t - 1.6, rb + 0.6, mots=True)
        else: K, R, (C, MC) = transcrire(src, t, t + 1.6), transcrire(src, ra, rb), transcrire(src, ra - 0.6, t + 1.6, mots=True)
        # MOT À CHEVAL (07/11, cas fabriqué « -prise » : Whisper a sauté le bout gardé ET complété le bout retiré) : dans la transcription
        # CONTINUE, la coupe tombe-t-elle au cœur d'un mot (à plus de 0,10 s de ses deux bords) alors que la pause autour est courte
        # (< 0,15 s, comme dans un mot) ? -> coupé, quoi que disent les transcriptions séparées
        voixW = W > ref - VOIX_DB
        if cote == "FIN":
            jg = next((y for y in range(i0 - 1, max(-1, i0 - 150), -1) if voixW[y]), None); pause = (t + gap) - (a + (jg + 1) * ST) if jg is not None else 9
        else:
            jg = next((y for y in range(i0, min(len(W), i0 + 150)) if voixW[y]), None); pause = (a + jg * ST) - (t - gap) if jg is not None else 9
        # pause < 0,15 s : occlusion d'une consonne (p, t, k) DANS un mot ; au-delà, Whisper fait commencer le mot suivant pendant la pause
        # (« Cliquez », « Voltancre » : 0,20-0,28 s) -> le test des transcriptions séparées suffit (« im… prévus »)
        cheval = [w for w, ws, we in MC if ws + 0.10 < t < we - 0.10] if pause < 0.15 else []
        res["pause"] = round(pause, 3)
        if cheval: res.update(garde=K, retire_seul=R, contexte=C, verdict="coupé", cheval=cheval[0]); cache[key] = res; return res
        v = decide(cote, norm(K), norm(R), norm(C))
        if v != "ok":                                                 # seconde chance : Whisper saute parfois un mot en contexte (« Particuliers »)
            if cote == "FIN": R2, C2 = transcrire(src, ra, rb + 1.0), transcrire(src, t - 1.6, rb + 1.6)
            else: R2, C2 = transcrire(src, ra - 1.0, rb), transcrire(src, ra - 1.6, t + 1.6)
            if decide(cote, norm(K), norm(R2), norm(C2)) == "ok": v = "ok"; C = C + " | 2e : " + C2
        # « indécis » = Whisper entend mal un des bouts (« des heures » -> « C'est ça ») : si le mot gardé et ce qui est retiré sont
        # séparés par une VRAIE pause (≥ 0,35 s de silence), aucun mot n'est coupé en deux ; un « coupé » (preuve d'un bout de mot) bloque toujours
        if v == "indécis" and pause >= 0.35: v = "ok"; C = C + f" | pause de {pause:.2f} s"
        res.update(garde=K, retire_seul=R, contexte=C, verdict=v)
    cache[key] = res; return res


def controle(src, cote, t, lim, cache):
    """une coupe : FIN (on garde ce qui précède t) ou DÉBUT (on garde ce qui suit t). lim = (lo, hi) : partie RETIRÉE du rush autour
       de la coupe (FIN : [t, début du morceau suivant s'il est plus loin dans le même rush[ ; DÉBUT : ]fin du précédent, t])
       -> None si la coupe est bonne, sinon le motif (BLOQUANT)"""
    if not os.path.exists(src): return f"RUSH INTROUVABLE ({src}) : coupe impossible à contrôler"
    a, x, W = niveaux(src, t - 1.2, 2.4); ref = np.percentile(W, 95); i0 = min(int(round((t - a) / ST)), len(W) - 1)
    # 14/11 (avocats pub 12, fin de la voix 0,8 s après « trimestre », micro brut à -83 dB) : fenêtre presque entièrement à ZÉRO
    # numérique après débruitage -> P95 = plancher numérique (-171 dB) et le silence (-180) passait pour « du son à -8 dB de la voix ».
    # Seul ce cas dégénéré est corrigé (référence = crête de la fenêtre - 20 dB) : une vraie voix ne tombe jamais sous -110 dB.
    # 18/11 (Signé pub 21, fin tenue 1,1 s après « agence. ») : fenêtre ±1,2 s ENTIÈREMENT à zéro numérique après débruitage (maximum
    # compris, -180 dB) -> la référence « crête - 20 » valait -200 et le silence passait pour « du son à +20 dB de la voix ». Aucun mot ne
    # peut être tranché dans une fenêtre sans aucun signal : la coupe est bonne (une fenêtre qui contient de la voix n'est pas concernée).
    if float(W.max()) < -110: return None
    if ref < -110: ref = float(W.max()) - 20
    # ce qu'on RETIRE juste contre la coupe (20 ms après une FIN, avant un DÉBUT) : du son là = un mot tranché (l'attaque GARDÉE au
    # début d'un morceau, elle, est normale)
    # Calibrage BT (07/11) : un claquement de bouche isolé par un silence, une respiration coupée en deux ne sont pas des mots ; un mot
    # tranché = son CONTINU à travers la coupe (côté gardé pas silencieux non plus) ET de la parole (voisée, sifflante, ou forte).
    bord = W[i0:i0 + 2] if cote == "FIN" else W[max(0, i0 - 2):i0]
    garde = W[max(0, i0 - 2):i0] if cote == "FIN" else W[i0:i0 + 2]
    # (07/11, calibrage Voltancre : une traîne faible côté gardé puis la phrase SUIVANTE qui attaque juste après la coupe n'est pas un mot
    #  tranché -> il faut de la parole des DEUX côtés ; l'attaque collée relève de la règle B)
    if len(bord) and len(garde) and bord.max() > ref - SON_DB and garde.max() > ref - SON_DB:
        nat = nature(x, W, i0 - 5, i0 + 5, ref); crete = float(W[max(0, i0 - 5):i0 + 5].max() - ref)
        if nat != "souffle" or crete > -15:
            return (f"COUPE DANS LE SON : le son continue à travers la coupe ({nat}, partie retirée à {bord.max() - ref:+.0f} dB de la voix ; "
                    f"il faut −30 ou moins) : un mot est tranché")
    voix = W > ref - VOIX_DB; n = int(REPRISE / ST)
    if cote == "FIN": j = next((y for y in range(i0, min(len(W), i0 + n)) if voix[y]), None); gap = None if j is None else (j - i0) * ST
    else: j = next((y for y in range(i0 - 1, max(-1, i0 - 1 - n), -1) if voix[y]), None); gap = None if j is None else (i0 - 1 - j) * ST
    if gap is None: return None
    if (cote == "FIN" and t + gap >= lim[1] - 0.02) or (cote == "DÉBUT" and t - gap <= lim[0] + 0.02): return None   # parole GARDÉE (morceau voisin)
    r = bout_de_mot(src, cote, t, gap, cache, lim)
    if r["verdict"] == "ok": return None
    sens = f"reprend {gap:.2f} s après" if cote == "FIN" else f"s'arrête {gap:.2f} s avant"
    if r.get("cheval"): return (f"BOUT DE MOT RETIRÉ (coupe au cœur du mot « {r['cheval']} », pause de {r.get('pause', 0):.2f} s) : dans le rush, la parole {sens} la coupe ; "
                                f"contexte : « {r.get('contexte', '')} »")
    return (f"BOUT DE MOT RETIRÉ ({r['verdict']}, {r['nature']}) : dans le rush, la parole {sens} la coupe ; retiré, seul : "
            f"« {r.get('retire_seul', '')} » / en contexte : « {r.get('contexte', '')} »")


def valide_utilisateur(V, src, cote, t):
    f = f"{V}/coupes_verifiees.json"
    if not os.path.exists(f): return False
    # 09/11 : l'utilisateur délègue (« t'as pas besoin de moi ») -> "claude_preuves" accepté, mais SEULEMENT avec une preuve mesurée
    # écrite (syllabes au profil du rush, voix livrée comparée au rush, deux fenêtres, logique du texte : methode-precision-raccords)
    ok = lambda v: v.get("valide_par") == "utilisateur" or (v.get("valide_par") == "claude_preuves" and len(str(v.get("preuve", ""))) >= 40)
    return any(ok(v) and str(v.get("rush")) in os.path.basename(src) and v.get("cote") == cote
               and abs(v.get("t", -9) - t) < 0.04 for v in json.load(open(f)))


def cache_de(V):
    os.makedirs(f"{V}/build", exist_ok=True); f = f"{V}/build/garde_coupes.json"
    return f, (json.load(open(f)) if os.path.exists(f) else {})


_trouve = {}
def src_of(e, s):
    """chemin du rush ; s'il a été déplacé, on le cherche par son nom dans le dossier du client (une fois par nom)"""
    p = s.get("src", e.get("source"))
    for c in (p, os.path.join(ROOT, p), os.path.join(os.environ.get("KIT_RUSH", ""), os.path.basename(p))):
        if c and os.path.exists(c): return c
    nom = os.path.basename(p)
    if nom not in _trouve:
        _trouve[nom] = p
        haut = os.path.join(ROOT, p.split("/")[0]) if not os.path.isabs(p) else ROOT
        for d, sous, fichiers in os.walk(haut if os.path.isdir(haut) else ROOT):
            sous[:] = [x for x in sous if x not in ("node_modules", ".venv", "build", "renders", "exports")]
            if nom in fichiers: _trouve[nom] = os.path.join(d, nom); break
    return _trouve[nom]


def montage(V):
    """montage edl.json -> liste de (instant du montage, côté, rush, instant du rush, motif)"""
    e = json.load(open(f"{V}/edl.json")); fps = e.get("fps", 30); S = e["segments"]; fc, cache = cache_de(V); out = []
    B = [0.0]
    for s in S: B.append(B[-1] + s["frames"] / fps)
    for k, s in enumerate(S):
        if s.get("reel"): continue
        src = src_of(e, s); a, b = s["in"], s["in"] + s["frames"] / fps
        n = S[k + 1] if k + 1 < len(S) else None; p = S[k - 1] if k else None
        n_same = n is not None and not n.get("reel") and src_of(e, n) == src
        p_same = p is not None and not p.get("reel") and src_of(e, p) == src
        # 18/11 (webinaire Signé) : fin de pub tenue en IMAGE FIGÉE avec le son coupé jusqu'au bout (edl["gains"] ≤ -40 dB jusqu'à la
        # fin du montage) — la voix livrée s'arrête au DÉBUT du silence, pas à la fin du morceau (qui peut tomber sur « C'est bon ? » de
        # l'équipe, inaudible). On contrôle donc la coupe là où la voix s'arrête vraiment (début de la rampe de 30 ms), mêmes règles.
        if n is None:
            mute = [g for g in e.get("gains", []) if g[2] <= -40 and g[1] >= B[-1] - 0.05 and B[k] < g[0] < B[k + 1]]
            if mute: b = round(a + (min(g[0] for g in mute) - 0.03 - B[k]), 3)
        if not (n_same and abs(n["in"] - b) < 0.02) and not valide_utilisateur(V, src, "FIN", b):
            m = controle(src, "FIN", b, (b, n["in"] if n_same and n["in"] > b else 1e9), cache)
            if m: out.append((B[k + 1], "FIN", src, b, m))
        if not (p_same and abs(p["in"] + p["frames"] / fps - a) < 0.02) and not valide_utilisateur(V, src, "DÉBUT", a):
            pe = p["in"] + p["frames"] / fps if p_same else None
            m = controle(src, "DÉBUT", a, (pe if pe is not None and pe < a else -1e9, a), cache)
            if m: out.append((B[k], "DÉBUT", src, a, m))
    json.dump(cache, open(fc, "w"), ensure_ascii=False, indent=1)
    return out


def morceaux(src, P):
    """voix montée par morceaux (build/voix_segments.json : « raw » = [a, b] dans le rush) -> même liste"""
    global SEEK_ENTREE
    VS = json.load(open(f"{P}/build/voix_segments.json")); S = VS["segments"]; fc, cache = cache_de(P); out = []; t0 = 0.0
    SEEK_ENTREE = VS.get("decoupe") != "exacte"          # voix montée avant le 07/11 : mesurée comme elle a été découpée
    if SEEK_ENTREE: cache = {k: v for k, v in cache.items() if v.get("seek") is True}
    else: cache = {k: v for k, v in cache.items() if not v.get("seek")}
    for k, s in enumerate(S):
        a, b = s["raw"]; na = S[k + 1]["raw"][0] if k + 1 < len(S) else None; pb = S[k - 1]["raw"][1] if k else None
        if not (na is not None and abs(na - b) < 0.06) and not valide_utilisateur(P, src, "FIN", b):
            m = controle(src, "FIN", b, (b, na if na is not None and na > b else 1e9), cache)
            if m: out.append((t0 + b - a, "FIN", src, b, m))
        if not (pb is not None and abs(a - pb) < 0.06) and not valide_utilisateur(P, src, "DÉBUT", a):
            m = controle(src, "DÉBUT", a, (pb if pb is not None and pb < a else -1e9, a), cache)
            if m: out.append((t0, "DÉBUT", src, a, m))
        t0 += b - a
    json.dump(cache, open(fc, "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]; total = 0
    if args and args[0] == "--auto":
        V = args[1].rstrip("/"); vj = f"{V}/voix.json"
        if os.path.exists(f"{V}/edl.json") and all("in" in s and "frames" in s for s in json.load(open(f"{V}/edl.json")).get("segments", [{}])):
            args = [V]
        elif os.path.exists(f"{V}/build/voix_segments.json") and os.path.exists(vj) and "src" in json.load(open(vj)):
            args = ["--morceaux", json.load(open(vj))["src"], V]
        else:
            print(f"== garde-fou des coupes {V} : pas de coupe dans un enregistrement à contrôler (ni edl.json, ni voix montée par morceaux)"); sys.exit(0)
    if args and args[0] == "--morceaux": jobs = [(P, lambda P=P: morceaux(args[1], P)) for P in args[2:]]
    else: jobs = [(V.rstrip("/"), lambda V=V.rstrip("/"): montage(V)) for V in args]
    for V, f in jobs:
        out = f(); total += len(out)
        print(f"== garde-fou des coupes {V} : " + ("aucune coupe bloquante" if not out else f"{len(out)} coupe(s) BLOQUANTE(S) — on ne rend pas"))
        for tm, cote, src, tr, m in out:
            print(f"  BLOQUANT {cote:5s} à {tm:7.2f} s du montage ({os.path.basename(src)} à {tr:.3f} s) : {m}")
    sys.exit(2 if total else 0)
