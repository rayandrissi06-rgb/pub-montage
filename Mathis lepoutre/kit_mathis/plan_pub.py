"""Plan commun d'une pub de l'agence d'avocats (repris de Jordan) : accroche + corps + appel final, cartes au-dessus de la tête.
   Chaque vidéo a un plan.py de 3 lignes qui appelle monter(VID, accroche_hl=…, corps_hl=…, cta=…, versions=…).
   - mots-clés désignés par leur TEXTE (cherché dans l'accroche ou dans le corps), pas par numéro : le corps est le même pour
     toutes les accroches d'un script, ses mots changent seulement de numéro ;
   - cta = les mots de l'appel en gros et en couleur (règle de Reis), ex. "réserve un appel" ;
   - réalisation à deux caméras (realisation.plans), sous-titres (compose_jordan), musique : entrée de la rythmique sur le début
     du corps, ≈ 12,5 dB sous la voix."""
import json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
J = os.path.join(ROOT, "Mathis lepoutre")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "kit"))
from realisation import plans, bornes
from compose_jordan import CompJ, word_text

norm = lambda w: re.sub(r"[^\wà-ÿ']", "", word_text(w).lower().replace("’", "'"))


def chercher(W, phrase, i0, i1, toutes=False, quiet=False):
    """indices des mots de `phrase` (suite de mots) dans W[i0:i1] (1re occurrence, ou toutes) ; mots entre crochets = seuls
       retenus, les autres servent de contexte : « une [boutique] » -> le mot « boutique » qui suit « une »"""
    toks = phrase.split(); garde = [t.startswith("[") and t.endswith("]") for t in toks]
    if not any(garde): garde = [True] * len(toks)
    seq = [norm(t.strip("[]")) for t in toks]; out = []
    for i in range(i0, i1 - len(seq) + 1):
        if all(norm(W[i + k]["w"]) == seq[k] for k in range(len(seq))):
            out += [i + k for k in range(len(seq)) if garde[k]]
            if not toutes: break
    if not out and not quiet: print(f"  ATTENTION mot-clé introuvable : « {phrase} »")
    return out


