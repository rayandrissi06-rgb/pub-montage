"""Choix propres aux pubs BT Services (rénovation dans l'Aube, particuliers et locaux pro) : sources du client, plans libres de droits
   (Mixkit, licence « Free » vérifiée plan par plan, dans client Rayan/stock/) et musiques.
   Assets du client (« asset /kam drive / », jamais modifiés) : 1 vidéo (visite de l'appartement rénové, 636×848, 107 s) et 16 photos
   (1er chantier : appartement avant / après ; 2e chantier : salle de bain avant / après ; Chantier Pro : couloir de bureaux, sol neuf ;
   Chantier pro 2 : sanitaires de locaux pro). Repérage : analyse/v_segments.jpg, analyse/avant_apres.jpg, analyse/planche_*.jpg."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import A

K = "asset /kam drive "
VID = f"{K}/1er chantier/6ea37806-772e-439a-b399-fb998dfcb8d6.MP4"
V = lambda: A(VID, key="visite")                                         # la visite de l'appartement rénové (même clé : un passage = (clé, entrée))
# passages lisibles de la visite (entrée en s, durée utile en s) — jamais ceux qui ne montrent que le sol ou un mur
VISITE = {"sejour": (4.3, 3.2), "cuisine": (24.5, 4.5), "sdb": (49.0, 8.0), "bain": (60.5, 2.5), "chambre": (98.4, 2.6)}
# (aperçus 06/11, planches datées : bain 60,5-63 = baignoire + pare-douche (avant 60 : carreaux seuls) ; chambre 98,4-101 = fenêtre et parquet)
PH = {   # photos (orientation EXIF appliquée par ffmpeg)
    "salon_avant": f"{K}/1er chantier/15333689-c3e4-486f-b0ff-d5bf06b457f6.JPG",      # papier peint arraché : le logement en travaux
    "couloir_apres": f"{K}/1er chantier/273a9cab-401c-45d1-bb4d-27fe39019d37.JPG",   # ⚠ en réalité AVANT (crépi ancien, rideau fleuri) : jamais comme réalisation
    "sejour_apres": f"{K}/1er chantier/35b34334-f0b2-4a41-b532-79db161bc184.JPG",
    "wc_avant": f"{K}/1er chantier/3bac7ccb-ba56-42d7-82d2-112abf9b9841.JPG",
    "sdb_avant": f"{K}/1er chantier/9cccb50b-ed4f-4907-ba08-dfe69de8508d.JPG",        # carrelage vert, baignoire à gauche, fenêtre au fond
    "cuisine_avant": f"{K}/1er chantier/PHOTO-2026-11-03-11-02-30.jpg",               # meubles en bois, fenêtre au fond
    "sdb_apres": f"{K}/1er chantier/a9dfcd1e-5b46-4ef0-a047-d792e1be5025.JPG",        # même pièce : baignoire à pare-douche, fenêtre au fond
    "wc_apres": f"{K}/1er chantier/c6e7e742-8b42-4cf1-a3cf-87cd1db0a944.JPG",
    "cuisine_apres": f"{K}/1er chantier/ed328f77-767b-40c7-b950-5de9c8800ffa.JPG",    # même cuisine : anthracite, suspension, fenêtre au fond
    "sdb2_avant": f"{K}/2eme chantier/bef18708-34c1-4a93-88c9-69246513ccec.JPG",
    "sdb2_apres": f"{K}/2eme chantier/c2fa636d-5fd6-427f-9d90-238baa994ce4.JPG",       # douche à verrière noire, miroir rond
    "pro_couloir": f"{K}/Chantier Pro/6e104915-4414-47c5-8686-b3c6bf562c37.JPG",      # couloir de bureaux, sol neuf (filigrane « Galaxy A51 » en bas à gauche : hors cadre)
    "pro_salle": f"{K}/Chantier Pro/8f687331-5559-4518-a6bf-aaa5cecb652d.JPG",        # même bâtiment, sol neuf
    "pro_osb": f"{K}/Chantier Pro/b278eaf1-6d0a-437c-a920-b885d1f9637a.JPG",          # même couloir en cours (plancher OSB)
    "pro_sanitaires": f"{K}/Chantier pro 2 /7ef5c9bf-a8e2-4417-bce1-282db788887c.jpg",  # sanitaires pro, cabines (paysage)
    "pro_sanitaires2": f"{K}/Chantier pro 2 /d55fd635-be52-4cb5-9e23-6beff19fbf4b.jpg",
}
P_ = lambda k: A(PH[k], key=k)
KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))                       # photo : lente avancée
# filigrane « Galaxy A51 » des photos Chantier Pro (bas gauche, ~y 93 %) : cadre remonté pour l'exclure
KB_PRO = dict(c0=(0.5, 0.42, 1.12), c1=(0.5, 0.40, 1.18))

# plans Mixkit choisis (licence « Free » revérifiée au téléchargement ; planches : analyse/mixkit/pro.jpg, perso.jpg ; aucun plan libre de
# rénovation intérieure chez Mixkit -> l'accroche de la pub 01 est la VRAIE visite du séjour rénové)
from compose import MK
S = {
    "calendrier": MK(2847), "calendrier_in": 0.2,           # (pub 01) « puis lundi suivant » : le jour entouré au calendrier (42629, la tablette : illisible, écarté 05/11)
    "planning": MK(4806), "planning_in": 1.0,               # (pub 01) « un planning jamais vraiment fixé » : elle écrit son planning
    "hiver": MK(3323), "hiver_in": 1.0,                     # la neige qui tombe dans une rue : « à l'approche de l'hiver »
    "reponse": MK(242), "reponse_in": 1.0,                  # téléphone posé à côté du clavier : « par téléphone ou par e-mail »
    "reponse2": MK(4908), "reponse2_in": 1.0,               # (pub 03) le téléphone en main au-dessus de l'ordinateur (cadre x 0,82 ; à 0,45 on ne voyait que le bras)
    "usine": MK(4705), "usine_in": 1.0,                     # (pub 02) un local pro : l'inventaire dans l'entrepôt
    "arret": MK(2244), "arret_in": 7.6,                     # (pub 02) l'arrêt d'urgence : la main frappe le bouton rouge vers 8,5 s (fin du plan 10 s)
    "equipes": MK(39854), "equipes_in": 1.0,                # (pub 02) l'employé qui ne peut pas travailler normalement
    "usine2": MK(1947), "usine2_in": 2.0,                   # (pub 02) un site industriel dans la campagne, vu du ciel
    "bureau": MK(4827), "bureau_in": 1.0,                   # (pub 02) décrire son besoin : les mains sur le clavier
    "envoi": MK(4806), "envoi_in": 1.0,                     # (pub 02) le planning qu'on prépare tôt
    "materiaux": MK(1457), "materiaux_in": 1.0,             # (pub 03) les prix des matériaux : la pile de briques au 1er plan (39696 : panneaux sombres, illisible)
    "proprement": MK(5319), "proprement_in": 1.0,           # (pub 01) « on travaille proprement » : la salle de bain nettoyée
    "accroche2": MK(1440), "accroche2_in": 0.5,             # (pub 03) l'ouvrier regarde la caméra (entrée 0,5 : à 1,6 le casque cache son visage, export du 06/11) ; 39684 : atelier flou, écarté
}
# cadrages 9:16 (centre x, centre y, zoom) vérifiés sur analyse/cadrage_nouveaux.jpg
S.update(calendrier_c0=(0.58, 0.72, 1.6),   # cadre sur le « 5 » : « MONEY » manuscrit (anglais) au-dessus, hors cadre (aperçu 06/11) ; entrée ≤ 0,2 s : le feutre passe flou devant le « 5 » de 1,3 à 2,1 s (export p01 du 06/11)
          planning_c0=(0.62, 0.5, 1.0), materiaux_c0=(0.25, 0.55, 1.0), accroche2_c0=(0.5, 0.45, 1.0), reponse_c0=(0.4, 0.5, 1.0), reponse2_c0=(0.82, 0.5, 1.0),
         usine_c0=(0.6, 0.45, 1.0), arret_c0=(0.60, 0.5, 1.0),   # arret : le bouton rouge au centre (aperçu 06/11 : coupé à droite)
         usine2_c0=(0.45, 0.5, 1.0), envoi_c0=(0.62, 0.5, 1.0),
         proprement_c0=(0.42, 0.45, 1.0))
S["calendrier2"], S["calendrier2_in"], S["calendrier2_c0"] = MK(28901), 2.0, (0.5, 0.5, 1.0)        # (pub 02) chaque jour de retard : le sablier
S["planning2"], S["planning2_in"], S["planning2_c0"] = MK(2847), 0.0, (0.58, 0.72, 1.6)              # (pub 02) le planning flou : le jour entouré au calendrier

# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
# mêmes morceaux que Maisons de Demain / T&T (Epidemic) ; « Feeling Blue » (Diagonales) hors Epidemic : licence à obtenir avant diffusion
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0)]
MUSIQUES = {"p01": _M, "p02": _M, "p03": _M}


def recale(P, prevu):
    """Voix ENREGISTRÉE (05/11) : les plan.py sont écrits sur la numérotation du texte PRÉVU (voix/pNN.prevu.txt, mots séparés par des
       espaces, ponctuation isolée collée au mot d'avant comme voix_ia.py) ; la voix dit parfois autre chose (« Pour les » non dits,
       « par téléphone ou par e-mail » retiré, « et respect des délais »…). o(i) = numéro du même mot dans words.json (alignement
       difflib sur les mots sans ponctuation ni accents) ; un mot prévu NON dit renvoie au mot dit suivant ; o.manque = mots non dits.
       Le plan se recale donc tout seul sur la prise gardée (changer de prise = relancer plan.py)."""
    import difflib, re, unicodedata
    norm = lambda s: re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
    toks = []
    for w in open(prevu, encoding="utf-8").read().split():
        if toks and not norm(w): toks[-1] += " " + w
        else: toks.append(w)
    a, b = [norm(w) for w in toks], [norm(w["w"]) for w in P.words]
    m, manque = {}, []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        for k in range(i0, i1):
            if op == "equal": m[k] = j0 + (k - i0)
            elif op == "replace": m[k] = min(j0 + (k - i0), j1 - 1)
            else: m[k] = j0; manque.append((k, toks[k]))
    def o(i):
        if i not in m: raise SystemExit(f"recale : mot prévu {i} hors du texte prévu ({len(toks)} mots)")
        return min(m[i], len(b) - 1)
    o.manque = manque
    return o


def pages_lisibles(P):
    """(repris de tgc renovation/choix.py, même voix enregistrée) sous-titres d'une voix DITE VITE (enregistrement du 05/11) : la pagination du moteur coupe à 4 mots / 21 signes et laisse des
       pages qui finissent sur un petit mot (« ou », « dans », « si ») affiché 0,1 s. Ici, pour chaque plan sans pages imposées :
       coupure aux ponctuations, 4 mots / 21 signes au plus, jamais de fin de page sur un mot-outil ni sur un nombre (ils passent à
       la page suivante), dernier mot visible ≥ 0,25 s quand la page reste ≥ 0,42 s, page < 0,42 s fusionnée avec la suivante
       (≤ 5 mots), mot-outil resté seul en fin de plan recollé à la page d'avant. Les groupes mal coupés se règlent par pages=[…]
       dans plan.py. À appeler avant P.build."""
    import re
    from compose import FONC
    W = lambda q: P.words[q]["w"]
    ponct = lambda q: re.search(r"[,.:?!»…]$", W(q)) is not None
    outil = lambda q: W(q).lower().strip(",.:?!«»   ") in FONC or W(q).isdigit()     # « 48 » jamais séparé de « heures »
    signes = lambda c: sum(len(W(x)) + 1 for x in c)
    B = sorted(P.beats, key=lambda b: b["i"])
    for k, b in enumerate(B):
        if b["kind"] != "broll" or "pages" in b["o"]: continue
        j = B[k + 1]["i"] if k + 1 < len(B) else len(P.words)
        ws = list(range(b["i"], j))
        if not ws: continue
        pages, cur = [], []
        for q in ws:
            cur.append(q)
            if ponct(q): pages.append(cur); cur = []
            elif len(cur) >= 4 or signes(cur) >= 21:
                rep = []
                while len(cur) > 1 and outil(cur[-1]): rep.insert(0, cur.pop())
                pages.append(cur); cur = rep
        if cur: pages.append(cur)
        changed, tours = True, 0
        while changed and tours < 40:                    # garde-fou : déplacer / fusionner ne doit pas tourner en rond
            changed = False; tours += 1
            if len(pages) > 1 and all(outil(q) for q in pages[-1]) and signes(pages[-2] + pages[-1]) <= 27:
                last = pages.pop(); pages[-1] = pages[-1] + last; changed = True; continue
            for n in range(len(pages) - 1):
                p, nx = pages[n], pages[n + 1]
                if len(p) == 1 and outil(p[0]): pages[n + 1] = p + nx; pages.pop(n); changed = True; break
                vis = P.tw(nx[0]) - P.tw(p[-1]); place = len(nx) < 5 and signes([p[-1]] + nx) <= 27
                garde = len(p) > 1 and P.tw(p[-1]) - P.tw(p[0]) >= 0.42
                if (outil(p[-1]) or (vis < 0.25 and garde)) and len(p) > 1 and not ponct(p[-1]) and place:
                    pages[n + 1] = [p[-1]] + nx; p.pop(); changed = True; break
                if P.tw(nx[0]) - P.tw(p[0]) < 0.42 and len(p) + len(nx) <= 5: pages[n] = p + nx; pages.pop(n + 1); changed = True; break
        b["o"]["pages"] = [(p[0], p[-1]) for p in pages]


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
