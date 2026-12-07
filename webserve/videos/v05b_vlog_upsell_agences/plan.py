"""Vidéo 05b — vlog de l'appel à Kalim, version « agences » (compte où Reis coache les patrons d'agence) : l'UPSELL du site web.
   Même rendu que la vidéo 05 (bande 4:3, un mot à la fois, couleur « entre standard et naturel », pas de marque) ; en plus, demandé
   par l'utilisateur (2026-10-20) : au moment où Kalim accepte (« Bon, je vais le faire »), un DING d'argent et « +1 397 € » animé.
   v2 (2026-10-21) : ACCROCHE comme le vlog de Ryan (accroche.py) — le prix de l'upsell et Kalim qui accepte (avec son ding), coupure
   sèche au noir (voix et musique coupées, edl["pause"]), puis la bande se rouvre sur l'intro avec le temps fort de la musique.
   Lancer depuis la racine :
     KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/videos/v05b_vlog_upsell_agences/plan.py
     puis (si les plans ont changé) webserve/kit_ws/bake_band.py, puis le rendu."""
import os, sys, json
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
VID = os.path.relpath(os.path.dirname(os.path.abspath(__file__)), ROOT)
from compose_ws import CompWS, plans

e = json.load(open(f"{VID}/edl.json")); W_ = json.load(open(f"{VID}/words.json"))
B = [0]
for s_ in e["segments"]: B.append(B[-1] + s_["frames"])
cut = lambda i: round(W_[i]["s"] * 30) - 2                       # coupe 2 images avant le mot i
BR = lambda i, j, src, t, **k: dict({"f": [cut(i), cut(j)], "type": "broll", "src": src, "in": t, "zoom": 1.0}, **k)
V = lambda cy, cx=1080, **k: dict(cx=cx, cy=cy, face_y=0.5, **k)  # iPhone vertical 2160×3840 : centre du cadre 4:3 imposé
# n° des mots visés par le texte (k-ième occurrence) : ils bougent quand la voix change
iw = lambda txt, k=0: [i for i, w in enumerate(W_) if w["w"].rstrip(".,?! ").lower() == txt][k]
I29, I47 = iw("lancé") - 2, iw("donc")        # « On a lancé… pour lui » jusqu'à « Donc on va l'appeler »
IA, IO = iw("allez", 1), iw("oui")            # « Allez, let's go… Kalim. Allô ? » jusqu'au « Oui ? » (allez 0 : « vous allez bien »)
IS, ISc = iw("client", 1), iw("visite") + 1   # (Ilyas) « client satisfait de plus… première visite » (il se colle à l'objectif)
IC, IV = iw("chaque"), iw("essayer") - 2      # « Chaque jour, on a de nouvelles victoires. »
INSERTS = [   # les mêmes plans de coupe que la vidéo 05 (vérifiés : Reis à l'image, en action, regard jamais fixe vers l'objectif)
    BR(I29, I47, "0014", 128.0, zoom=1.2, cx=1160, cy=700, face_y=0.35),   # il tape sur son téléphone (Fairmont) ; couvre « aujourd'hui » (0,4 s)
    BR(IA, IO, "0009", 15.0),                                              # téléphone en main avant l'appel (« comme s'il tapait le numéro »)
    BR(IS, ISc, "IMG_6819.MOV", 1.0, **V(2000, cx=900)),                   # de dos, ordinateur ouvert, au téléphone (« son petit site web »)
    BR(IC, IV, "IMG_0828.MOV", 7.6, **V(1900)),                            # place du Casino, de nuit
]
# accroche (v2) : cadres alternés (la question de Kalim 1,12, puis les plans de la v1 tels quels) ; après elle, chaque morceau garde
# le cadre de la v1 (alternance comptée depuis l'intro) -> les morceaux de bande de la v1 restent bons
NA = sum(s_["id"].startswith("AC") for s_ in e["segments"])
cam = {k: {"zoom": z} for k, z in enumerate([1.12, 1.0, 1.12, 1.0, 1.12][:NA])}
cam.update({k: {"zoom": (1.0, 1.12)[(k - NA) % 2]} for k in range(NA, len(B) - 1)})
SHOTS = plans(B, INSERTS, zooms=(1.0, 1.12), cam=cam)
old = [{k: v for k, v in s.items() if k != "crop"} for s in e["shots"]]
if old != SHOTS:
    e["shots"] = SHOTS; json.dump(e, open(f"{VID}/edl.json", "w"), ensure_ascii=False, indent=1)
    print("plans modifiés -> relancer webserve/kit_ws/bake_band.py")