def monter(vid_file, accroche_hl=(), corps_hl=(), cta="", versions=None, appel=None, sfx_transition=True, corrections=None, cartes=None):
    """corrections = {"Sans doute,": "Son doute,"} : texte AFFICHÉ corrigé (même nombre de mots ; « à_succès » affiche 2 mots à la place
       d'un), sans toucher aux temps — pour un mot
       mal entendu par Whisper repéré après le resserrage (make_words --no-transcribe repartirait des temps d'avant resserrage)."""
    VID = os.path.relpath(os.path.dirname(os.path.abspath(vid_file)), ROOT)
    e = json.load(open(f"{VID}/edl.json")); W = json.load(open(f"{VID}/words.json"))
    B = bornes(e)
    n_acc = json.load(open(f"{VID}/accroche.json")).get("morceaux_accroche", 1)
    if n_acc:
        # fin de l'accroche = fin de ses n_acc premiers morceaux AVANT resserrage, ramenée au temps d'après (tighten.py peut couper une
        # pause à l'intérieur de l'accroche : B[1] tomberait alors au milieu — défaut vu sur les versions C et D du script 1)
        if "timemap" in e and os.path.exists(f"{VID}/edl_avant_resserrage.json"):
            av = json.load(open(f"{VID}/edl_avant_resserrage.json"))
            fin_av = sum(x["frames"] for x in av["segments"][:n_acc]) / 30
            acc_fin = round(min(p[2] for p in e["timemap"] if p[0] >= fin_av - 0.02) * 30)
            if acc_fin not in B: print(f"  ATTENTION fin d'accroche {acc_fin} hors des frontières de morceaux")
        else:
            acc_fin = B[n_acc]
    else:                                   # pub d'un seul tenant : l'accroche finit avec sa 1re phrase (« ? » ou « . »)
        k = next(i for i, w in enumerate(W) if i >= 3 and re.search(r"[.?!]$", w["w"]))   # (« Avocat. » seul n'est pas l'accroche)
        acc_fin = round(W[k + 1]["s"] * 30) - 2
        near = [b for b in B if abs(b - acc_fin) <= 6]                  # coupe toute proche (fin du 1er morceau) : on la prend
        if near: acc_fin = near[0]
    i_corps = next(i for i, w in enumerate(W) if w["s"] * 30 >= acc_fin - 3)
    i_cta = []                                 # « en savoir plus|en savant plus » : variantes d'écriture de Whisper
    for alt in (cta.split("|") if cta else []):
        i_cta = chercher(W, alt, i_corps, len(W), quiet=True)
        if i_cta: break
    if cta and not i_cta: print(f"  ATTENTION mot-clé introuvable : appel « {cta} »")
    # l'appel final commence avec la PHRASE qui contient le CTA (mot qui suit le dernier « . ? ! » avant lui)
    if appel is not None: appel_f = appel
    elif i_cta:
        k = i_cta[0]
        while k > i_corps and not re.search(r"[.?!]$", W[k - 1]["w"]): k -= 1
        appel_f = max(round(W[k]["s"] * 30) - 2, acc_fin)
        near = [b for b in B if abs(b - appel_f) <= 6]                  # une frontière de morceau toute proche : on la prend
        if near: appel_f = near[0]
    else: appel_f = None
    shots = plans(e, W, accroche_fin=acc_fin, appel_debut=appel_f, voix=f"{VID}/assets/voice.wav")
    old = [{k: v for k, v in s.items() if k != "crop"} for s in e.get("shots", [])]
    if old != shots:
        e["shots"] = shots; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
        print("plans modifiés -> relancer kit_mathis/bake.py")
    print("  plans : " + "  ".join(f"{s['f'][0] / 30:.1f}{s['angle']}" for s in shots))
    hl = set()
    def un_de(p, i0, i1):                    # « [mathis]|[matisse] » : variantes d'écriture de Whisper, la 1re trouvée ;
        facultatif = p.startswith("?"); p = p.lstrip("?")      # « ?flux régulier » : mot-clé commun à une série, absent de certaines
        for alt in p.split("|"):
            ids = chercher(W, alt, i0, i1, quiet=True)
            if ids: return ids
        if not facultatif: print(f"  ATTENTION mot-clé introuvable : « {p} »")
        return []
    for p in accroche_hl: hl |= set(un_de(p, 0, i_corps))
    for p in corps_hl: hl |= set(un_de(p, i_corps, len(W)))
    txt = {}
    for a, b in (corrections or {}).items():
        ids = chercher(W, a, 0, len(W), quiet=True); new = b.split()        # absente = Whisper l'a bien entendue dans cette version
        if not ids: continue
        if len(ids) == len(new): txt.update({i: word_text(w).replace("_", " ") for i, w in zip(ids, new)})   # « à_succès » = 2 mots sur 1
        else: print(f"  ATTENTION correction « {a} » -> « {b} » : nombre de mots différent, ignorée")
    c = CompJ(VID); c.sfx_duck_db = 4
    if i_cta:
        c.captions(0, i_cta[0] - 1, hl=hl, text=txt)
        c.captions(pages=[i_cta], cle=set(i_cta), text=txt)
        # la fin de la phrase de l'appel (« pour voir si vous êtes éligible ») d'un bloc, sur 2 lignes s'il le faut : découpée, elle
        # laissait « POUR VOIR » 0,27 s à l'écran
        k = next((j for j in range(i_cta[-1] + 1, len(W)) if re.search(r"[.?!]$", W[j]["w"])), None)
        reste = list(range(i_cta[-1] + 1, k + 1)) if k is not None else []
        if reste and sum(len(word_text(W[j]["w"])) + 1 for j in reste) <= 34:
            c.captions(pages=[reste], hl=hl, text=txt)
            if k + 1 < len(W): c.captions(k + 1, len(W) - 1, hl=hl, text=txt)
        else:
            c.captions(i_cta[-1] + 1, len(W) - 1, hl=hl, text=txt)
    else:
        c.captions(hl=hl, text=txt)
    c.ops.append('tl.fromTo("#punch",{scale:1.06},{scale:1,duration:0.45,ease:"power2.out",immediateRender:false},0);')   # l'image se pose
    if cartes:                                   # cartes animées au-dessus de la tête (kit_mathis/cartes.py), ancrées sur les mots
        import cartes as K
        c.css_extra = K.CSS; cartes(c, K.Ancres(c), K, dict(acc_fin=acc_fin / 30, appel=(appel_f or 0) / 30, fin=c.dur))
    if sfx_transition: c.sfx("whoosh", acc_fin / 30 - 0.18, -16)                                            # accroche -> corps
    drop = acc_fin / 30; end = [(min(c.t(len(W) - 1) + 0.3, c.dur - 0.3), c.dur, 3)]   # remontée de fin (jamais hors de la vidéo)
    M = lambda f: f"{J}/musique/{f}"
    V = {}
    for name, (f, entree, kw) in (versions or {}).items():
        intro = [(0, drop - 0.3, kw["boost_intro"])] if kw.get("boost_intro") else []      # intro du morceau trop douce sous l'accroche
        V[name] = dict(track=M(f), start=entree - drop, under_voice_db=8.0, boost=end + intro + kw.get("boost", []),
                       **{k: v for k, v in kw.items() if k not in ("boost", "boost_intro")})
        if V[name]["start"] < 0: print(f"  ATTENTION {name} : départ du morceau négatif ({V[name]['start']:.2f})")
    c.music = next(iter(V.values())) if V else None
    c.build()
    if V: c.mix_versions(V)
    return c


