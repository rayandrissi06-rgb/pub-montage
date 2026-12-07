"""Contrôle final du TEXTE, commun à tous les clients (à lancer AVANT chaque rendu) : la voix montée est retranscrite en entier
   (grand modèle, SANS consigne : la consigne « avec les répétitions » en fait inventer) et comparée mot à mot au texte attendu.
   - MANQUANT : mot attendu qu'on n'entend pas -> mot coupé par une fin de morceau (valeur tablette V06 : la coupe tombait au vrai
     silence AVANT le dernier mot « physiques », invisible pour les contrôles de niveau) ou retiré par erreur (V07).
   - EN PLUS : mot entendu qui n'est pas attendu -> reprise, « ok », « euh », mot redit (V05 « non plus. Non plus »). Whisper en
     invente parfois : vérifier au profil / au spectre (kit/spectre.py) avant de couper.
   Texte attendu : --attendu <fichier.txt> (script de la voix off), sinon les textes de coupes.py (4e valeur des morceaux, lignes
   commentées ignorées), sinon ceux de edl.json (doublons consécutifs retirés).
   usage : work/.venv/bin/python kit/texte_attendu.py <dossier vidéo> [--attendu script.txt] [--voix assets/voice.wav]"""
import sys, os, re, json, difflib, unicodedata
vid = sys.argv[1].rstrip("/")
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
voice = os.path.join(vid, arg("--voix", "assets/voice.wav"))
if arg("--attendu"):
    T = [open(arg("--attendu")).read()]
elif os.path.exists(f"{vid}/coupes.py"):
    T = [m.group(1) for m in re.finditer(r'(?m)^\s*\("[^"]+", [\d.]+, [\d.]+, "((?:[^"\\]|\\.)*)"', open(f"{vid}/coupes.py").read())]
else:
    T = []
    for s in json.load(open(f"{vid}/edl.json"))["segments"]:
        if s.get("text") and (not T or T[-1] != s["text"]): T.append(s["text"])
if not T: sys.exit("aucun texte attendu trouvé (--attendu script.txt)")
out = f"{vid}/build/voice_final.json"
if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(voice):
    import mlx_whisper
    r = mlx_whisper.transcribe(voice, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr",
                               word_timestamps=True, condition_on_previous_text=False)
    os.makedirs(f"{vid}/build", exist_ok=True)
    json.dump([{"w": w["word"].strip(), "s": round(w["start"], 2)} for s in r["segments"] for w in s.get("words", [])],
              open(out, "w"), ensure_ascii=False)
H = json.load(open(out))


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode()
    t = re.sub(r"(\d)[\s.](?=\d{3})", r"\1", t)              # 5 000 / 5.000 -> 5000
    return [w for w in re.split(r"[^a-z0-9%]+", t) if w]


exp = [w for t in T for w in norm(t)]
heard, times = [], []
for w in H:
    for p in norm(w["w"]): heard.append(p); times.append(w["s"])
sm = difflib.SequenceMatcher(a=exp, b=heard, autojunk=False)
n = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal": continue
    t = times[min(j1, len(times) - 1)] if times else 0
    ctx = " ".join(exp[max(0, i1 - 4):i1])
    if op in ("delete", "replace") and i2 > i1:
        print(f"  {t:7.2f} s  MANQUANT  « {' '.join(exp[i1:i2])} »" + (f"  (entendu : « {' '.join(heard[j1:j2])} »)" if j2 > j1 else "") + f"   après « …{ctx} »")
    elif op == "insert":
        print(f"  {t:7.2f} s  EN PLUS   « {' '.join(heard[j1:j2])} »   après « …{ctx} »")
    n += 1
print(f"{vid} : {len(exp)} mots attendus, {len(heard)} entendus, {n} écarts (à lire ; les MANQUANT / EN PLUS de plus d'un mot d'abord)")