c = CompWS(VID); t = c.t                       # ni filigrane ni carton de fin
c.sfx_duck_db = 4
c.captions(min_show=0.10)                      # un mot à la fois
c.sfx("impact", 0.0, -7)                       # la bande s'ouvre (sur l'accroche)
T1, TC = e["pause"]                            # fin de l'accroche (coupure sèche) ; fin du noir = la bande se rouvre sur l'intro
c.band_ops.append(                             # hop : noir d'un coup (pas d'animation), puis réouverture comme l'ouverture du style (vidéo 14)
    f'tl.set("#band",{{clipPath:"inset(405px 0px 405px 0px)"}},{T1:.3f});'
    f'tl.fromTo("#band",{{clipPath:"inset(270px 0px 270px 0px)"}},{{clipPath:"inset(0px 0px 0px 0px)",duration:0.8,ease:"power2.out",immediateRender:false}},{TC:.3f});'
    f'tl.fromTo("#zoomin",{{scale:0.92}},{{scale:1,duration:0.8,ease:"power2.out",immediateRender:false}},{TC:.3f});')
c.sfx("impact", TC, -8)                        # elle se rouvre sur l'intro, sur le temps fort de la musique

# ---- le DING : Kalim accepte (« Bon, je vais le FAIRE ») -> pièces (bruitage « money », Mixkit, préféré par l'utilisateur au
# « ka-ching » Epidemic) + « +1 397 € » (prix du site annoncé juste avant), jaune des mots-clés webserve, en haut de la bande ---------
# deux fois : dans l'accroche et à sa place (« bon » seul : « s'il n'est pas bon »)
DINGS = [i for i in range(len(W_) - 4) if W_[i]["w"].rstrip(",.").lower() == "bon" and W_[i + 4]["w"].rstrip(",.").lower() == "faire"]
assert len(DINGS) == 2, [W_[i]["s"] for i in DINGS]
for n, IB in enumerate(DINGS):
    TD = W_[IB + 1]["s"]                       # dès « Bon, JE vais le faire » : décision claire, et le chiffre a le temps d'être lu
    kd = max(k for k in range(len(B) - 1) if B[k] <= round(TD * 30))   # morceau de Kalim
    TF = min(TD + 1.5, B[kd + 1] / 30 - 0.3)                          # disparaît AVANT le plan suivant (noir de l'accroche / « Client content »)
    c.add(f'<div id="ding{n}" style="position:absolute;left:0;top:44px;width:1080px;text-align:center;opacity:0;'
          'font-family:Inter,sans-serif;font-weight:800;font-size:124px;line-height:1;letter-spacing:0.01em;color:#FFC83D;'
          'text-shadow:0 6px 28px rgba(0,0,0,0.6),0 0 42px rgba(255,200,61,0.35)">+1 397 €</div>',
          f'tl.fromTo("#ding{n}",{{opacity:0,scale:0.55,y:24}},{{opacity:1,scale:1.12,y:0,duration:0.18,ease:"back.out(2.2)",immediateRender:false}},{TD:.3f});'
          f'tl.to("#ding{n}",{{scale:1,duration:0.14,ease:"power2.out"}},{TD + 0.18:.3f});'
          f'tl.to("#ding{n}",{{y:-30,opacity:0,duration:0.25,ease:"power1.in"}},{TF:.3f});')
    c.sfx("money", TD - 0.03, -15)

# ---- musique : Pink Clouds (la version gardée par l'utilisateur en v1). Accroche sur le passage calme du morceau (51,7 s), coupée
# net avec l'image, temps fort (77,85 s du morceau) pile à la réouverture ; -3 dB pendant Kalim au téléphone ---------------------------
DROP = TC
KALIM = [(B[k] / 30, B[k + 1] / 30, -3) for k, s in enumerate(e["segments"]) if "highpass" in s.get("pre", "")]
M = lambda f: f"{ROOT}/webserve/musique/{f}"
END = [(t(len(W_) - 1) + 0.3, c.dur, 3)] + KALIM
STOP = [(T1 - 0.15, DROP, -60)]                # hop : la musique se coupe avec l'image (rampe de 0,3 s du moteur), repart pile sur DROP
VERSIONS = {   # (v1 : aussi A Last Minute Study, B Winning, C Exile — non retenues)
    "D_PinkClouds": dict(track=M("ES_Pink Clouds (Instrumental Version) - Tilden Parc.mp3"), start=77.85 - DROP, under_voice_db=6.0, boost=END + STOP + [(0.0, T1 - 0.15, 6)]),   # passage calme remonté, comme en v1
}
c.music = VERSIONS["D_PinkClouds"]
c.build()
c.mix_versions(VERSIONS)
