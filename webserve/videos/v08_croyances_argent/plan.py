"""Vidéo 08 — script 8 : « Je vais détruire tes 3 plus grosses croyances limitantes à propos de l'argent dans les 30 prochaines secondes ».
   Style webserve : bande 4:3 sur noir, un mot à la fois. Une seule prise continue (rush 0047) : le compte à rebours de 30 s de
   l'ordinateur posé devant lui est le fil de la vidéo -> depuis le 2026-10-22 (« faudrait qu'on voie tout le temps le minuteur quand il
   parle, ça retient grave l'attention ») : le minuteur filmé est affiché EN PERMANENCE sous la bande (même rush, MÊME instant : rien
   n'est truqué), à la place des deux plans serrés d'avant ; 1 plan de coupe (la Porsche), le minuteur reste visible dessous.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v08_croyances_argent/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
w = lambda txt, k0=0: next(i for i in range(k0, len(W_)) if W_[i]["w"].strip(".,?!").lower() == txt.lower())
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
rush = lambda f: e["segments"][0]["in"] + f / 30                   # image du montage -> seconde du rush (un seul morceau, pas resserré)
MINUTEUR = dict(zoom=1.92, cx=1278, cy=2370, face_y=0.5)           # l'écran « Countdown 0:30 » en bas à droite de l'image (1728×3072)
T = lambda f0, f1: dict({"f": [f0, f1], "type": "broll", "src": "0047", "in": round(rush(f0), 3)}, **MINUTEUR)
N1 = w("numéro") if any(x["w"].lower().startswith("numéro") for x in W_) else w("1")
INSERTS = [
    BR(w("plus", w("l'inverse")), w("numéro", w("l'inverse")), "IMG_0470.MOV", 100.0, **V(2350)),   # « Plus tu dépenseras d'argent, plus tu en gagneras… loi universelle » : sa Porsche au coucher du soleil
]
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.1), cam={0: {"face_y": 0.45}})
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
# ---- le minuteur, en permanence sous la bande : le bloc « Countdown 0:30 » de l'écran (sans le nom de l'appli ni le temps écoulé),
#      extrait du même rush au même instant, étalonné comme la bande (sans vignette)
MIN = f"{VID}/assets/minuteur.mp4"
if not os.path.exists(MIN) or os.path.getmtime(MIN) < os.path.getmtime(f"{VID}/edl.json") - 1e6:
    import subprocess, re as _re
    from decodage import hw
    seg = e["segments"][0]; src = seg["src"] if os.path.exists(seg["src"]) else os.path.join(os.environ.get("KIT_RUSH", ""), os.path.basename(seg["src"]))
    grade = _re.sub(r",?vignette=[^,]*", "", e["grade"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", *hw(src), "-ss", f"{seg['in']:.3f}", "-i", src, "-t", f"{c.base + 0.5:.3f}", "-an",
                    "-vf", f"crop=590:272:1130:2228,scale=738:340:flags=lanczos,format=yuv420p,{grade}", "-r", "30",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", MIN], check=True)
    print("minuteur ->", MIN)
c.panel("assets/minuteur.mp4", top=1410, width=738, height=340)
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre

# ---- musiques : liste choc en 30 s -> 2 un peu dramatiques (Winning, Exile) + 2 « à la cool » (Facts, Mango Fizz) ;
#      temps fort = « Numéro 1 » (le minuteur part)
from musiques import versions
DROP = W_[N1]["s"] - 0.05
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)]
VERSIONS = versions(DROP, c.dur, END, {"A": "Winning", "B": "Exile", "C": "Facts", "D": "MangoFizz"})
c.music = VERSIONS["A_Winning"]
c.build()
c.mix_versions(VERSIONS)
