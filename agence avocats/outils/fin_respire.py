"""Fin qui respire : la vidéo se terminait ~0,1 s après la dernière syllabe (marge des coupes), trop sec pour une pub (règle Signé :
   « + 0,3 s si le présentateur tient la pose, pour que la fin respire »). Allonge le DERNIER morceau de edl.json jusqu'à
   fin du son + 0,45 s (jamais sur une autre parole : arrêt 0,1 s avant le son suivant), puis il faut refaire la voix
   (kit/bake_voice.py), le plan et l'image. Les mots ne bougent pas (tout est avant). Ne raccourcit jamais.
   usage (racine) : work/.venv/bin/python "agence avocats/outils/fin_respire.py" <dossier vidéo> […]"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit_agence"))
from coupes import niveau
import sources as S

L = niveau(); cal = S.calage(); FPS = 30; TAIL = 0.45
for vid in sys.argv[1:]:
    e = json.load(open(f"{vid}/edl.json")); s = e["segments"][-1]
    a = s["in"] - cal; b = a + s["frames"] / FPS                          # temps du micro brut
    # fin du son = fin de la VOIX (dernier pas > -50 dB avant la coupe), puis sa traîne à -62 dB jusqu'au premier silence de 0,12 s.
    # (2026-11-03, pub 9 : chercher le son à -62 dB jusqu'à un silence de 0,25 s enchaînait les bruits de plateau d'après la prise
    #  — souffles, mouvements, « C'est bon ? » — et poussait la fin de 3,2 s)
    v = [k for k in range(int((b - 1.5) * 100), int(b * 100)) if L[k] > -50]
    last = v[-1] if v else int(b * 100) - 1; k = last + 1; sil = 0
    while k < last + 60:
        if L[k] > -62: last = k; sil = 0
        else:
            sil += 1
            if sil >= 12: break
        k += 1
    fin_son = (last + 1) / 100
    k = int(fin_son * 100) + 1                                             # prochain son (autre prise, commentaire) : ne jamais l'atteindre
    while k < int(fin_son * 100) + 300 and L[k] <= -55: k += 1
    limite = k / 100 - 0.10
    cible = min(fin_son + TAIL, limite)
    if cible > b + 0.02:
        s["frames"] = round((cible - a) * FPS); json.dump(e, open(f"{vid}/edl.json", "w"), ensure_ascii=False, indent=1)
        print(f"{os.path.basename(vid)} : fin {b:.2f} -> {cible:.2f} (son jusqu'à {fin_son:.2f}, autre son à {limite + 0.1:.2f}) — refaire voix/plan/image")
    else:
        print(f"{os.path.basename(vid)} : fin déjà {b - fin_son:+.2f} s après le son, rien à faire")
