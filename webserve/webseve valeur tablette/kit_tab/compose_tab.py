#!/usr/bin/env python3
"""Moteur de montage des vidéos « valeur tablette » (webserve) : écran noir 1080×1920 ;
   - ACCROCHE : la bande caméra (1080×680) seule, au centre, qui s'ouvre comme dans le style webserve (1,8 s) ;
   - dès qu'il commence à écrire (t_split) : la bande caméra monte en haut (y 150) et la BANDE TABLETTE (1080×750, y 910) apparaît
     dessous — tablette synchronisée coupe pour coupe avec la voix (kit_tab/bake_tab.py) ;
   - UN MOT À LA FOIS, blanc, Inter SemiBold, dans l'espace noir sous la bande caméra (lisible sur noir, ne cache ni le visage ni
     l'écriture) ; mot-clé à commenter (« FAST ») en gros et en jaune (règle de Reis) ;
   - ni filigrane ni carton de fin (règle webserve).
   Hérite de webserve/kit_ws/compose_ws.CompWS : mots (words.json), coupes, bruitages, musiques, mastering -14 LUFS.
       from compose_tab import CompTab
       c = CompTab(VID, t_split=23.4); c.captions(cle=[…]); c.build(); c.mix_versions(VERSIONS)"""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))   # kit_tab -> webseve valeur tablette -> webserve -> racine (dossier rangé dans webserve/ le 05/11)
sys.path.insert(0, os.path.join(ROOT, "webserve", "kit_ws")); sys.path.insert(0, os.path.join(ROOT, "kit"))
from compose_ws import CompWS
KIT_WS = os.path.join(ROOT, "webserve", "kit_ws")

W, H, FPS = 1080, 1920, 30
CAM_H, TAB_H, GAP = 680, 750, 80
CAM_TOP = 150                                  # bande caméra en mode partagé
TAB_TOP = CAM_TOP + CAM_H + GAP                # 910 -> tablette jusqu'à 1660 (au-dessus de la légende Instagram)
HOOK_TOP = (H - CAM_H) // 2                    # 620 : accroche, caméra seule au centre
CAP_OFF = CAM_H + GAP // 2                     # centre du mot : 40 px sous la bande caméra
OPEN_DUR, OPEN_H = 1.8, 230
SPLIT_DUR = 0.8

CSS = """
@font-face { font-family: "Inter"; src: url("assets/Inter.ttf") format("truetype"); font-weight: 100 900; font-style: normal; }
html, body { margin: 0; padding: 0; background: #000; width: 1080px; height: 1920px; overflow: hidden; }
#root { position: relative; width: 1080px; height: 1920px; background: #000; overflow: hidden; }
#camwrap { position: absolute; left: 0; width: 1080px; overflow: hidden; background: #000; }
#zoomin, #push { position: absolute; inset: 0; transform-origin: 50% 40%; }
#cam { display: block; width: 1080px; height: 680px; object-fit: cover; }
#tabwrap { position: absolute; left: 0; width: 1080px; overflow: hidden; background: #f6f7f9; }
#tab { display: block; width: 1080px; height: 750px; }
#caps { position: absolute; left: 0; width: 1080px; height: 0; }
#caps .w { position: absolute; left: 0; top: 0; width: 1080px; text-align: center; transform: translateY(-50%);
           font-family: "Inter", sans-serif; font-weight: 600; font-size: 40px; line-height: 1; letter-spacing: 0.01em;
           color: #fff; opacity: 0; white-space: nowrap; }
#caps .w.cle { font-size: 72px; font-weight: 800; letter-spacing: 0.03em; color: #FFC83D; }
#fontwarm { position: absolute; left: 0; top: 0; opacity: 0; font-family: "Inter", sans-serif; }
"""