# musiques des pubs de l'agence (Epidemic Sound, choisies le 2026-11-03) : posées, haut de gamme, sans voix ; (fichier, entrée de la
# rythmique en s — mesurée sur le grave —, réglages). A sur toutes les pubs, les 4 sur la pub 8 pour choisir.
MUSIQUES = {
    "A_Rico": ("ES_Rico - Jobii.mp3", 13.58, {}),                                                    # hip-hop doux, 82 BPM
    "B_SoftGlare": ("ES_Soft Glare - Mar Vei.mp3", 78.95, {"boost_intro": 3}),                      # house légère, reprise après le pont
    "C_Pandemonium": ("ES_Listen Through the Pandemonium - Colors of Illusion.mp3", 20.48, {"boost_intro": 3}),   # beat élégant, 95 BPM
    "D_Milestones": ("ES_Milestones - Timothy Infinite.mp3", 21.32, {}),                            # hip-hop rêveur, 90 BPM
}


# ------------------------------------------------------------------------------------------------------------------------------
# Mathis (2026-11-04) : moteur v2 de l'agence (kit_mathis/style_ref.py : scènes de cartes sur fond flou, sous-titres sur deux lignes,
# titres au-dessus de la tête, écran de fin) + plans d'illustration (Mixkit) et témoignages clients (preuve) dans la piste image.
# Musiques : Epidemic Sound (fichier, entrée de la rythmique en s) ; 14 dB sous la voix (réglage retenu pour Reis / webserve).
MUSIQUES = {
    "A_Rico": ("ES_Rico - Jobii.mp3", 13.58),
    "B_SoftGlare": ("ES_Soft Glare - Mar Vei.mp3", 78.95),
    "C_Pandemonium": ("ES_Listen Through the Pandemonium - Colors of Illusion.mp3", 20.48),
    "D_Milestones": ("ES_Milestones - Timothy Infinite.mp3", 21.32),
}


def regard_camera1(e, shots):
    """consigne de Mathis : « joue avec les moments où je regarde la deuxième caméra » — quand il regarde la caméra 1 (trois-quarts),
       c'est elle qui le filme de face : le plan passe sur la caméra 1 (C, ou CS si le plan d'avant est déjà C). Moments mesurés par
       outils/regard.py (travail/regard.txt, temps du micro brut)."""
    import sources as S
    from realisation import ANGLES_REF
    R1 = [tuple(map(float, re.search(r"([\d.]+)-\s*([\d.]+)", l.split(":", 1)[1]).groups()))
          for l in open(f"{J}/travail/regard.txt") if "-> caméra 1" in l]
    out = []
    for sh in shots:
        if sh["type"] == "cam":
            f0 = 0
            for sg in e["segments"]:
                if f0 <= sh["f"][0] < f0 + sg["frames"]: break
                f0 += sg["frames"]
            if not sg.get("temoin"):
                a = S.vers_micro(sg["in"] + (sh["f"][0] - f0) / 30); b = a + (sh["f"][1] - sh["f"][0]) / 30
                if sum(max(0, min(b, y) - max(a, x)) for x, y in R1) >= 0.5 * (b - a):
                    ang = "CS" if out and out[-1].get("angle") == "C" else "C"
                    sh = dict({"f": sh["f"], "type": "cam"}, **ANGLES_REF[ang], angle=ang, regard=1)
        out.append(sh)
    for x, y in zip(out, out[1:]):                    # deux plans de suite sur le même angle : le 2e change de valeur
        if x["angle"] == y["angle"] and y["type"] == "cam":
            alt = {"C": "CS", "CS": "C", "L": "S", "S": "L", "M": "L"}[y["angle"]]
            f = y["f"]; y.clear(); y.update(dict({"f": f, "type": "cam"}, **ANGLES_REF[alt], angle=alt))
    return out


