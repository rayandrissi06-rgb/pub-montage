#!/usr/bin/env python3
"""Vidéos REACT — ÉCRAN PARTAGÉ pendant le reel (retour de l'utilisateur, 08/11 : « faut qu'on voie Reis en même temps que le react,
   de manière générale pour toutes les vidéos react ; ne coupe pas le reel du mec inutilement, il est croppé pour rien ; après, si on
   voit Reis c'est différent, fais au mieux »).
   Une vidéo plein écran 1080×1920 par morceau de reel (assets/split_<k>.mp4) : en haut le reel pleine largeur, presque entier
   (fenêtre de REEL_H px de son image 1080×1920 : seul le bas — torse, micros — ou le haut vide est rogné) ; dessous Reis synchronisé
   (rush = reel + D), bande 1080×680 comme la caméra des vidéos tablette. Posée par CompWS.couche() AU-DESSUS de la bande : la bande
   (face caméra, plans de coupe, nos sous-titres) reprend après le reel et pendant les apartés de Reis au milieu du reel.
   Le reel garde ses sous-titres incrustés : les nôtres sont cachés pendant l'écran partagé (pas de doublon).
   Réglages dans edl["react"] (écrits par plan.py) :
     "rush": "0066", "D": [0.636, 6.025]     un décalage par morceau de reel, dans l'ordre (kit_ws/synchro_son.py)
     "reel_y": [[0, 240]]                     haut de la fenêtre dans l'image 1080×1920 du reel, à partir de l'instant t du reel
                                              (ex. [[0, 0], [9.4, 140]] : la mise en page du reel change à 9,4 s)
     "reel_h": 1180                           hauteur de la fenêtre du reel (Reis prend le reste jusqu'à y 1900)
     "reel_w": 940                            (option, 1080 par défaut) largeur du reel, centré avec des marges noires : pour que TOUT
                                              ce qui est utile (illustrations du haut, sous-titres sur 2 lignes) tienne dans la fenêtre
                                              (10/11, v16 : « le coupage de la vidéo du haut est dégueulasse, sous-titres, images coupés ») ;
                                              reel_y est alors compté dans l'image du reel à cette largeur
     "reis": {"face_y": 0.37, "zoom": 1.0}    cadrage de Reis (yeux vers le 1er tiers de sa bande)
   usage (racine) : KIT_RUSH=webserve/rush KIT_WORK=webserve/travail work/.venv/bin/python webserve/kit_ws/bake_react.py <vidéo> [--sans-reis]
   (--sans-reis : Reis remplacé par un gris uni — pour régler la mise en page tant que les rushes manquent)"""
import json, os, subprocess, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "kit")); sys.path.insert(0, os.path.join(ROOT, "work")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "webserve", "webseve valeur tablette", "kit_tab"))
import paths as P
import grades as G

W, H, FPS = 1080, 1920, 30
REEL_TOP, REEL_H, BAS = 40, 1180, 1900         # reel : y 40 -> 1220 par défaut (61 % de sa hauteur) ; Reis dessous jusqu'à y 1900
                                               # (son visage vers y 1450, au-dessus de la légende Instagram)
GRAIN = "noise=c0s=5:c0f=t+u"


def spans(e):
    """[(k, image de début dans le montage, nb d'images, fichier du reel, instant du reel)] des morceaux de reel"""
    out, f0 = [], 0
    for s in e["segments"]:
        if s.get("reel"): out.append((len(out), f0, s["frames"], s["src"], s["in"]))
        f0 += s["frames"]
    return out


def reel_y_expr(react, t_in):
    """expression ffmpeg du haut de la fenêtre (t = temps depuis le début du morceau, donc reel = t_in + t)"""
    pts = sorted(react.get("reel_y", [[0, 0]]))
    expr = str(int(pts[0][1]))
    for t_r, y in pts[1:]:
        expr = f"if(gte(t+{t_in:.3f},{t_r}),{int(y)},{expr})"
    return expr


if __name__ == "__main__":
    vid = sys.argv[1].rstrip("/"); sans_reis = "--sans-reis" in sys.argv
    e = json.load(open(f"{vid}/edl.json")); react = e["react"]
    grade = e["grade"]; REEL_H = int(react.get("reel_h", REEL_H)); REIS_TOP = REEL_TOP + REEL_H; REIS_H = BAS - REIS_TOP
    RW = int(react.get("reel_w", W)) // 2 * 2; RX = (W - RW) // 2
    for k, f0, n, reel, t_in in spans(e):
        dur = n / FPS; out = f"{vid}/assets/split_{k}.mp4"
        g_reel = e.get("grades", {}).get(P.rush_num(reel)) or grade
        top = (f"[0:v]scale={RW}:-2:flags=lanczos,crop={RW}:{REEL_H}:0:'{reel_y_expr(react, t_in)}',unsharp=5:5:0.6:5:5:0.0,"
               f"format=yuv444p,{g_reel},format=yuv420p[r]")
        ins = ["-ss", f"{t_in:.4f}", "-t", f"{dur + 0.2:.3f}", "-i", reel]
        if sans_reis:
            ins += ["-f", "lavfi", "-t", f"{dur + 0.2:.3f}", "-i", f"color=c=0x3a3a3a:s={W}x{REIS_H}:r={FPS}"]
            bas = "[1:v]format=yuv420p[b]"
        else:
            import bake_cam as BC
            src = P.rush_file(react["rush"]); D = react["D"][k] if isinstance(react["D"], list) else react["D"]
            t_r = t_in + D
            if t_r < 0: raise SystemExit(f"morceau {k} : Reis commence avant le début du rush ({t_r:.2f} s)")
            sh = dict(react.get("reis", {}), type="cam")
            BC.BH = REIS_H; x, y, w, h = BC.crop(sh, src, t_r, t_r + dur)      # bande de Reis : 1080 × REIS_H
            g_reis = e.get("grades", {}).get(P.rush_num(src)) or grade
            ins += ["-ss", f"{t_r:.4f}", "-t", f"{dur + 0.2:.3f}", "-i", src]
            bas = f"[1:v]crop={w}:{h}:{x}:{y},scale={W}:{REIS_H}:flags=lanczos,format=yuv444p,{g_reis},format=yuv420p[b]"
            print(f"split {k} : Reis {P.rush_num(src)} à {t_r:.2f} s, cadre {w}x{h}+{x}+{y}")
        fc = (f"color=c=black:s={W}x{H}:r={FPS}:d={dur:.4f}[fond];{top};{bas};"
              f"[fond][r]overlay={RX}:{REEL_TOP}:shortest=1[a];[a][b]overlay=0:{REIS_TOP}:shortest=1,format=yuv444p,{G.RENDU},format=yuv444p,{GRAIN},"
              f"fps={FPS},setpts=N/{FPS}/TB,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[v]", "-frames:v", str(n), "-an",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-g", "15", "-pix_fmt", "yuv420p",
                        "-video_track_timescale", "30000", "-movflags", "+faststart", out], check=True)
        print(f"-> {out}  ({dur:.2f} s, montage {f0 / FPS:.2f}-{(f0 + n) / FPS:.2f} s, reel {t_in:.2f} s)")
