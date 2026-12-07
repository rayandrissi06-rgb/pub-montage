#!/usr/bin/env python3
"""Transcrit la voix montée (Whisper local) et produit words.json : un mot = {w, s, e} sur la vidéo coupée.
   - fusionne les élisions découpées par Whisper (j' + ai, qu' + on, T + &T…)
   - applique les corrections de <ad>/word_fixes.json  ex. [["InfiniMandBleu", ["Infiniment", "Bleu,"]], ["32", ["30"]],
     ["et regarde", ["et", "on", "regarde"]]]  (plusieurs mots à gauche = viser un endroit précis / rajouter un mot avalé)
   - recale le 1er mot de chaque reprise de parole sur le début RÉEL mesuré dans le son (Whisper dérive de ±0,15 s)
   usage: make_words.py <ad_dir> [--no-transcribe]"""
import json, os, subprocess, sys
import numpy as np
import paths as P
sys.path.insert(0, "work")
ad = sys.argv[1]; wj = f"{ad}/build/voice_whisper.json"; w16 = f"{ad}/build/voice16k.wav"
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{ad}/assets/voice.wav","-ac","1","-ar","16000",w16], check=True)
if "--no-transcribe" not in sys.argv or not os.path.exists(wj):
    import mlx_whisper
    edl = json.load(open(f"{ad}/edl.json")); fps = edl["fps"]
    # chaque morceau du montage est transcrit SÉPARÉMENT puis décalé : Whisper dérive aux jonctions sinon
    segs_out, f0 = [], 0
    for sg in edl["segments"]:
        a, d = f0 / fps, sg["frames"] / fps; f0 += sg["frames"]
        tmp = f"{ad}/build/seg.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a:.4f}","-t",f"{d:.4f}","-i",w16,tmp], check=True)
        rr = mlx_whisper.transcribe(tmp, path_or_hf_repo=P.WHISPER, language="fr", word_timestamps=True,
                                    condition_on_previous_text=False, temperature=0.0, verbose=None)
        # (jamais d'initial_prompt : Whisper recopie alors le texte attendu au lieu de transcrire ce qui est dit)
        for seg in rr["segments"]:
            for w in seg["words"]: w["start"] += a; w["end"] += a; w["sg"] = [a, a + d]
            segs_out.append(seg)
    r = {"text": " ".join(x["text"].strip() for x in segs_out), "segments": segs_out}
    json.dump(r, open(wj, "w"), ensure_ascii=False, indent=1)
r = json.load(open(wj))
ws = [dict(w=w["word"].strip(), s=round(w["start"], 3), e=round(w["end"], 3), sg=w.get("sg")) for s in r["segments"] for w in s["words"]]
out = []
for w in ws:
    if out and (w["w"].startswith(("'", "-", "&")) or out[-1]["w"].endswith("'") or w["w"] in ("?", "!", ":", ";")):
        out[-1]["w"] += w["w"]; out[-1]["e"] = w["e"]
    else: out.append(w)
import re as _re
for k in range(len(out) - 1, 0, -1):                       # « % » / « € » sortis à part par Whisper : collés au nombre d'avant, sinon
    if out[k]["w"].strip() in ("%", "€", "$") and _re.search(r"\d", out[k - 1]["w"]):   # jetés ci-dessous (webserve v07 : « 50 de ce que je gagne »)
        out[k - 1]["w"] = out[k - 1]["w"].rstrip() + " " + out[k]["w"].strip(); out[k - 1]["e"] = out[k]["e"]; out[k]["w"] = ""
for k in range(len(out) - 1, 0, -1):                       # « 100 000 » : Whisper sort « 100 » puis « 000 » -> un seul sous-titre, sinon
    if _re.fullmatch(r"\d{1,3}", out[k - 1]["w"].strip()) and _re.fullmatch(r"000[.,;:?!]?", out[k]["w"].strip()):   # on lit « plus de 000 euros » (v07, 2026-10-22)
        out[k - 1]["w"] = out[k - 1]["w"].strip() + " " + out[k]["w"].strip(); out[k - 1]["e"] = out[k]["e"]; out[k]["w"] = ""
for k in range(len(out) - 1, 0, -1):                       # « 0,0001 % » : Whisper sort « 0 » puis « ,0001 % » -> un seul sous-titre
    if _re.fullmatch(r"\d+", out[k - 1]["w"].strip()) and _re.match(r"[,.]\d", out[k]["w"].strip()):   # (webserve v13, 2026-11-04)
        out[k - 1]["w"] = out[k - 1]["w"].strip() + out[k]["w"].strip(); out[k - 1]["e"] = out[k]["e"]; out[k]["w"] = ""
