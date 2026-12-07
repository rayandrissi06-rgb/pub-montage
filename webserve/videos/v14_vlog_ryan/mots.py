"""Vidéo 14 — words.json : le TEXTE vérifié de chaque morceau (coupes.py, passages douteux tranchés à l'écoute isolée) aligné sur
   les temps des mots de Whisper large-v3. Pourquoi pas make_words.py : au Nobu, le bruit du restaurant fait dérailler Whisper sur
   les morceaux transcrits seuls (« je fais du USM de Nike » pour « je fais du SMMA, etc. ») ; ici chaque morceau est transcrit
   DANS LE RUSH avec 4 s de contexte avant et 2 s après, puis seuls les temps sont gardés ; un mot non reconnu prend un temps interpolé.
   Lancer depuis la racine : work/.venv/bin/python webserve/videos/v14_vlog_ryan/mots.py"""
import json, os, re, subprocess, sys, unicodedata, difflib
import mlx_whisper
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
e = json.load(open(f"{VID}/edl.json"))
AUDIO = f"{ROOT}/webserve/travail/audio/0014.wav"; TMP = f"{VID}/build/mots_ctx.wav"; os.makedirs(f"{VID}/build", exist_ok=True)

def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)

def tokens(text):                       # espaces ordinaires seulement : « 13 000 » (espace insécable) reste un seul mot
    out = [t for t in re.split(r"[ \t\n]+", text) if re.search(r"\w", t)]
    return out

CACHE = f"{VID}/build/mots_cache.json"          # transcriptions déjà faites (clé = début et fin du morceau dans le rush) : une retouche
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}   # ne retranscrit que les morceaux changés
out = []; f0 = 0; rapport = []
for sg in e["segments"]:
    a = sg["in"]; d = sg["frames"] / 30; b = a + d; m0 = f0 / 30; f0 += sg["frames"]
    pre = min(4.0, a); key = f"{a:.3f}-{b:.3f}"
    if key not in cache:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a - pre:.3f}", "-to", f"{b + 2.0:.3f}", "-i", AUDIO, TMP], check=True)
        cache[key] = mlx_whisper.transcribe(TMP, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                                            condition_on_previous_text=False, temperature=0.0, verbose=None)["segments"]
        json.dump(cache, open(CACHE, "w"), ensure_ascii=False)
    r = {"segments": cache[key]}
    hw = []
    for s in r["segments"]:
        for w in s["words"]:
            t0, t1 = a - pre + w["start"], a - pre + w["end"]; txt = w["word"].strip()
            if hw and (txt.startswith(("'", "-")) or hw[-1]["w"].endswith("'")): hw[-1]["w"] += txt; hw[-1]["e"] = t1; continue
            if hw and norm(txt).isdigit() and norm(hw[-1]["w"]).isdigit() and len(norm(txt)) == 3: hw[-1]["w"] += txt; hw[-1]["e"] = t1; continue
            hw.append(dict(w=txt, s=t0, e=t1))
    hw = [w for w in hw if a - 0.08 <= (w["s"] + w["e"]) / 2 <= b + 0.05 and norm(w["w"])]
    exp = tokens(sg["text"])
    sm = difflib.SequenceMatcher(None, [norm(t) for t in exp], [norm(w["w"]) for w in hw], autojunk=False)
    T = [None] * len(exp)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): T[blk.a + k] = (hw[blk.b + k]["s"], hw[blk.b + k]["e"])
    # mots non reconnus : temps interpolés entre les voisins reconnus (au prorata du nombre de lettres)
    i = 0
    while i < len(exp):
        if T[i] is not None: i += 1; continue
        j = i
        while j < len(exp) and T[j] is None: j += 1
        lo = T[i - 1][1] if i > 0 else a + 0.05
        hi = T[j][0] if j < len(exp) else b - 0.10                 # fin de morceau : les bornes serrent la parole (~0,1 s après)
        if hi <= lo: hi = lo + 0.12 * (j - i)
        L = [max(len(norm(x)), 1) for x in exp[i:j]]; tot = sum(L); t = lo
        for k, l in zip(range(i, j), L): T[k] = (t, t + (hi - lo) * l / tot); t = T[k][1]
        rapport.append(f"  {sg['id']} : interpolé {' '.join(exp[i:j])}")
        i = j
    for tok, (s, en) in zip(exp, T):
        s_m = min(max(m0 + s - a, m0 + 0.02), m0 + d - 0.06); e_m = min(max(m0 + en - a, s_m + 0.06), m0 + d - 0.01)
        out.append(dict(w=tok, s=round(s_m, 3), e=round(e_m, 3)))
