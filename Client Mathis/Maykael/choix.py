"""Choix propres aux pubs M.Y Rénovation (Yung Mayckael — « Michael » dans les scripts —, couvreur à Verneuil-sur-Seine ; client de
   l'agence de Mathis, formulaire Veqtor du 06/11 : info.txt). Assets du client (WhatsApp, 06/11) dans asset/ (jamais modifiés), vus par
   des LIENS DURS numérotés asset_num/pNNN.jpg / vNNN.mp4 (numéros de analyse/planche.txt ; planches : analyse/planche_*.jpg,
   analyse/videos_*.jpg, loupes analyse/loupe_*.jpg). Plans libres de droits : stock commun Mixkit (licence « Free », vu par stock_my/)
   et Pexels (licence Pexels, stock_pexels/).
   Chaque étiquette ci-dessous a été vérifiée SUR L'IMAGE (planches de 6 images par vidéo, loupes) — piège Alpes TCR du 06/11.
   ÉCARTÉS : v205 (texte incrusté « M.Y Rénovation 06… ÉPÔNE »), v206 (capture d'écran), v209 (ouvrier de dos, pantalon baissé),
   v211 (bâche filmée de travers), v199 (légende Snapchat « Presque fini »), v187 / v188 / v189 (montage rapide, maçonnerie),
   p112 (capture Snapchat), p097 (pivotée), p059 (capture d'écran) ; v208 : autocollant musical en bas (cadrer y ≤ 0,80)."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "client Rayan", "kit_motion"))
from compose import A, MK as _MK_STOCK


def MK(i):
    """plan Mixkit du stock commun, vu par un LIEN DUR dans stock_my/ (aucune copie) : le chemin dit le client (gardien des priorités)"""
    d = _MK_STOCK(i); loc = os.path.join(ICI, "stock_my", os.path.basename(d["src"]))
    if not os.path.exists(loc):
        os.makedirs(os.path.dirname(loc), exist_ok=True); os.link(d["src"], loc)
    return dict(d, src=loc)


def PX(i):
    """plan PEXELS (licence Pexels : usage commercial, sans attribution) : stock_pexels/pexels_<id>.mp4"""
    return dict(src=os.path.join(ICI, "stock_pexels", f"pexels_{i}.mp4"), look="stock", key=f"px{i}")


VID = {   # vidéos du client (verticales 464×832 / 576×1024 sauf mention ; « paysage » = 832×464 : recadrage 9:16 très agrandi, à éviter)
    "brossage": "v204",          # 34 s — LUI (barbe, tenue noire) sur l'échelle de toit, brosse rouge à long manche sur les tuiles, ciel bleu
    "pulverisation": "v203",     # 57 s — vue subjective sur le toit : la lance pulvérise le traitement (mousse blanche) ; 30-36 s : toit + jardin
    "ardoises_mousse": "v201",   # 11 s — vue subjective : ardoises et noue en zinc couvertes de mousse et de lichen (le diagnostic)
    "toit_abime": "v202",        # 10 s — ardoises arrachées, liteaux pourris, mousse : une toiture abîmée
    "bache_echaf": "v210",       # 2,9 s — immeuble sous échafaudage, SA bâche « MR. YUNG MAYCKAEL » (logo M.Y), rue, panneau
    "echaf_rue": "v215",         # 13 s — immeuble ocre sous échafaudage, sa bâche jaune en bas à 10-12 s, voitures garées
    "maison_blanche": "v207",    # 3,1 s — maison blanche repeinte, volets, pelouse, ciel bleu
    "maison_finie": "v216",      # 4,6 s — façade beige, toit de tuiles rouges, ciel bleu (contre-plongée)
    "peinture_volet": "v192",    # 12,6 s — pistolet à peinture sur un volet bleu, bâches de protection
    "tuiles_plates": "v196",     # 3,3 s — tuiles plates neuves posées (couverture)
    "tuiles_neuves": "v198",     # 3,1 s — tuiles neuves sur liteaux, on pose la suite (couverture)
    "ardoises_echelle": "v197",  # 5,9 s — ardoises neuves, échelle de couvreur, un ouvrier monte
    "zinc": "v195",              # 3,6 s — toiture en zinc neuve (joints debout)
    "toit_ouvert": "v208",       # 14 s — un couvreur assis sur une toiture déposée (liteaux à nu) : la réparation ; autocollant en bas
    "brosse_faitage": "v186",    # 24,6 s, PAYSAGE — brosse métallique sur les faîtières moussues (main) puis le jardin
    "perche": "v193",            # 16,6 s, PAYSAGE — un homme sur le toit brosse les tuiles avec une perche
    "maison_pulve": "v190",      # 21 s, PAYSAGE — maison, un homme sur l'échelle pulvérise le toit (taches blanches)
}
PH = {    # photos 1600×1200 (paysage) sauf mention
    "dalep": "p021",             # maison, échelles sur le toit, matériel au sol et LE BIDON BLEU « DALEP 2100 » (x 0,55-0,68 ; y 0,38-0,68)
    "materiel": "p022",          # maison à lucarnes, échelle de toit posée, pulvérisateur + petit bidon DALEP au pied
    "pulve_large": "p023",       # maison entière : un homme sur l'échelle pulvérise le toit (jet visible en haut à droite)
    "brossage_perche": "p031",   # gros plan : tuiles moussues brossées à la perche
    "mousse": "p037",            # tuiles mécaniques couvertes de mousse et de lichen (avant)
    "lance": "p038",             # la lance du nettoyeur posée sur des tuiles mouillées
    "gouttiere": "p039",         # tuiles au lichen et gouttière pleine de mousse, jardin en contrebas
    "bidons": "p042",            # longère, bidons verts et pulvérisateurs dans la cour
    "faitage_neuf": "p047",      # faîtières neuves (closoir), village derrière
    "faitiere_croute": "p049",   # faîtière couverte d'une croûte de lichen (gros plan)
}
P_ = lambda k: A(f"asset_num/{PH[k]}.jpg", key=PH[k])
V_ = lambda k: A(f"asset_num/{VID[k]}.mp4", key=VID[k])


def ancre(P):
    """voix ENREGISTRÉE : les numéros de mots changent à chaque prise gardée -> on vise un mot par son texte.
       ix("toiture") = 1re occurrence ; ix("devis", 2) = 2e ; ix("vous", apres=k + 1) = 1re STRICTEMENT après le mot k
       (apres est inclusif : apres=k renvoie k lui-même si c'est le mot cherché). Préfixe accepté au-delà de 4 lettres
       (« toit » ≠ « toiture » : 4 lettres, exact)."""
    import unicodedata, re
    norm = lambda s: re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
    mots = [norm(w["w"]) for w in P.words]
    def ix(mot, n=1, apres=0, opt=False):
        m = norm(mot); k = apres - 1
        for _ in range(n):
            k = next((j for j in range(k + 1, len(mots)) if mots[j] == m or (len(m) > 4 and mots[j].startswith(m))), None)
            if k is None:
                if opt: return None
                raise SystemExit(f"ancre : « {mot} » (n={n}, après {apres}) introuvable dans words.json")
        return k
    return ix


KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))      # photo : lente avancée
# logo d'angle (logo_coin_light.png, 170 px de large avec son ombre) : y 306-488 -> étiquette de lieu dessous à 505, puces à 595
PIN_Y, PUCE_Y = 505, 595


def pin_sous_logo(P):
    """étiquette de lieu (P.b(…, pin=…)) posée sous le logo d'angle"""
    orig = P.pin
    P.pin = lambda text, t0, t1, x=72, y=PIN_Y: orig(text, t0, t1, x, y)


def flash(P, t, o=0.75):
    """« il prend des photos » : éclair blanc + déclic"""
    P.flashes.append(dict(t=round(t, 3), o=o, d=0.32)); P.sfx("shutter", t - 0.01, 0)


def pages_optimales(P):
    """(repris de tgc jf toiture/choix.py, 05-06/11) sous-titres d'une voix dite vite : meilleure découpe en pages par plan
       (page ≥ 0,42 s, dernier mot visible ≥ 0,25 s, jamais de fin de page sur un mot-outil ni un nombre, coupe aux ponctuations,
       6 mots au plus, ≤ 26 signes de préférence). À appeler avant P.build."""
    import re
    from compose import FONC
    W = lambda q: P.words[q]["w"]
    fin_phrase = lambda q: re.search(r"[.?!:…]»?$", W(q)) is not None
    virgule = lambda q: re.search(r"[,;]»?$", W(q)) is not None
    outil = lambda q: W(q).lower().strip(",.:?!«»   ") in FONC or W(q).isdigit()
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


# musiques : (version, fichier dans musique/, temps fort du morceau en s, dB sous la voix) ; le temps fort tombe sur le logo.
# Mêmes morceaux que JF Toiture / TGC (liens durs) ; « Feeling Blue » hors Epidemic : licence à obtenir.
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0)]
MUSIQUES = {"p01": _M, "p02": _M, "p03": _M}