def incruster(shots, inserts):
    """plans d'illustration posés sur la voix de Mathis : [(t0, t1, {"src", "t0", "mode", …})] en secondes du montage. Les plans caméra
       recouverts sont raccourcis ; un reste de moins de 0,5 s est absorbé par l'illustration ; jamais sur un témoignage."""
    for t0, t1, p in sorted(inserts, key=lambda x: x[0]):
        a, b = round(t0 * 30), round(t1 * 30); out = []
        for sh in shots:
            x, y = sh["f"]
            if y <= a or x >= b: out.append(sh); continue
            if sh["type"] == "temoin": raise SystemExit(f"illustration {t0:.2f}-{t1:.2f} sur un témoignage")
            if x < a:
                if a - x < 15: a = x
                else: out.append(dict(sh, f=[x, a]))
            if y > b:
                if y - b < 15: b = y
                else: out.append(dict(sh, f=[b, y]))
        out = [sh for sh in out if sh["f"][1] <= a or sh["f"][0] >= b]
        out.append(dict({"type": "broll", "angle": "B"}, **p, f=[a, b]))
        shots = sorted(out, key=lambda sh: sh["f"][0])
    for x, y in zip(shots, shots[1:]): assert x["f"][1] == y["f"][0], (x["f"], y["f"])
    return shots