class CompTab(CompWS):
    def __init__(self, vid, t_split, hold=0.5):
        super().__init__(vid, brand=None, outro=0.0, hold=hold)
        self.t_split = t_split

    def build(self):
        vid = self.ad; os.makedirs(f"{vid}/assets", exist_ok=True)
        shutil.copyfile(f"{KIT_WS}/fonts/Inter.ttf", f"{vid}/assets/Inter.ttf")
        shutil.copyfile(f"{ROOT}/kit/vendor/gsap.min.js", f"{vid}/assets/gsap.min.js")
        d, b = f"{self.dur:.4f}", f"{self.base:.4f}"
        html_caps, ops = [], []
        for k, (txt, s, e, *cls) in enumerate(self.caps):
            html_caps.append(f'<div class="w{" " + cls[0] if cls and cls[0] else ""}" id="w{k}">{txt}</div>')
            ops.append(f'tl.set("#w{k}",{{opacity:1}},{s:.3f});tl.set("#w{k}",{{opacity:0}},{e:.3f});')
            if e - s < 0.08: self.warn.append(f"mot « {txt} » visible {e - s:.2f} s seulement (à {s:.2f} s)")
        ins = (CAM_H - OPEN_H) // 2; ts = self.t_split; dy = CAM_TOP - HOOK_TOP
        ops.insert(0, f'tl.fromTo("#camwrap",{{clipPath:"inset({ins}px 0px {ins}px 0px)"}},{{clipPath:"inset(0px 0px 0px 0px)",duration:{OPEN_DUR},ease:"none"}},0);'
                      f'tl.fromTo("#zoomin",{{scale:0.9}},{{scale:1,duration:{OPEN_DUR},ease:"power1.out"}},0);'
                      # passage en écran partagé : la caméra monte, la tablette apparaît dessous
                      f'tl.fromTo("#camwrap",{{y:0}},{{y:{dy},duration:{SPLIT_DUR},ease:"power2.inOut",immediateRender:false}},{ts:.3f});'
                      f'tl.fromTo("#caps",{{y:0}},{{y:{dy},duration:{SPLIT_DUR},ease:"power2.inOut",immediateRender:false}},{ts:.3f});'
                      f'tl.fromTo("#tabwrap",{{opacity:0,y:70}},{{opacity:1,y:0,duration:0.7,ease:"power2.out",immediateRender:false}},{ts + 0.3:.3f});')
        ops += self.band_ops + self.ops
        if "tl.call(" in "".join(ops): self.warn.append("tl.call() interdit : le rendu final sortirait sans aucune animation")
        html = f"""<!doctype html><html><head><meta charset="utf-8"/>
<meta name="viewport" content="width={W}, height={H}"/>
<link rel="preload" href="assets/Inter.ttf" as="font" type="font/ttf" crossorigin/>
<script src="assets/gsap.min.js"></script>
<style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="root" data-start="0" data-duration="{d}" data-width="{W}" data-height="{H}" data-fps="{FPS}">
  <div id="tabwrap" style="top:{TAB_TOP}px;height:{TAB_H}px;opacity:0">
    <video id="tab" class="clip" src="assets/tab.mp4" muted playsinline preload="auto" data-start="0" data-duration="{b}" data-track-index="2" data-has-audio="false"></video>
  </div>
  <div id="camwrap" style="top:{HOOK_TOP}px;height:{CAM_H}px">
    <div id="zoomin"><div id="push"><video id="cam" class="clip" src="assets/cam.mp4" muted playsinline preload="auto" data-start="0" data-duration="{b}" data-track-index="0" data-has-audio="false"></video></div></div>
  </div>
  <div id="caps" style="top:{HOOK_TOP + CAP_OFF}px">{''.join(html_caps)}</div>
  <audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{d}" data-track-index="1" data-volume="1"></audio>
  <div id="fontwarm"><span style="font-weight:600">a</span><span style="font-weight:800">a</span></div>
</div>
<script>
  if (typeof gsap === "undefined") {{ document.body.innerHTML = '<div style="position:absolute;inset:0;background:#f00;color:#fff;font-size:90px;padding:80px">GSAP ABSENT : RENDU INVALIDE</div>'; }}
  window.__timelines = window.__timelines || {{}};
  var tl = gsap.timeline({{paused:true}});
  {''.join(ops)}
  tl.to({{}},{{duration:{d}}},0);
  window.__timelines["root"] = tl;
</script>
</body></html>"""
        open(f"{vid}/index.html", "w").write(html)
        self._mix()
        print(f"composition : {vid}/index.html  ({self.dur:.2f}s, écran partagé à {ts:.2f}s, {len(self.caps)} mots, retard max des mots {getattr(self, 'lag', 0):.2f} s, {len(self.sfxs)} sons)")
        for w in self.warn: print("  ATTENTION", w)
        if not self.warn: print("  contrôles : aucun mot illisible")
