#!/usr/bin/env python3
"""Contrôle des FINS DE MOTS coupées, des débuts entamés et des blancs, à chaque coupe de la voix montée — TOUS LES PROJETS.
   Pourquoi (2026-10-21, webserve, retour de l'utilisateur : « souvent tu coupes des fins de mots, on n'entend pas la fin des mots,
   tu les coupes à la moitié […] fais en sorte de ne pas refaire ce genre d'erreur ») : les bornes et le resserrage étaient réglés
   sur le rush BRUT, où la traîne d'un mot (finale douce, nasale, « s », « t » relâché) est noyée dans le bruit de fond ; une fois
   la voix débruitée, chaque fin coupée s'entend.
   Méthode : à CHAQUE coupe, extrait du rush débruité (DeepFilterNet, comme kit/bake_voice.py) ; silence = sous voix − 40 dB.
     FIN   : il faut au moins 50 ms de silence entre la fin du mot et la coupe -> sinon `--allonger` jusqu'à fin + 50 ms ;
     DÉBUT : au moins 30 ms de silence avant l'attaque -> sinon `--avancer` jusqu'à attaque − 50 ms ;
     sans jamais déborder sur le morceau voisin quand il vient du même rush (resserrage : on rejoint au plus le voisin) ;
     BLANC : plus de 0,5 s de silence (rush débruité) autour d'une coupe -> 0,17 s gardé de chaque côté (`--retirer`).
   Cas ambigus (« !! », un mot enchaîne sans silence) : à trancher à l'oreille (webserve/kit_ws/ecoute.py sur le rush, avec et sans le
   bout litigieux), puis noter la coupe gardée dans <vidéo>/coupes_verifiees.json (repérée par l'instant du rush : survit aux retouches).
   RESSAUT : bout de face caméra < 1,3 s entre deux coupes dont l'une ne retire qu'une pause -> recoller (kit_ws/recoller.py).
   Code retour 1 s'il reste un défaut : les fabrications s'arrêtent (webserve/kit_ws/fabriquer*.sh).
   PAUSE AU MILIEU D'UN MOT (« les im… prévus » dit en écrivant, v07 2026-10-21) : le silence ne prouve pas la fin du mot ; toute coupe
   où la parole reprend (ou s'arrête) à moins de 0,25 s dans une partie retirée est vérifiée par transcription avec / sans (--ecoute).
   GARDE-FOU (2026-11-07, Signé pub 16 : « entre-|prise » livré DEUX fois, l'alerte avait été tue par un verdict à la main) : chaque
   coupe passe aussi par kit/garde_coupes.py — COUPE DANS LE SON (bord gardé > voix − 30 dB) et BOUT DE MOT RETIRÉ (parole reprise
   < 0,30 s après la coupe, transcrite seule / en contexte) = lignes « BLOQUANT », qu'AUCUN verdict de coupes_verifiees.json ne lève
   (seul "valide_par": "utilisateur", jamais écrit par Claude) -> code 2. L'ancienne « écoute auto » (même mot au bord avec et sans
   le bout voisin -> verdict écrit tout seul) est RETIRÉE : Whisper recolle un mot coupé, elle validait des coupes fausses.
   usage (racine) : python3 kit/fins_de_mots.py <dossier vidéo> [--appliquer] [--ecoute]   (--ecoute : sans effet depuis le 07/11)
       --appliquer : corrige par passes (webserve/kit_ws/retoucher.py puis kit/bake_voice.py) jusqu'à ce que tout soit propre"""
import json, os, subprocess, sys, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = sys.argv[1].rstrip("/"); APPLY = "--appliquer" in sys.argv
SR = 16000; ST = 0.01; QUIET = 40.0; FIN_MARGE = 0.05; DEB_MARGE = 0.03
DF = f"{ROOT}/work/outils/deepfilter/deep-filter"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import garde_coupes as G


def load(path, sr=SR):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-map", "0:a:0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                                        capture_output=True).stdout, np.float32)


def levels(x):
    w = int(SR * ST); n = len(x) // w
    return 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)