# temps forcés (temps du RUSH, mesurés au dérush fin : mots_prise.py, profils de niveau) là où Whisper se trompe dans le bruit
# du restaurant : {texte du début du morceau: [(mot, début), …]} — le mot suivant fixe la fin du précédent
FORCE = {
    "On est où Ryan": [("On", 14.00), ("est", 14.08), ("où", 14.30), ("Ryan", 14.72), ("Au", 15.06), ("Nobu,", 15.42), ("c'est", 15.86),
                       ("au", 16.42), ("Fairmont.", 16.64), ("Au", 17.04), ("Fairmont", 17.52), ("à", 17.84), ("Monaco,", 17.92),
                       ("pour", 18.16), ("ceux", 18.30), ("qui", 18.40), ("connaissent.", 18.48)],
    "Les gars, je suis avec Ryan": [("Les", 0.66), ("gars,", 0.82), ("je", 0.94), ("suis", 1.00), ("avec", 1.10), ("Ryan,", 1.20), ("encore", 1.64),
                                    ("une", 2.28), ("fois,", 2.50), ("encore", 2.74), ("et", 2.90), ("toujours.", 3.08), ("Après", 3.62),
                                    ("Marbella,", 4.02), ("Monaco.", 4.56)],   # Whisper étire « Les » dans le silence d'avant (le noir)
    "Donc là, je suis entre": [("Donc", 211.98), ("là,", 212.14), ("je", 212.56), ("suis", 213.46), ("entre", 213.58), ("10", 213.72),
                               ("et", 214.26), ("20,", 214.52), ("chiffre", 215.40), ("d'affaires", 215.92), ("mensuel.", 216.30)],
    "Les gars, j'suis pas rentier": [("Les", 234.92), ("gars,", 234.98), ("j'suis", 235.10), ("pas", 235.18), ("rentier,", 235.28),
                               ("donc", 235.66), ("quand", 235.90), ("vous", 235.98), ("voyez", 236.06), ("le", 236.14), ("logement,", 236.20),
                               ("c'est", 236.40), ("des", 236.66), ("virements", 237.10), ("de", 237.46), ("clients.", 237.58), ("Alors,", 237.94)],
    "attends, du coup": [("attends,", 238.94), ("du", 239.26), ("coup,", 239.42), ("7\u00a0882", 239.70), ("euros,", 241.86), ("du", 242.40),
                         ("coup", 242.68), ("c'est", 242.80), ("sur", 242.96), ("Société", 243.16), ("Générale.", 243.50)],
    "Du coup, 7": [("Du", 239.26), ("coup,", 239.42), ("7\u00a0882", 239.70), ("euros,", 241.86), ("du", 242.40), ("coup", 242.68),
                   ("c'est", 242.80), ("sur", 242.96), ("Société", 243.16), ("Générale.", 243.50)],
    "En fait, je ne suis pas fier": [("En", 285.84), ("fait,", 285.98), ("je", 286.02), ("ne", 286.14), ("suis", 286.20), ("pas", 286.32),
                               ("fier,", 286.46), ("comme", 286.86), ("j'en", 286.96), ("ai", 287.02), ("parlé", 287.08), ("avec", 287.26),
                               ("Reis", 287.66), ("il\u00a0y\u00a0a", 287.76), ("pas", 287.84), ("longtemps,", 287.88),
                               ("parce", 288.02), ("que", 288.12), ("moi", 288.20), ("j'ai", 288.32), ("un", 288.48), ("gros", 288.52),
                               ("problème,", 288.60), ("c'est", 288.84), ("que", 289.00), ("je", 289.06), ("ne", 289.10), ("bosse", 289.14),
                               ("pas", 289.30), ("beaucoup.", 289.66)],
    "Entre 10": [("Entre", 217.44), ("10\u00a0000", 217.80), ("et", 218.20), ("20\u00a0000", 218.30), ("euros.", 218.48)],
    "on voyage toujours": [("on", 320.92), ("voyage", 321.12), ("toujours", 321.50), ("ensemble,", 321.86), ("là", 323.16), ("on", 323.38),
                           ("va", 323.50), ("encore", 323.60), ("voyager.", 323.90), ("Donc", 324.50), ("c'est", 324.84), ("une", 325.72),
                           ("dinguerie,", 325.78), ("mais", 326.24), ("loin", 326.76), ("de", 327.96), ("là", 328.30), ("où", 328.44),
                           ("je", 328.80), ("veux", 329.12), ("être.", 329.34)],
    "50 !": [("50", 408.36), ("Là,", 409.24), ("faut", 409.62), ("vraiment", 410.30), ("que", 410.56), ("tu", 410.72), ("bosses", 410.80),
             ("beaucoup", 410.96), ("plus.", 411.12)],
    "Ok, de toute": [("Ok,", 418.04), ("de", 418.18), ("toute", 418.24), ("façon,", 418.30), ("on", 418.40), ("va", 418.46), ("montrer", 418.52),
                     ("fin", 418.74), ("d'année", 418.92), ("que", 419.34), ("tu", 419.42), ("les", 419.56), ("as", 419.70), ("faits", 419.82),
                     ("ou", 419.96), ("pas", 420.04)],
    "Du coup, ce qui nous fait": [("Du", 270.10), ("coup,", 270.38), ("ce", 270.56), ("qui", 270.62), ("nous", 270.68), ("fait", 270.74),
                                  ("un", 270.80), ("total", 270.86), ("de…", 271.00), ("13\u00a0000.", 272.12)],   # « 13 000 » dit tout bas
    "En collecté": [("En", 274.42), ("collecté,", 274.92), ("pas", 275.26), ("contracté.", 275.36)],
}
f0 = 0; k = 0
for sg in e["segments"]:
    m0 = f0 / 30; d = sg["frames"] / 30; f0 += sg["frames"]; n = len(tokens(sg["text"])); ws = out[k:k + n]; k += n
    key = next((x for x in FORCE if sg["text"].startswith(x)), None)
    if not key: continue
    fl = FORCE[key]; assert [w for w, _ in fl] == [w["w"] for w in ws], (sg["id"], [w["w"] for w in ws])
    for j, (w, (_, t)) in enumerate(zip(ws, fl)):
        w["s"] = round(m0 + t - sg["in"], 3)
        w["e"] = round(m0 + fl[j + 1][1] - sg["in"], 3) if j + 1 < len(fl) else round(min(w["s"] + 0.5, m0 + d - 0.02), 3)
for i in range(1, len(out)):                                   # ordre strict
    if out[i]["s"] <= out[i - 1]["s"]: out[i]["s"] = round(out[i - 1]["s"] + 0.04, 3)
    out[i - 1]["e"] = min(out[i - 1]["e"], max(out[i]["s"], out[i - 1]["s"] + 0.04))
json.dump(out, open(f"{VID}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"{len(out)} mots"); print("\n".join(rapport))
# contrôle : mots tassés (3 mots ou plus de suite à moins de 0,07 s d'écart) = temps douteux
for i in range(len(out) - 2):
    if out[i + 1]["s"] - out[i]["s"] < 0.07 and out[i + 2]["s"] - out[i + 1]["s"] < 0.07:
        print("  TASSÉ :", " ".join(w["w"] for w in out[i:i + 3]), f"@{out[i]['s']:.2f}")
print(" ".join(f"{i}:{w['w']}@{w['s']:.2f}" for i, w in enumerate(out)))
