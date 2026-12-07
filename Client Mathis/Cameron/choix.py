"""Choix propres aux pubs PRO&TOIT (Cameron, couvreur « de père en fils depuis 20 ans » autour de Saint-Lô, Granville, Cherbourg et
   Isigny-sur-Mer — Manche ; client de l'agence de Mathis, 14/11). Assets du client (zip du 11/11, 39 photos + logo, AUCUNE vidéo) dans
   asset/ (jamais modifiés), vus en JPEG numérotés asset_num/pNNN.jpg (HEIC convertis, orientation appliquée : outils/photos.py ;
   numéros = analyse/planche.txt ; planches analyse/planche_*.jpg, loupes analyse/loupe_*.jpg).
   Plans libres de droits : Pexels (licence Pexels : usage commercial, sans attribution) dans stock_pexels/, Mixkit « Free » du stock
   commun vu par stock_my/.
   Chaque étiquette ci-dessous a été vérifiée SUR L'IMAGE (planches + loupes).
   ⚠ On ne sait PAS lequel des hommes des photos est Cameron (plusieurs personnes au travail, un homme plus âgé sur les façades) :
     aucune photo n'est présentée comme « lui » ni comme « son père » ; ce sont des chantiers de PRO&TOIT.
   ÉCARTÉS : p012 (capture d'écran iPhone), p036 (flou) ; p039 (un homme sur un toit de tuiles avec une LANCE, moitié nettoyée :
   ressemble au nettoyage haute pression -> jamais dans la pub 03 « Ne passez pas le Kärcher », ni pour le démoussage) ;
   plaques d'immatriculation de l'utilitaire (p018, p021, p031, p032) : jamais en gros plan."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "client Rayan", "kit_motion"))
from compose import A, MK as _MK_STOCK


def MK(i):
    """plan Mixkit du stock commun, vu par un LIEN DUR dans stock_my/ (aucune copie)"""
    d = _MK_STOCK(i); loc = os.path.join(ICI, "stock_my", os.path.basename(d["src"]))
    if not os.path.exists(loc):
        os.makedirs(os.path.dirname(loc), exist_ok=True); os.link(d["src"], loc)
    return dict(d, src=loc)


def PX(i):
    """plan PEXELS (licence Pexels : usage commercial, sans attribution) : stock_pexels/pexels_<id>.mp4"""
    return dict(src=os.path.join(ICI, "stock_pexels", f"pexels_{i}.mp4"), look="stock", key=f"px{i}")


PH = {    # photos verticales 3:4 sauf mention (paysage = recadrage 9:16 très agrandi)
    "facade_echelle": "p001",     # PAYSAGE 4:3 — pignon blanc, un homme sur l'échelle (peinture / nettoyage de façade), bâche au sol
    "toit_eventre": "p002",       # PAYSAGE 4:3 — toit de tuiles moussues éventré, liteaux à nu, trois échelles : grosse réparation
    "grange_mousse": "p003",      # grange, toit de tuiles couvert de mousse, sapin derrière
    "avant_apres_ardoise": "p004",# PAYSAGE 3:2 — ardoises AVANT (lichens) | APRÈS démoussage (propres), même toit, faîtage brun
    "maison_ardoise": "p005",     # maison, toit d'ardoise sombre, façade tachée, deux fenêtres blanches
    "maison_ardoise_2": "p006",   # même maison de biais, panneau / fenêtre de toit, façade aux coulures
    "tuiles_mousse": "p007",      # toit de tuiles plates couvert de mousse jaune-vert, gouttière en zinc
    "ardoises_pente": "p008",     # pente d'ardoises tachées en contre-plongée, ciel du soir
    "maison_bois_avant": "p009",  # maison à bardage bois, toit gris terni, jardin (avant)
    "maison_bois_chantier": "p010",# même maison : un homme sur le toit près de la cheminée, échelle (le chantier)
    "pignon_sale": "p011",        # pignon blanc taché, antenne, dallage
    "facade_perche": "p013",      # homme sur l'échelle, nettoie à la perche une façade sale (bardage bois en bas)
    "facade_propre": "p014",      # la même façade propre, l'homme pouce levé
    "charpente_pourrie": "p015",  # pignon : planches de bois pourries, arrachées, contre-plongée sous un arbre (charpente atteinte)
    "charpente_ouvrier": "p016",  # même pignon abîmé, un ouvrier en haut à droite
    "faitage_ardoise": "p017",    # couvreur (casquette) à genoux sur un toit d'ardoise, pose au faîtage, campagne derrière
    "maison_utilitaire": "p018",  # maison neuve, toit d'ardoise, échelle, l'utilitaire PRO&TOIT devant (plaque lisible : pas de gros plan)
    "pignon_avant": "p019",       # pignon beige terni, un homme PRO&TOIT de dos qui regarde (AVANT)
    "pignon_apres": "p020",       # le même pignon repeint jaune, l'homme de dos (APRÈS)
    "rue_utilitaire": "p021",     # maison, l'utilitaire PRO&TOIT et un homme devant, rue
    "liteaux_neufs": "p022",      # liteaux neufs sur écran, ardoises, un couvreur qui pose (couverture refaite)
    "terrasse_avant": "p023",     # toit-terrasse de garages, un homme qui peint le muret (avant)
    "terrasse_apres": "p024",     # même toit-terrasse, garages peints en bleu (après)
    "toit_clair_avant": "p025",   # toit d'ardoise délavé, presque blanc (AVANT peinture de toiture), volets verts
    "peinture_toit": "p026",      # le même toit : deux ouvriers peignent, moitié délavée / moitié sombre
    "toit_repeint": "p027",       # le même toit repeint sombre, ouvriers sur échelles (APRÈS)
    "couvreur_toit": "p028",      # maison à lucarne verte, un ouvrier sur le toit, échelle, ciel bleu
    "utilitaire_logo": "p029",    # l'utilitaire PRO&TOIT de 3/4 (logo et liste des métiers lisibles), maisons
    "hangar": "p030",             # hangar : un ouvrier sur l'échelle, un sur le toit, l'utilitaire devant
    "pignon_van_avant": "p031",   # pignon terni, l'utilitaire de dos (numéros et plaque visibles : pas de gros plan)
    "pignon_van_apres": "p032",   # le même pignon repeint
    "noue_ouverte": "p033",       # noue en zinc posée, ardoises déposées, liteaux et isolant : zinguerie en cours
    "noue_finie": "p034",         # la noue en zinc, ardoises reposées autour : zinguerie finie
    "pose_ecran": "p035",         # couvreur qui pose des liteaux sur l'écran sous-toiture, tuiles à côté (réfection)
    "logo_van_37": "p037",        # logo PRO&TOIT sur le capot, maison derrière (échelle)
    "logo_van_38": "p038",        # logo PRO&TOIT sur le capot en gros plan, maison derrière
}
P_ = lambda k: A(f"asset_num/{PH[k]}.jpg", key=PH[k])


def ancre(P):
    """voix ENREGISTRÉE : les numéros de mots changent à chaque prise gardée -> on vise un mot par son texte.
       ix("toiture") = 1re occurrence ; ix("devis", 2) = 2e ; ix("vous", apres=k + 1) = 1re STRICTEMENT après le mot k
       (apres est inclusif). Préfixe accepté au-delà de 4 lettres (« toit » ≠ « toiture » : 4 lettres, exact)."""
    import unicodedata, re
    norm = lambda s: re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
    mots = [norm(w["w"]) for w in P.words]
    # forme sans élision (« l'isolation » -> isolation, « d'où » -> où) : un mot se trouve sous ses deux formes
    nue = [norm(re.sub(r"^(?:l|d|j|n|s|c|m|t|qu|jusqu|lorsqu|puisqu)['’]", "", w["w"].lower())) for w in P.words]
    ok = lambda j, m: any(f == m or (len(m) > 4 and f.startswith(m)) for f in (mots[j], nue[j]))
    def ix(mot, n=1, apres=0, opt=False):
        m = norm(mot); k = apres - 1
        for _ in range(n):
            k = next((j for j in range(k + 1, len(mots)) if ok(j, m)), None)
            if k is None:
                if opt: return None
                raise SystemExit(f"ancre : « {mot} » (n={n}, après {apres}) introuvable dans words.json")
        return k
    return ix


KB = dict(c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07))      # photo : lente avancée
# logo d'angle (logo_coin_light.png, 300 px de large avec son ombre -> ~147 px de haut) : y 306-453 -> étiquette de lieu à 470
PIN_Y, PUCE_Y = 470, 560


def pin_sous_logo(P):
    """étiquette de lieu (P.b(…, pin=…)) posée sous le logo d'angle"""
    orig = P.pin
    P.pin = lambda text, t0, t1, x=72, y=PIN_Y: orig(text, t0, t1, x, y)