out = [w for w in out if _re.search(r"\w", w["w"])]        # guillemets ou tirets isolés (« », –) : ce ne sont pas des mots
fx = f"{ad}/word_fixes.json"
for old, new in (json.load(open(fx)) if os.path.exists(fx) else []):
    # old = un mot, ou PLUSIEURS mots qui se suivent (« et regarde ») pour viser un endroit précis : 1re occurrence trouvée
    seq = old.split(); k = len(seq)
    for i in range(len(out) - k + 1):
        if all(out[i + j]["w"] == seq[j] or out[i + j]["w"].strip(".,") == seq[j].strip(".,") for j in range(k)):
            if k == len(new):                                  # même nombre de mots : on ne change que le texte, pas les temps
                for j in range(k): out[i + j]["w"] = new[j]
                break
            s0, e0 = out[i]["s"], out[i + k - 1]["e"]; tot = sum(len(p) for p in new); t = s0; rep = []
            for p in new:
                d = (e0 - s0) * len(p) / tot; rep.append(dict(w=p, s=round(t, 3), e=round(t + d, 3), sg=out[i].get("sg"))); t += d
            out[i:i + k] = rep; break
    else: print("  (correction non trouvée :", old, ")")
# recalage sur les débuts réels de parole
from vad import load, blocks, env_db
x, sr = load(w16); bl, _ = blocks(x, sr, 0, len(x) / sr, thr_rel=-30, min_sil=0.10)
n = 0
for bs, be, _p in bl:
    k = next((i for i, w in enumerate(out) if w["e"] > bs + 0.05), None)
    if k is None: continue
    if abs(out[k]["s"] - bs) <= 0.3:
        if k > 0: out[k - 1]["e"] = min(out[k - 1]["e"], round(bs - 0.02, 3))
        if abs(out[k]["s"] - bs) > 0.03: n += 1
        out[k]["s"] = round(max(bs - 0.02, 0), 3)
for w in out:                                     # un mot reste dans son morceau de montage (jamais avant la coupe)
    if w.get("sg"):
        w["s"] = round(min(max(w["s"], w["sg"][0] + 0.03), w["sg"][1] - 0.05), 3)
    w.pop("sg", None)
for i in range(1, len(out)):                      # garde l'ordre strict
    if out[i]["s"] <= out[i - 1]["s"]: out[i]["s"] = round(out[i - 1]["s"] + 0.04, 3)
json.dump(out, open(f"{ad}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"{len(out)} mots, {n} débuts recalés sur le son")
print(" ".join("%d:%s@%.2f" % (i, w["w"], w["s"]) for i, w in enumerate(out)))
# contrôle 1 : un mot nettement plus faible que la voix = probablement quelqu'un de l'équipe (souffleur, « ok »…).
# Fenêtre élargie (-0,06 s / +0,12 s) : Whisper place parfois un mot 0,1 s trop tard, dans une respiration.
e_, w_ = env_db(x, sr); ref_ = np.percentile(e_, 99.5)
def _pk(w): return e_[max(int((w["s"] - 0.06) / w_), 0):int((max(w["e"], w["s"] + 0.08) + 0.12) / w_) + 1].max() - ref_
faibles = [(w["w"], w["s"]) for w in out if _pk(w) < -14]
print("ATTENTION mots faibles (voix de l'équipe ?) :" if faibles else "contrôle voix : tous les mots sont au niveau de Rayan", faibles or "")
# contrôle 2 : chaque morceau du montage, mesuré sur le son BRUT du rush (la chaîne voix remonte les passages faibles).
# Une phrase soufflée par l'équipe culmine ~10 dB sous Rayan : sous -8 dB, vérifier à l'image que ses lèvres bougent.
edl_ = json.load(open(f"{ad}/edl.json")); _raw = {}; louches = []
for sg in edl_["segments"]:
    num = P.rush_num(sg.get("src", edl_.get("source", ""))); wav = P.audio(num)
    if not os.path.exists(wav): continue
    if num not in _raw: xr, srr = load(wav); er, wr = env_db(xr, srr); _raw[num] = (er, wr, np.percentile(er, 99.5))
    er, wr, rr_ = _raw[num]; pk = er[int(sg["in"] / wr):int((sg["in"] + sg["frames"] / edl_["fps"]) / wr)].max() - rr_
    if pk < -8: louches.append((sg["id"], num, round(float(pk), 1)))
print("ATTENTION morceaux trop faibles sur le rush (équipe qui souffle ? vérifier les lèvres) :" if louches else "contrôle rushes : chaque morceau est au niveau de Rayan", louches or "")