def monter2(vid_file, hl=(), corrections=None, scenes=None, forcer=None, inserts=(), versions=("A_Rico",)):
    """hl = mots en couleur (texte cherché dans toute la pub, « [mot] » = seul retenu, « a|b » = variantes de Whisper) ;
       scenes(c, A, R, T) pose les éléments de style_ref et preuve (ancrés sur les mots : A.t("phrase")) ; T["drop"] (facultatif)
       = instant où tombe l'entrée de la rythmique ; inserts = plans d'illustration (incruster) ; versions = musiques (MUSIQUES)."""
    import style_ref as R
    from cartes import Ancres
    VID = os.path.relpath(os.path.dirname(os.path.abspath(vid_file)), ROOT)
    e = json.load(open(f"{VID}/edl.json")); W = json.load(open(f"{VID}/words.json")); B = bornes(e)
    k = next(i for i, w in enumerate(W) if i >= 3 and re.search(r"[.?!]$", w["w"]))      # accroche = 1re phrase d'au moins 4 mots
    acc_fin = round(W[k + 1]["s"] * 30) - 2
    near = [b for b in B if abs(b - acc_fin) <= 6]
    if near: acc_fin = near[0]
    i_cta = next(i for i, w in enumerate(W) if norm(w["w"]) == "remplissez")
    j = i_cta
    while j > 0 and not re.search(r"[.?!]$", W[j - 1]["w"]): j -= 1
    appel_f = round(W[j]["s"] * 30) - 2
    near = [b for b in B if abs(b - appel_f) <= 6]
    if near: appel_f = near[0]
    shots = plans(e, W, accroche_fin=acc_fin, appel_debut=appel_f, voix=f"{VID}/assets/voice.wav", ref=True, forcer=forcer)
    shots = regard_camera1(e, shots)
    ids = set()
    for p in list(hl) + ["[formulaire]"]:
        for alt in p.split("|"):
            r = chercher(W, alt, 0, len(W), toutes=True, quiet=True)
            if r: ids |= set(r); break
        else: print(f"  ATTENTION mot-clé introuvable : « {p} »")
    txt = {}
    for a, b in (corrections or {}).items():
        r = chercher(W, a, 0, len(W), toutes=True, quiet=True); new = b.split()
        if not r: continue
        for z in range(0, len(r), len(a.split())):
            grp = r[z:z + len(a.split())]
            if len(grp) == len(new): txt.update({i: word_text(w).replace("_", " ") for i, w in zip(grp, new)})
            else: print(f"  ATTENTION correction « {a} » -> « {b} » : nombre de mots différent, ignorée")
    c = R.CompRef(VID)
    c.sous_titres(hl=ids, text=txt)
    T = dict(acc_fin=acc_fin / 30, appel=appel_f / 30, fin=c.dur,
             temoins={})
    for k, sg in enumerate(e["segments"]):                     # un témoignage peut tenir en plusieurs morceaux (pause retirée)
        if sg.get("temoin"):
            a0, b0 = T["temoins"].get(sg["temoin"], (B[k] / 30, B[k + 1] / 30)); T["temoins"][sg["temoin"]] = (min(a0, B[k] / 30), max(b0, B[k + 1] / 30))
    c.coupes = [sh["f"][0] / 30 for sh in shots[1:]]          # entrées / sorties des cartes et titres calées dessus (style_ref._cale_*)
    if scenes: scenes(c, Ancres(c), R, T)
    shots = incruster(shots, list(inserts) + list(getattr(c, "inserts", [])))
    # un titre ne va jamais sur le trois-quarts (le haut du crâne touche le haut du cadre) -> face
    from realisation import ANGLES_REF
    for k, sh in enumerate(shots):
        a, b = sh["f"][0] / 30, sh["f"][1] / 30
        if sh.get("cam") == 1 and any(min(b, y) - max(a, x) > 0.2 for x, y in c.titres):
            voisins = {shots[j]["angle"] for j in (k - 1, k + 1) if 0 <= j < len(shots)}
            ang = next(x for x in ("L", "S", "M") if x not in voisins)
            shots[k] = dict({"f": sh["f"], "type": "cam"}, **ANGLES_REF[ang], angle=ang)
    # titre ou montant (haut de la zone sûre, 306-490) : le plan large (zoom 1, pas de marge pour recadrer) laisse ses yeux entre 465 et
    # 650 selon sa posture -> serré ou moyen, où la détection place le visage plus bas (face_y)
    for k, sh in enumerate(shots):
        a, b = sh["f"][0] / 30, sh["f"][1] / 30
        if sh.get("angle") == "L" and any(min(b, y) - max(a, x) > 0.2 for x, y in c.titres):
            voisins = {shots[j]["angle"] for j in (k - 1, k + 1) if 0 <= j < len(shots)}
            ang = next((x for x in ("S", "M") if x not in voisins), None)
            if ang: shots[k] = dict({"f": sh["f"], "type": "cam"}, **ANGLES_REF[ang], angle=ang)
    # bouton de l'appel (preuve.bouton_bas, y 1000-1090, zone sûre) : en serré (S, CS) il cacherait sa bouche (y 1037) -> large ou moyen
    for k, sh in enumerate(shots):
        a, b = sh["f"][0] / 30, sh["f"][1] / 30
        if sh.get("angle") in ("S", "CS") and any(min(b, y) - max(a, x) > 0.2 for x, y in getattr(c, "bas", ())):
            voisins = {shots[j]["angle"] for j in (k - 1, k + 1) if 0 <= j < len(shots)}
            ang = next(x for x in ("L", "M") if x not in voisins)
            shots[k] = dict({"f": sh["f"], "type": "cam"}, **ANGLES_REF[ang], angle=ang)
    old = [{k: v for k, v in s.items() if k != "crop"} for s in e.get("shots", [])]
    if old != shots or e.get("style") != "ref" or e.get("queue", 0) != c.queue:      # queue = images tenues après le dernier mot
        e["shots"] = shots; e["style"] = "ref"; e["queue"] = c.queue; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
        print("plans modifiés -> relancer kit_mathis/bake.py")
    print("  plans : " + "  ".join(f"{s['f'][0] / 30:.1f}{s['angle']}" for s in shots))
    drop = T.get("drop", acc_fin / 30); V = {}
    for nom in versions:
        f, entree = MUSIQUES[nom]
        V[nom] = dict(track=f"{J}/musique/{f}", start=max(0.0, entree - drop), under_voice_db=14.0, duck_db=0.0,
                      fade_in=0.06, fade_from=c.fin_voix + R.FONDU)                 # pleine sous toute la voix, éteinte après le dernier mot
        if entree - drop < 0: print(f"  ATTENTION {nom} : la rythmique entre à {entree:.1f} s du morceau, avant le tournant ({drop:.1f} s)")
    c.music = next(iter(V.values()))
    c.build(); c.mix_versions(V)
    return c