def pages_optimales(P):
    """(repris de Maykael / JF Toiture) sous-titres : meilleure découpe en pages par plan (page ≥ 0,42 s, dernier mot visible ≥ 0,25 s,
       jamais de fin de page sur un mot-outil ni un nombre, coupe aux ponctuations, 6 mots au plus, ≤ 26 signes de préférence)."""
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
# Mêmes morceaux que Maykael / JF Toiture (liens durs) ; « Feeling Blue » hors Epidemic : licence à obtenir.
# 15/11 : kit/masquage_mix.py a trouvé 19 mots perdus sous la musique aux niveaux de Maykael (10-12 dB) — « Isigny-sur-Mer » en fin de
# pub sous A Step Ahead (p01, p02, p03), 4 mots de suite sous Lighting Up (p02) -> 15-16 dB sous la voix (doc de musique.py : 14-16)
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 15.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 15.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 16.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 18.0)]   # saxo dans la bande de la voix (marge 250-3k la plus faible)
MUSIQUES = {f"p0{i}": _M for i in range(1, 7)}


# ---- carte de la Manche (img/zone.svg, kit_motion/geo/cartes.py lancé le 14/11 : Manche 50 + Calvados, Orne, Ille-et-Vilaine,
#      Mayenne) : Manche x 223-1017, y 0-1269 -> fenêtre (120, -80, 1000, 1420), 760 px de large, centrée, sous le titre
VB, MW, MX, MY = (120, -80, 1000, 1420), 760, 160, 600
VILLES = [("saintlo", "saint", "saint-lô"), ("granville", "granville", "granville"), ("cherbourg", "cherbourg", "cherbourg"),
          ("isigny", "isigny", "isigny-sur-mer")]


