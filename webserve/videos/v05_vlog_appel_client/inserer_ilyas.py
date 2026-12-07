"""v3 (2026-10-20, demande de l'utilisateur : « version complète ») — remet la présentation d'Ilyas dans le montage resserré, sans
   refaire toute la chaîne (les retouches fines de la v2 sont gardées) : 4 morceaux du rush 0007 insérés après « …je vais vous les
   présenter un petit peu » (nombre PAIR : l'alternance des cadres 1,0 / 1,12 des plans suivants ne change pas -> leurs morceaux de
   bande restent bons). Mots : transcription de chaque morceau seul (grand modèle), texte corrigé à la main ci-dessous.
   Lancer depuis la racine, UNE FOIS : work/.venv/bin/python webserve/videos/v05_vlog_appel_client/inserer_ilyas.py"""
import json, os, subprocess, sys, tempfile
import mlx_whisper
V = "webserve/videos/v05_vlog_appel_client"
PIECES = [   # (début, fin, gain dB, texte attendu) — bornes dans les creux mesurés (kit_ws/creux.py), phrases entières
    (30.45, 33.64, 0, "Donc là, il y a Ilyas Gauzy, qui est mon associé, je te laisse te présenter."),          # Reis (Ilyas à l'image)
    (33.64, 36.20, 3, "Bonjour à tous, je suis l'associé, je suis Ilyas Gauzy."),                                # Ilyas
    (43.70, 47.40, 3, "Vous allez voir les résultats qu'on apporte en un jour d'ads à notre client,"),            # Ilyas
    (47.79, 50.62, 2.5, "Kalim, il s'appelle, en l'occurrence. Vous allez voir ça, c'est incroyable, donc voilà."),               # Ilyas
]
e = json.load(open(f"{V}/edl.json")); W = json.load(open(f"{V}/words.json"))
if any(s["id"].startswith("IL") for s in e["segments"]): sys.exit("déjà inséré")
B = [0]
for s in e["segments"]: B.append(B[-1] + s["frames"])
# après « …je vais vous les présenter un petit peu » : le resserrage a coupé 21,55-29,70 en deux morceaux -> le 2e (in ≈ 27,3)
k = next(i for i, s in enumerate(e["segments"]) if "_0007_" in s["src"] and 27.0 < s["in"] < 27.6)
t_ins = B[k + 1] / 30; src = e["segments"][k]["src"]
new, words, t = [], [], t_ins
tmp = os.path.join(tempfile.gettempdir(), "ilyas.wav")
for j, (a, b, g, txt) in enumerate(PIECES):
    fr = round((b - a) * 30)
    seg = {"id": f"IL{j + 1}", "src": src, "in": a, "frames": fr, "text": txt}
    if g: seg["pre"] = f"volume={g}dB"
    new.append(seg)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", "webserve/travail/audio/0007.wav",
                    "-af", f"volume={g}dB,adelay=300,apad=pad_dur=0.6", tmp], check=True)
    r = mlx_whisper.transcribe(tmp, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language="fr", word_timestamps=True,
                               condition_on_previous_text=False, temperature=0.0)
    ws = [x for sg in r["segments"] for x in sg["words"]]
    exp = txt.split()
    print(f"IL{j + 1} entendu : {' '.join(x['word'].strip() for x in ws)}")
    if len(ws) == len(exp):                       # même nombre de mots : texte attendu, instants de Whisper
        for x, w in zip(ws, exp):
            words.append({"w": w, "s": round(t + max(0.0, x["start"] - 0.3), 3), "e": round(t + max(0.05, x["end"] - 0.3), 3)})
    else:                                         # sinon : texte attendu réparti sur la parole entendue (au prorata des lettres)
        s0 = t + max(0.0, ws[0]["start"] - 0.3) if ws else t + 0.05; s1 = t + (ws[-1]["end"] - 0.3 if ws else fr / 30 - 0.1)
        L = sum(len(w) for w in exp); u = s0
        for w in exp:
            d = (s1 - s0) * len(w) / L; words.append({"w": w, "s": round(u, 3), "e": round(u + d, 3)}); u += d
        print(f"   ({len(ws)} mots entendus pour {len(exp)} attendus : texte réparti)")
    t += fr / 30
D = t - t_ins
for w in W:
    if w["s"] >= t_ins - 0.005: w["s"] = round(w["s"] + D, 3); w["e"] = round(w["e"] + D, 3)
i = next((i for i, w in enumerate(W) if w["s"] >= t_ins + D - 0.005), len(W))
W[i:i] = words
for i in range(1, len(W)):
    if W[i]["s"] <= W[i - 1]["s"]: W[i]["s"] = round(W[i - 1]["s"] + 0.03, 3)
e["segments"][k + 1:k + 1] = new
json.dump(e, open(f"{V}/edl.json", "w"), ensure_ascii=False, indent=1)
json.dump(W, open(f"{V}/words.json", "w"), ensure_ascii=False, indent=0)
print(f"inséré à {t_ins:.2f} s : {D:.2f} s ; durée {sum(s['frames'] for s in e['segments']) / 30:.2f} s")
print(" ".join(f"{w['w']}@{w['s']:.2f}" for w in words))