_cache = {}
def rush_levels(src, a, d=2.4):
    """niveaux 10 ms du rush débruité sur [a, a+d] (même traitement que la voix montée)"""
    a = round(max(0.0, a), 2)
    if (src, a) in _cache: return _cache[(src, a)]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-map", "0:a:0", "-ac", "1", "-ar", "48000",
                        "-af", "volume=-3dB", "-c:a", "pcm_s16le", f"{tmp}/w.wav"], check=True)
        if os.path.exists(DF): subprocess.run([DF, "-D", "-o", f"{tmp}/o", f"{tmp}/w.wav"], capture_output=True)
        W = levels(load(f"{tmp}/o/w.wav" if os.path.exists(f"{tmp}/o/w.wav") else f"{tmp}/w.wav"))
    _cache[(src, a)] = (a, W); return a, W


def fin_ext(W, q, i0):
    """rallonge nécessaire après une coupe de FIN : (secondes, genre). Seul cas corrigé seul : la traîne DÉCROÎT jusqu'au silence
       -> rallonge jusqu'au silence + 50 ms. Si le son REMONTE après la coupe (consonne finale relâchée « équip-e » OU mot suivant,
       ex. « répartition » suivi d'une reprise), on ne devine pas : genre « creux » -> à écouter (v07, 2026-10-21 : une règle
       « remontée courte = consonne » aurait ajouté un mot)."""
    if q[max(0, i0 - 1):i0 + 2].all():                                   # silence à la coupe : marge depuis la fin du mot
        pl = next((i for i in range(i0 - 1, max(0, i0 - 100), -1) if not q[i]), None)
        gap = (i0 - (pl + 1)) * ST if pl is not None else 1.0
        return (FIN_MARGE - gap if gap < FIN_MARGE - 0.005 else 0.0), "FIN au ras"
    m, im, i = W[i0], i0, i0
    while i < min(len(W) - 6, i0 + 70):
        i += 1
        if q[i:i + 6].all(): return (i - i0) * ST + FIN_MARGE, "FIN coupée"
        if W[i] < m: m, im = W[i], i
        elif W[i] > m + 8: return (im - i0) * ST, "creux"
    return None, ""


def deb_adv(W, q, i0):
    """avancée nécessaire pour une coupe de DÉBUT : on recule jusqu'au silence (attaque douce, « s » de « c'est ») sans entrer dans le
       mot d'avant (remontée de 10 dB en reculant = fin d'un autre mot -> « creux »)."""
    if q[max(0, i0 - 2):i0 + 1].all():
        pn = next((i for i in range(i0 + 1, min(len(W), i0 + 100)) if not q[i]), None)
        gap = (pn - i0) * ST if pn is not None else 1.0
        return (0.05 - gap if gap < DEB_MARGE - 0.005 else 0.0), "DÉBUT au ras"
    m, i = W[i0], i0
    while i > max(6, i0 - 70):
        i -= 1
        if q[i - 6:i].all(): return (i0 - i) * ST + 0.05, "DÉBUT entamé"
        if W[i] < m: m = W[i]
        elif W[i] > m + 10: return 0.0, "creux"
    return None, ""


def src_of(e, s):
    p = s.get("src", e.get("source"))
    return p if os.path.exists(p) else os.path.join(os.environ.get("KIT_RUSH", ""), os.path.basename(p))


VERIF = json.load(open(f"{V}/coupes_verifiees.json")) if os.path.exists(f"{V}/coupes_verifiees.json") else []
def verifiee(src, side, t):
    """coupe déjà tranchée à l'oreille (<vidéo>/coupes_verifiees.json : [{"rush": "0050", "cote": "DÉBUT", "t": 308.237, "note": "…"}])"""
    return next((v for v in VERIF if v["rush"] in os.path.basename(src) and v["cote"] == side and abs(v["t"] - t) < 0.04), None)


def prouvee(src, side, t):
    """coupe PROUVÉE (valide_par utilisateur / claude_preuves) : --appliquer ne la déplace JAMAIS (11/11, v20 : la fin prouvée après le « l »
       de « école » (7,793) a été rallongée seule jusqu'au silence suivant (8,227), avec le faux départ « là où y a… » ; puis ramenée par
       erreur dans l'occlusion du « k » — « on n'entend pas le mot école »)"""
    v = verifiee(src, side, t)
    return bool(v) and v.get("valide_par") in ("utilisateur", "claude_preuves")