def carte_zone(P, ix, au, fin, chips=()):
    """« Autour de Saint-Lô, Granville, Cherbourg et Isigny-sur-Mer » : la Manche se remplit de turquoise, une épingle par ville
       quand elle est dite. au = mot « autour » ; fin = dernier mot couvert par la carte (dits, montrés par les épingles / puces)."""
    tw = P.tw
    pins = []
    for where, mot, label in VILLES:
        k = ix(mot, apres=au, opt=True)
        if k is None or k > fin:
            raise SystemExit(f"carte_zone : « {mot} » introuvable entre les mots {au} et {fin}")
        pins.append(dict(where=where, t=tw(k), text=label))
    P.c(au, "carte", wipe=True, title=P.rows((au, au + 1, 72), top=440), tmap=tw(au) + 0.05, tzone=tw(au + 1),
        zoneFill=P.theme("or"), mx=MX, chips=list(chips), **P.zone(vb=VB, mw=MW, my=MY, pins=pins))
    P.said(au, fin)


def zone_photo(P, ix, au, src, c0=(0.5, 0.5, 1.0), c1=(0.5, 0.5, 1.07)):
    """« Autour de Saint-Lô, Granville, Cherbourg et Isigny-sur-Mer » (retour v4 Diagonales, règle Maykael : cartes = logo + fin
       seulement) : une RÉALISATION FINIE plein écran, les villes en sous-titres, étiquette « manche » (on ne sait pas où chaque
       photo a été prise : aucun nom de ville posé sur une photo). La carte de la Manche (carte_zone) n'est plus utilisée."""
    gr = ix("granville", apres=au); ch = ix("cherbourg", apres=au)
    P.b(au, src, wipe=True, c0=c0, c1=c1, big={gr, ch}, pin="manche")


