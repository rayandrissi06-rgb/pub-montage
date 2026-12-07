"""v2 (2026-10-21, demande de l'utilisateur : « comme le vlog de Ryan, un aperçu avec le temps fort en intro, pour que les gens restent
   jusqu'à la fin — le moment où il indique le prix de l'upsell et que le client dit ok ») — ajoute l'ACCROCHE en tête du montage v1
   (validé), sans refaire la chaîne : 4 phrases ENTIÈRES copiées des morceaux déjà vérifiés de la v1, d'un seul tenant chacune —
     Kalim « Et c'est combien, du coup, pour la création ? » / Reis « En fait, quand on travaille déjà avec quelqu'un, ils nous les
     laissent à 1 397 euros. » / « Comme tu préfères faire. » / Kalim « Bon, je vais le faire, on va le faire du coup. » (ding)
   puis noir + silence (0,43 s, edl["pause"]), puis l'intro « Salut à tous » (temps fort de la musique, plan.py).
   La phrase du prix commence bien à « En fait » : le « Mais » de Whisper n'est pas dit (écoute isolée 645,40-646,33 « …comme ça. » et
   646,33-651,30 « En fait, quand… » ; spectre : 646,21 « ç » + 646,25-646,31 « a ») -> ce mot fantôme est aussi retiré des sous-titres.
   Plans : les morceaux de bande de la v1 sont gardés (renumérotés) ; seuls la question de Kalim (cadre 1,12, alterné) et la pause
   sont à fabriquer : bake_band.py --only 0,4.
   Lancer depuis la racine, UNE FOIS : python3 webserve/videos/v05b_vlog_upsell_agences/accroche.py"""
import json, os, shutil, sys
V = "webserve/videos/v05b_vlog_upsell_agences"
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json"))
if any(s["id"].startswith("AC") for s in e["segments"]): sys.exit("accroche déjà en place")
shutil.copy(f"{V}/edl.json", f"{V}/build/edl_v1.json"); shutil.copy(f"{V}/words.json", f"{V}/build/words_v1.json")
B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
ids = [s["id"] for s in e["segments"]]
SRC = ["S21", "S24", "S25", "S26"]              # question de Kalim, le prix, « comme tu préfères », Kalim accepte
ZOOM = [1.12, None, None, None]                 # None = le plan de la v1 tel quel (même cadre, même morceau de bande)
PAUSE = 13                                      # images de noir + silence (0,43 s) ; image et son masqués (bande fermée, gain −80 dB)
acc, words, shots, reuse, f = [], [], [], {}, 0
old_shot = {tuple(sh["f"]): j for j, sh in enumerate(e["shots"])}
for n, (sid, z) in enumerate(zip(SRC, ZOOM)):
    k = ids.index(sid); s = dict(e["segments"][k], id=f"AC{n + 1}")
    acc.append(s); t0, t1 = B[k] / 30, B[k + 1] / 30
    for w in W:
        if t0 - 0.005 <= w["s"] < t1 - 0.005: words.append(dict(w, s=round(w["s"] - t0 + f / 30, 3), e=round(w["e"] - t0 + f / 30, 3)))
    j = old_shot.get((B[k], B[k + 1]))
    assert j is not None and e["shots"][j]["type"] == "cam", f"{sid} : pas un plan face caméra entier dans la v1"
    if z is None: shots.append(dict(e["shots"][j], f=[f, f + s["frames"]])); reuse[n] = j
    else: shots.append({"f": [f, f + s["frames"]], "type": "cam", "zoom": z})
    f += s["frames"]
T1 = f / 30
acc.append({"id": "AC5", "src": e["segments"][0]["src"], "in": 0.0, "frames": PAUSE, "text": ""})   # début du rush 0007 (masqué)
shots.append({"f": [f, f + PAUSE], "type": "cam", "zoom": 1.12}); f += PAUSE
D = f / 30; NA = len(acc)
words[0]["w"] = words[0]["w"].capitalize()
i_en = next(i for i, w in enumerate(words) if w["w"].lower() == "en"); words[i_en]["w"] = "En"     # début de la phrase du prix
# le « Mais » fantôme de la v1 (sous-titre d'un mot non dit, sur le « a » de « ça » et la pause)
W = [w for w in W if not (w["w"] == "Mais" and abs(w["s"] - 96.266) < 0.01)]
assert len(W) == len(json.load(open(f"{V}/build/words_v1.json"))) - 1, "« Mais » introuvable"
W = words + [dict(w, s=round(w["s"] + D, 3), e=round(w["e"] + D, 3)) for w in W]
e["segments"] = acc + e["segments"]
e["shots"] = shots + [dict(sh, f=[sh["f"][0] + f, sh["f"][1] + f]) for sh in e["shots"]]
e["timemap"] = [[a, b, round(c + D, 4)] for a, b, c in e["timemap"]]
e["timemap_note"] += f" (v2 : + {D:.4f} s d'accroche en tête)"
e["pause"] = [round(T1, 3), round(D, 3)]
e["gains"] = [[round(T1 + 0.03, 3), round(D, 3), -80.0]]      # silence total pendant le noir (rampes de 30 ms de bake_voice)
# morceaux de bande : ceux de la v1 décalés de NA, et les 3 plans réutilisés copiés depuis la v1
bd = f"{V}/build"; nb = len(e["shots"]) - NA
for j in range(nb - 1, -1, -1): os.replace(f"{bd}/band_{j:02d}.mp4", f"{bd}/band_{j + NA:02d}.mp4")
for n, j in reuse.items(): shutil.copy(f"{bd}/band_{j + NA:02d}.mp4", f"{bd}/band_{n:02d}.mp4")
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"accroche {T1:.2f} s + noir {PAUSE / 30:.2f} s -> intro à {D:.3f} s ; durée {sum(s['frames'] for s in e['segments']) / 30:.2f} s")
print("plans à fabriquer : --only", ",".join(str(n) for n in range(NA) if n not in reuse))
print(" ".join(f"{w['w']}@{w['s']:.2f}" for w in words))