def check():
    e = json.load(open(f"{V}/edl.json")); fps = e.get("fps", 30); S = e["segments"]
    B = [0.0]
    for s in S: B.append(B[-1] + s["frames"] / fps)
    L = levels(load(f"{V}/assets/voice.wav")); REF = np.percentile(L[L > np.percentile(L, 30)], 90)
    out = []                                   # (boundary k, kind, op, montage time, amount, message)
    for k in range(1, len(B) - 1):
        b = B[k]; p, n = S[k - 1], S[k]
        same = src_of(e, p) == src_of(e, n); trail = lead = None
        # --- FIN du morceau p
        if not p.get("reel"):
            t_cut = p["in"] + p["frames"] / fps; a, W = rush_levels(src_of(e, p), t_cut - 1.2)
            q = W < np.percentile(W, 95) - QUIET; i0 = min(int(round((t_cut - a) / ST)), len(W) - 1)
            ext, kind = fin_ext(W, q, i0)
            if kind == "FIN au ras":                                         # silence en fin de morceau (pour les blancs)
                pl = next((i for i in range(i0 - 1, max(0, i0 - 150), -1) if not q[i]), None); trail = (i0 - (pl + 1)) * ST if pl is not None else 1.5
                # la parole REPREND très vite après la coupe, dans une partie retirée (pas dans le morceau suivant) : pause AU MILIEU d'un mot ? (v07, 2026-10-21 :
                # « les im… prévus » dit en écrivant, coupe dans l'arrêt de 0,18 s du « p » -> « les im- » ; le silence ne prouve rien)
                # parole qui reprend juste après la coupe (mot coupé par une pause ?) : kit/garde_coupes.py, règle B (bloquant)
            if ext is None:
                out.append((k, "!!", None, b, 0, f"  !! FIN à {b:7.2f} : coupe en pleine parole (pas de creux) — à redécouper à la main"))
            elif kind == "creux" and not (W[i0 + int(round(ext / ST))] - np.percentile(W, 95) <= -38 and ext <= 0.04) and not verifiee(src_of(e, p), "FIN", t_cut):
                out.append((k, "!!", None, b, 0, f"  !! FIN à {b:7.2f} : un autre mot suit sans silence ; meilleur creux {ext:+.2f} s ({W[i0 + int(round(ext / ST))] - np.percentile(W, 95):.0f} dB) — à écouter"))
            elif kind != "creux" and ext > 0.015 and prouvee(src_of(e, p), "FIN", t_cut):
                print(f"  (prouvée) FIN à {b:7.2f} : {ext:.2f} s d'allongement proposé, NON appliqué (coupes_verifiees.json)")
            elif kind != "creux" and ext > 0.015:
                if same and n["in"] > t_cut - 0.001: ext = min(ext, n["in"] - t_cut)      # ne pas reprendre le début du voisin
                if ext > 0.015:
                    out.append((k, "FIN", "--allonger", b, round(ext, 3), f"  {kind} à {b:7.2f} : {ext:.2f} s à rendre (--allonger)"))
        # --- DÉBUT du morceau n
        if not n.get("reel"):
            t_cut = n["in"]; a, W = rush_levels(src_of(e, n), t_cut - 1.2)
            q = W < np.percentile(W, 95) - QUIET; i0 = min(int(round((t_cut - a) / ST)), len(W) - 1)
            adv, kind = deb_adv(W, q, i0)
            if kind == "DÉBUT au ras":                                       # silence en début de morceau (pour les blancs)
                pn = next((i for i in range(i0 + 1, min(len(W), i0 + 150)) if not q[i]), None); lead = (pn - i0) * ST if pn is not None else 1.5
                # parole qui s'arrête juste avant la coupe (début de mot laissé ?) : kit/garde_coupes.py, règle B (bloquant)
            if adv is None:
                out.append((k, "!!", None, b, 0, f"  !! DÉBUT à {b:7.2f} : coupe en pleine parole — à redécouper à la main"))
            elif kind == "creux" and W[i0] - np.percentile(W, 95) > -38 and not verifiee(src_of(e, n), "DÉBUT", t_cut):
                out.append((k, "!!", None, b, 0, f"  !! DÉBUT à {b:7.2f} : un mot précède sans silence (coupe à {W[i0] - np.percentile(W, 95):.0f} dB) — à écouter"))
            elif kind != "creux" and adv > 0.015 and prouvee(src_of(e, n), "DÉBUT", t_cut):
                print(f"  (prouvée) DÉBUT à {b:7.2f} : {adv:.2f} s d'avancée proposée, NON appliquée (coupes_verifiees.json)")
            elif kind != "creux" and adv > 0.015:
                p_end = p["in"] + p["frames"] / fps
                if same and p_end < t_cut + 0.001: adv = min(adv, t_cut - p_end)       # au plus, on rejoint le morceau d'avant
                if adv > 0.015:
                    out.append((k, "DÉBUT", "--avancer", b, round(adv, 3), f"  {kind} à {b:7.2f} : {adv:.2f} s à rendre (--avancer)"))
        # --- BLANC : silence (mesuré sur le rush débruité) de part et d'autre de la coupe ; on en garde 0,17 s de chaque côté, et seulement
        #     là où la fin et le début sont propres (sinon, au tour suivant)
        if trail is not None and lead is not None and trail + lead > 0.5 and not any(o[0] == k for o in out):
            r_p, r_n = max(0.0, trail - 0.17), max(0.0, lead - 0.17)
            if r_p + r_n > 0.05:
                out.append((k, "BLANC", "--retirer", b - r_p, round(b + r_n, 3), f"  blanc de {trail + lead:.2f} s à {b:7.2f} -> ramené à {trail + lead - r_p - r_n:.2f} s (--retirer)"))
    # --- RESSAUT (2026-10-22, « un ressaut à 38 secondes ») : bout de face caméra < 1,3 s entre deux coupes, non couvert par un plan de
    #     coupe, dont une coupe ne retire qu'une pause (< 0,5 s) -> l'image saute deux fois de suite : recoller (webserve/kit_ws/recoller.py)
    shots = e.get("shots", [])
    for k in range(1, len(S) - 1):
        s0 = S[k]; d = s0["frames"] / fps
        if d >= 1.3 or s0.get("reel"): continue
        f0, f1 = round(B[k] * fps), round(B[k + 1] * fps)
        cov = sum(max(0, min(f1, sh["f"][1]) - max(f0, sh["f"][0])) for sh in shots if sh.get("type") != "cam") / max(1, f1 - f0)
        if cov >= 0.8: continue
        for kk, a_, b_ in ((k, S[k - 1], s0), (k + 1, s0, S[k + 1])):
            g = b_["in"] - (a_["in"] + a_["frames"] / fps)
            if src_of(e, a_) == src_of(e, b_) and -0.02 < g < 0.5:
                out.append((kk, "!!", None, B[kk], 0, f"  !! RESSAUT à {B[kk]:7.2f} : bout de {d:.2f} s entre deux coupes, cette coupe ne retire que {g:.2f} s de pause"
                                                       f" -> work/.venv/bin/python webserve/kit_ws/recoller.py {V} {B[kk]:.2f}"))
                break
    # --- bords de la vidéo : début du 1er morceau, fin du dernier
    for side, seg, b in (("DÉBUT", S[0], 0.0), ("FIN", S[-1], B[-1])):
        if seg.get("reel"): continue
        t_cut = seg["in"] if side == "DÉBUT" else seg["in"] + seg["frames"] / fps
        a, W = rush_levels(src_of(e, seg), t_cut - 1.2); q = W < np.percentile(W, 95) - QUIET; i0 = min(int(round((t_cut - a) / ST)), len(W) - 1)
        amount, kind = (deb_adv if side == "DÉBUT" else fin_ext)(W, q, i0)
        if amount is None or (kind == "creux" and not verifiee(src_of(e, seg), side, t_cut)):
            out.append((-1 if side == "DÉBUT" else len(B), "!!", None, b, 0, f"  !! {side} de la vidéo ({t_cut:.2f} s du rush) : coupe dans la parole — à écouter"))
        elif kind != "creux" and amount > 0.015 and prouvee(src_of(e, seg), side, t_cut):
            print(f"  (prouvée) {side} de la vidéo : {amount:.2f} s proposé, NON appliqué (coupes_verifiees.json)")
        elif kind != "creux" and amount > 0.015:
            op = "--avancer" if side == "DÉBUT" else "--allonger"
            out.append((-1 if side == "DÉBUT" else len(B), side, op, b, round(amount, 3), f"  {kind} ({side.lower()} de la vidéo) : {amount:.2f} s à rendre ({op})"))
    # --- GARDE-FOU (kit/garde_coupes.py) : coupe dans le son / bout de mot retiré -> BLOQUANT, aucun verdict ne le lève
    for tm, cote, src, tr, m in G.montage(V):
        out.append((-2, "BLOQUANT", None, tm, 0, f"  BLOQUANT {cote} à {tm:7.2f} ({os.path.basename(src)} à {tr:.3f} s) : {m}"))
    return B, REF, out


