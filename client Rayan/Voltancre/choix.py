"""Choix propres aux pubs VOLTANCRE (bornes de recharge IRVE, mise en conformité de tableaux électriques ; Haute-Savoie, Genevois :
   Vulbens, Valleiry) : AUCUN asset du client (« on n'en a pas, on fait sans ») -> plans libres de droits Mixkit (licence « Free »
   vérifiée plan par plan, stock commun vu par stock_voltancre/) et, si besoin, photos des autres clients de l'agence (autorisation du
   06/11 : sans logo ni nom ; les maisons d'Alpes TCR = même région alpine). Repérage : analyse/mixkit/*.jpg / .txt et suivi.md."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import A, MK as _MK_STOCK
ICI = os.path.dirname(os.path.abspath(__file__))


def MK(i):
    """plan Mixkit du stock commun, vu par un LIEN DUR dans Voltancre/stock_voltancre/ (aucune copie : le gardien des priorités lit le
       client dans le chemin)"""
    d = _MK_STOCK(i); loc = os.path.join(ICI, "stock_voltancre", os.path.basename(d["src"]))
    if not os.path.exists(loc):
        os.makedirs(os.path.dirname(loc), exist_ok=True); os.link(d["src"], loc)
    return dict(d, src=loc)

AL = "../alpes tcr/asset/Alpes TCR Assets"          # photos d'Alpes TCR (région alpine), autorisation du 06/11
PH = {
    "maison_montagne": f"{AL}/Screenshot_20250423_131627_Samsung Internet.jpg",   # maison contemporaine, montagne (capture)
    "maison_neuve": f"{AL}/20250630_085635.jpg",          # maison neuve blanche (piscine)
}
P_ = lambda k: A(os.path.normpath(os.path.join(ICI, PH[k])), key=k)


def PX(i):
    """plan PEXELS (licence Pexels : usage commercial, sans attribution ; outils/pexels.py prendre -> stock_pexels/pexels_<id>.mp4) ;
       s'emploie comme MK : P.b(i, PX(id), inn=…, c0=…)"""
    return dict(src=os.path.join(ICI, "stock_pexels", f"pexels_{i}.mp4"), look="stock", key=f"px{i}")


def ancre(P):
    """voix ENREGISTRÉE : les numéros de mots changent à chaque prise gardée -> on vise un mot par son texte.
       ix("surélévation") = 1re occurrence ; ix("devis", 2) = 2e ; ix("gratuit", apres=ix("cliquez")) = 1re après un repère."""
    import unicodedata, re
    norm = lambda s: re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
    mots = [norm(w["w"]) for w in P.words]
    def ix(mot, n=1, apres=0, opt=False):
        m = norm(mot); k = apres - 1
        for _ in range(n):
            k = next((j for j in range(k + 1, len(mots)) if mots[j] == m or (len(m) > 4 and mots[j].startswith(m))), None)
            if k is None:
                if opt: return None                      # mot facultatif (ex. « avec un budget supérieur à … » du script 3)
                raise SystemExit(f"ancre : « {mot} » (n={n}, après {apres}) introuvable dans words.json")
        return k
    return ix
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée
PIN_Y, PUCE_Y = 378, 470   # nom d'angle : 300 px de large -> 56 de haut (y 306-362) : étiquette de lieu du moteur (378) libre


def pages_optimales(P):
    """Sous-titres d'une voix DITE VITE (05/11) : pour chaque plan sans pages imposées, la meilleure découpe en pages (programmation
       dynamique) selon la règle du moteur (compose.py : page ≥ 0,42 s ET dernier mot visible ≥ 0,25 s), sans fin de page sur un
       mot-outil ni sur un nombre, en coupant de préférence aux ponctuations (jamais une fin de phrase au milieu d'une page), 6 mots au
       plus, petite ligne ≤ 26 signes de préférence (au-delà le moteur réduit la taille : rien ne déborde). Remplace pages_lisibles (TGC),
       qui laissait encore des pages de 0,1 s sur cette voix. À appeler avant P.build."""
    import re
    from compose import FONC
    W = lambda q: P.words[q]["w"]
    fin_phrase = lambda q: re.search(r"[.?!:…]»?$", W(q)) is not None
    virgule = lambda q: re.search(r"[,;]»?$", W(q)) is not None
    outil = lambda q: W(q).lower().strip(",.:?!«»   ") in FONC or W(q).isdigit()
    B = sorted(P.beats, key=lambda b: b["i"])
    for k, b in enumerate(B):
        if b["kind"] != "broll" or "pages" in b["o"]: continue
        j = B[k + 1]["i"] if k + 1 < len(B) else len(P.words)
        ws = list(range(b["i"], j)); n = len(ws)
        if not n: continue
        t_end = P.tw(j) if j < len(P.words) else P.words[-1]["e"] + 0.5
        def cout(a, z):
            p = ws[a:z + 1]; t0 = P.tw(p[0]); t1 = P.tw(ws[z + 1]) if z + 1 < n else t_end
            dur, vis = t1 - t0, t1 - P.tw(p[-1]); c = 1.0
            if dur < 0.42: c += 10 + (0.42 - dur) * 20
            if vis < 0.25: c += 6 + (0.25 - vis) * 30
            signes = sum(len(W(q)) + 1 for q in p)
            if signes > 26: c += (signes - 26) * 0.6
            if len(p) > 6: c += 50
            if z + 1 < n:
                if outil(p[-1]): c += 4
                if fin_phrase(p[-1]): c -= 1.5
                elif virgule(p[-1]): c -= 0.8
            for q in p[:-1]:
                if fin_phrase(q): c += 6
                elif virgule(q): c += 2
            return c
        best = [0.0] + [1e9] * n; cut = [0] * (n + 1)
        for z in range(1, n + 1):
            for a in range(max(0, z - 7), z):
                c = best[a] + cout(a, z - 1)
                if c < best[z]: best[z], cut[z] = c, a
        pages, z = [], n
        while z > 0: a = cut[z]; pages.insert(0, (ws[a], ws[z - 1])); z = a
        b["o"]["pages"] = pages



# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
# mêmes morceaux que TGC / BT Services / JF Toiture / Alpes TCR (Epidemic) ; « Feeling Blue » hors Epidemic : licence à obtenir
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0)]
MUSIQUES = {"p01": _M, "p02": _M, "p03": _M}
