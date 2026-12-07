"""Choix propres aux pubs Alpes TCR (construction, extension, terrassement, façade, piscine ; maisons en pierre et en pisé ; autour de
   Grenoble, Chambéry, Annecy, Lyon) : photos et VIDÉOS du client (« asset/Alpes TCR Assets/ », jamais modifiés), plans libres de droits
   (Mixkit, licence « Free » vérifiée plan par plan, stock commun vu par stock_alpes/) et musiques. Repérage : analyse/planche_photos_*.jpg
   (numéros de analyse/planche_photos.txt) et suivi.md. Autorisation du 06/11 : les images d'une autre entreprise cliente peuvent
   illustrer (sans logo ni nom).
   ÉCARTÉES : captures d'écran avec l'interface du téléphone (#47-#49) ; #11 (rétroviseur de voiture au premier plan)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import A, MK as _MK_STOCK


def MK(i):
    """plan Mixkit du stock commun, vu par un LIEN DUR dans tgc jf toiture/stock_alpes/ (aucune copie) : le chemin dit le client, donc le
       gardien des priorités classe son décodage au bon rang (piège TGC du 05/11)"""
    d = _MK_STOCK(i); loc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock_alpes", os.path.basename(d["src"]))
    if not os.path.exists(loc):
        os.makedirs(os.path.dirname(loc), exist_ok=True); os.link(d["src"], loc)
    return dict(d, src=loc)

K = "asset/Alpes TCR Assets"
PH = {   # photos (orientation EXIF appliquée par ffmpeg)
    # piscines
    "pisc_fini": f"{K}/20250522_112741.jpg",            # #02 piscine finie, eau bleue, plage, jardin (portrait)
    "maison_pisc": f"{K}/20250630_085635.jpg",          # #07 maison neuve blanche + piscine finie, terrasse
    "maison_pisc2": f"{K}/20250630_085643.jpg",         # #08 la même, de côté (la piscine en contrebas)
    "pisc_beton": f"{K}/20250531_163133.jpg",           # #03 bassin béton brut, escalier (en cours)
    "pisc_beton2": f"{K}/20250702_152028.jpg",          # #10 bassin béton, escalier d'angle, margelles posées
    "pisc_ouvrier": f"{K}/20250626_083330.jpg",         # #06 bassin, tuyaux, un ouvrier (portrait)
    "pisc_grise": f"{K}/Screenshot_20250423_131851_Samsung Internet.jpg",   # #41 maison + piscine finie (capture, à recadrer)
    "pisc_beige": f"{K}/Screenshot_20251207_092029_Samsung Internet.jpg",   # #50 piscine aux margelles beiges, transats (capture)
    "pisc_verte": f"{K}/Screenshot_20260415_184441_Samsung Internet.jpg",   # #51 bassin carrelage vert d'eau (capture, bas à recadrer)
    "bassin_pierre": f"{K}/Screenshot_20250423_131643_Samsung Internet.jpg",  # #37 bassin habillé de pierre verte (capture) : matériaux de qualité
    # maison en pierre (script 3)
    "pierre_avant": f"{K}/20250925_084844.jpg",         # #13 façade en pierre avant travaux, volets bois (portrait)
    "pierre_avant2": f"{K}/20250925_084911.jpg",        # #14 la même, de face
    "pierre_ouv1": f"{K}/20251023_163643.jpg",          # #19 ouverture dans le mur de pierre : étais, gravats (portrait)
    "pierre_ouv2": f"{K}/20251023_163650.jpg",          # #20 l'ouverture découpée dans la pierre (portrait)
    "pierre_ouv3": f"{K}/20251023_163701.jpg",          # #21 ouvertures et étais, vue large
    "pierre_echaf": f"{K}/20251203_085754.jpg",         # #24 maison en pierre sous échafaudage
    "pierre_ouvertes": f"{K}/20251212_083557.jpg",      # #25 façade en pierre, nouvelles ouvertures aux encadrements clairs
    "pierre_ouvertes2": f"{K}/20251212_083632.jpg",     # #26 la même
    "pierre_toit": f"{K}/20251212_120723.jpg",          # #27 maison en pierre, toit refait, vue d'en haut
    "pierre_fin": f"{K}/20251212_124035.jpg",           # #29 façade pierre + pignon enduit
    "pierre_route": f"{K}/20251120_155023.jpg",         # #23 maison en pierre en cours, montagne derrière
    "mixte": f"{K}/20251212_132219.jpg",                # #30 maison pierre + enduit, toit neuf (boîtes aux lettres)
    # construction neuve, terrassement
    "neuf_beton": f"{K}/20251006_135528.jpg",           # #17 maison cube en béton, camion benne
    "neuf_chantier": f"{K}/20251010_121916.jpg",        # #18 chantier, bétonnière, ouvriers
    "veranda": f"{K}/20251001_110042.jpg",              # #16 véranda / extension vitrée
    "terrassement": f"{K}/20250630_132848.jpg",         # #09 mini-pelle, terrassement, bassin
    "fondation": f"{K}/20251217_154138.jpg",            # #31 tranchée de fondation, ferraillage (portrait)
    "terrain": f"{K}/20251217_164352.jpg",              # #32 terrain terrassé, gravier
    "dalle_fer": f"{K}/20251223_153227.jpg",            # #34 ferraillage de dalle
    "dalle": f"{K}/20251224_100938.jpg",                # #35 dalle coulée
    "neuf_montagne": f"{K}/Screenshot_20250423_131627_Samsung Internet.jpg",   # #36 maison contemporaine, montagne (capture)
    "neuf_blanche": f"{K}/Screenshot_20250423_131659_Samsung Internet.jpg",    # #38 maison blanche à toit plat (capture)
    "neuf_gros_oeuvre": f"{K}/Screenshot_20250423_131834_Samsung Internet.jpg",# #40 gros œuvre béton, baies (capture)
    "plateau": f"{K}/20251029_153910.jpg",              # #22 plateau intérieur à rénover
}
P_ = lambda k: A(PH[k], key=k)
VID = {  # vidéos du client (étalonnage « chantier »)
    "dalle": f"{K}/20250513_151137.mp4",               # dalle, ouvriers, laser (1920×1080, 24 s)
    "soutenement": f"{K}/20251002_144037.mp4",         # mur de soutènement, piscine (34 s)
    "pierre": f"{K}/20251209_112945.mp4",              # maison en pierre sous échafaudage, toupie (21 s)
    "terrassement": f"{K}/20251217_164340.mp4",        # terrassement, un ouvrier au téléphone (6,7 s)
    "wa_maison": f"{K}/VID-20260409-WA0012.mp4",       # maison neuve enduite, on en fait le tour (portrait, 49 s)
    "wa_bassin": f"{K}/VID-20260718-WA0009.mp4",       # piscine en blocs à bancher, un ouvrier (portrait, 13 s : entrer vers 4 s)
    "wa_escalier": f"{K}/VID-20260722-WA0002.mp4",     # escalier béton, regard (portrait, 34 s)
    "wa_muret": f"{K}/VID-20260810-WA0013.mp4",        # murets, coffrages (34 s)
    "wa_interieur": f"{K}/VID-20260827-WA0001.mp4",    # intérieur en cours (portrait, 96 s ; cartons « Isover » à éviter)
    "wa_terrain": f"{K}/VID-20260130-WA0015.mp4",      # terrain, main qui montre (paysage, 42 s)
}
V_ = lambda k, **o: dict(src=A(VID[k], key="v_" + k), **o)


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


# plans Mixkit retenus (licence « Free » revérifiée au téléchargement) : voir plus bas S ; les autres plans sont pris directement par MK(id)
S = {}
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)   # plan.py : P.b(i, **mk("…"))

# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
# mêmes morceaux que TGC / BT Services / JF Toiture (Epidemic) ; « Feeling Blue » (Diagonales) hors Epidemic : licence à obtenir
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0)]
MUSIQUES = {"p01": _M, "p02": _M, "p03": _M, "p04": _M}