def ecoute_auto(out):
    """--ecoute : pour chaque coupe « parole voisine retirée », Whisper (sans consigne) transcrit le rush SANS puis AVEC le bout voisin ;
       si le mot au bord de la coupe est le même -> coupe bonne, notée dans coupes_verifiees.json ; sinon le mot est coupé (« les
       infos » sans / « les imprévus » avec) -> reste à corriger. Renvoie les signalements restants."""
    import difflib, re, unicodedata, mlx_whisper
    norm = lambda t: [unicodedata.normalize("NFD", w).encode("ascii", "ignore").decode() for w in re.findall(r"[\w']+", t.lower())]
    def tr(src, a, b):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, a):.3f}", "-to", f"{b:.3f}", "-i", src, "-map", "0:a:0", "-ac", "1", "-ar", "16000",
                            "-af", "adelay=300,apad=pad_dur=0.6", f"{tmp}/x.wav"], check=True)
            return mlx_whisper.transcribe(f"{tmp}/x.wav", path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                                          condition_on_previous_text=False, temperature=0.0)["text"].strip()
    reste, ajout = [], []
    for o in out:
        if len(o) < 7: reste.append(o); continue
        side, src, t, gap = o[6]
        if side == "FIN": court, long_ = tr(src, t - 1.8, t), tr(src, t - 1.8, t + gap + 0.6)
        else: court, long_ = tr(src, t, t + 1.8), tr(src, t - gap - 0.6, t + 1.8)
        c, l = norm(court), norm(long_)
        ok = False
        if c:
            idx = len(c) - 1 if side == "FIN" else 0
            ok = any(blk.a <= idx < blk.a + blk.size for blk in difflib.SequenceMatcher(None, c, l, autojunk=False).get_matching_blocks())
        if ok:
            ajout.append({"rush": os.path.basename(src).split("_")[-2] if "_D" in src else os.path.basename(src), "cote": side, "t": round(t, 3),
                          "note": f"écoute auto : « {court} » / avec le bout voisin « {long_} »"})
        else:
            reste.append((o[0], "!!", None, o[3], 0, o[5] + f"\n       sans : « {court} »\n       avec : « {long_} »"))
    if ajout:
        json.dump(VERIF + ajout, open(f"{V}/coupes_verifiees.json", "w"), ensure_ascii=False, indent=1); VERIF.extend(ajout)
        print(f"  écoute auto : {len(ajout)} coupe(s) bonne(s) (mot identique avec et sans le bout voisin), notées dans coupes_verifiees.json")
    return reste