def carton_logo(P, ix, cv, fin, cm=None, titre_fin=None):
    """« Cameron, couvreur chez PRO&TOIT » : carton sombre, « CAMERON, COUVREUR » puis le logo. Le prénom n'est JAMAIS une ancre
       (Whisper l'écrit de plusieurs façons) : on vise « couvreur » (cv) et le prénom est le mot d'avant (ou cm donné, ex. « Cameron,
       lui, est couvreur »), affiché « Cameron, ». titre_fin = dernier mot du titre (défaut : « couvreur »)."""
    tw = P.tw; cm = cv - 1 if cm is None else cm; tf = cv if titre_fin is None else titre_fin
    P.sfx("riser", P.t(cm) - 0.05, -5)
    P.c(cm, "logo", wipe=True, dark=True, title=P.rows((cm, tf, 84 if tf - cm < 2 else 72), box={cm}, top=520, text={cm: "Cameron,"}),
        tlogo=tw(tf + 1), nosfx=True, ly=760)
    P.said(cm, fin)


def devis_detaille(P, ix, d0, fin, top=440):
    """« un devis détaillé étape par étape : description des travaux, mise en place du chantier, prix, garanties » : carte coches,
       une ligne par étape quand elle est dite. d0 = 1er mot du titre (« un » / « le »), titre jusqu'au mot avant « description »."""
    tw = P.tw; de = ix("description", apres=d0); mi = ix("mise", apres=de); pr = ix("prix", apres=mi); ga = ix("garanties", apres=pr)
    P.c(d0, "coches", wipe=True, title=P.rows((d0, de - 1, 64), top=top), items=[
        dict(text="description des travaux", ic="document", y=640, h=130, size=40, t=tw(de)),
        dict(text="mise en place du chantier", ic="grue", y=785, h=130, size=40, t=tw(mi)),
        dict(text="prix détaillé", ic="euro", y=930, h=130, size=40, t=tw(pr)),
        dict(text="garanties", ic="bouclier", y=1075, h=130, size=40, t=tw(ga))])
    P.said(de, fin)


def carton_fin(P, ix, rp, btn="Remplir le formulaire"):
    """« Remplissez le formulaire ci-dessous[, suite]. » : logo, zone, phrase, bouton cliqué sur « formulaire »."""
    tw = P.tw; der = len(P.words) - 1; fo = ix("formulaire", apres=rp)
    fin_l1 = min(der, ix("dessous", apres=fo, opt=True) or fo + 1)
    rows = [(rp, fin_l1, 64)] + ([(fin_l1 + 1, der, 56)] if fin_l1 < der else [])
    P.c(rp, "fin", wipe=True, title=P.rows(*rows, box={fo}, top=700), tlogo=tw(rp) - 0.05,
        tbtn=tw(fo), tclick=tw(fo) + 0.6, by=1120 if fin_l1 < der else 1010, ly=380, btn=btn)   # titre sur 5 lignes : bouton plus bas (instantané 14/11)


def aigus(vs, db=6.0, fc=900):
    """15/11 : marge voix / musique mot par mot (même calcul que kit/bandes_mix.py) : beaucoup de mots < 8 dB en 1-3 / 3-8 kHz
       (« Cameron », « PRO&TOIT », « charpente », « produit »…) -> les AIGUS de la musique (> 900 Hz) baissent de 6 dB pendant la parole
       (kit/musicbed : aigus_sous_voix_db, réglage de webserve / Winning du 09/11), pleins dans les pauses."""
    for v in vs.values(): v.update(aigus_sous_voix_db=db, aigus_fc=fc)
    return vs


def sons_sous_voix(P, db=6.0, apres=0.35):
    """15/11 : après la baisse de la musique, les mots encore couverts l'étaient avec les 4 musiques (« remplissez », « Cameron »,
       « PRO&TOIT », « l'eau ») : ce sont les BRUITAGES (whoosh des transitions à -1 dB, riser du logo, clic du bouton) posés sur
       l'attaque d'un mot. Un bruitage qui chevauche la parole (début dans un mot ou dans les `apres` s avant un mot) baisse de `db` ;
       ceux des silences restent pleins."""
    orig = P.sfx
    FORTS = ("whoosh", "sparkle", "click", "pop", "riser", "swoosh")   # bruitages des cartons (logo, fin) : -12 dB sur la parole
    def sfx(name, t, d=0.0):
        parle = any(w["s"] - apres <= t <= w["e"] for w in P.words)
        red = 3 * db if name == "whoosh" else 2 * db if name in FORTS else db   # whoosh de transition : jamais sur un mot (-18 dB)
        return orig(name, t, d - red if parle else d)
    P.sfx = sfx