passe = 0
while True:
    B, REF, out = check(); passe += 1
    # (--ecoute : écoute auto retirée le 07/11, voir l'en-tête ; la règle B de kit/garde_coupes.py la remplace)
    print(f"== {V} (passe {passe}) : {len(B) - 2} coupes, voix à {REF:.0f} dB")
    print("\n".join(o[5] for o in out) if out else "  propre : aucune fin coupée, aucun début entamé, aucun blanc")
    todo = [o for o in out if o[2]]
    if not APPLY or not todo or passe >= 5: break
    # une seule retouche par raccord et par passe (les instants bougent après chaque retouche) : FIN, puis DÉBUT, puis BLANC
    pick = {}
    for o in todo:
        if o[0] not in pick or ["FIN", "DÉBUT", "BLANC"].index(o[1]) < ["FIN", "DÉBUT", "BLANC"].index(pick[o[0]][1]): pick[o[0]] = o
    args = []
    for o in pick.values(): args += [o[2], f"{o[3]:.4f}", f"{o[4]:.3f}"]
    subprocess.run([sys.executable, f"{ROOT}/webserve/kit_ws/retoucher.py", V] + args, check=True, capture_output=True)
    subprocess.run([sys.executable, f"{ROOT}/kit/bake_voice.py", V], check=True, capture_output=True)
    print(f"  -> {len(pick)} retouche(s) appliquée(s), nouvelle passe")
if any(o[1] == "BLOQUANT" for o in out):
    print("  => coupe(s) BLOQUANTE(S) : ne pas rendre ; déplacer la coupe au vrai silence ou prendre l'autre prise (aucun verdict ne les lève)")
    sys.exit(2)
sys.exit(1 if out else 0)
