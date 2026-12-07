"""Choix propres aux pubs TGC Rénovation (Bouches-du-Rhône : rénovation lourde, extension, surélévation ; le logo dit « charpente ·
   couverture · façade ») : photos du client, plans libres de droits (Mixkit, licence « Free » vérifiée plan par plan, dans
   client Rayan/stock/) et musiques.
   Assets du client (« asset/bruno/ », jamais modifiés) : 89 PHOTOS, aucune vidéo. Repérage : analyse/planche_bruno_*.jpg (numéros de
   analyse/planche_bruno.txt) et analyse/g_*.jpg.
   ÉCARTÉES : #062-#064 (« file_0000… .png ») = images retouchées / générées par IA (toit orange irréel, logo incrusté, « avant / après »
   de façade aux deux moitiés identiques) -> jamais comme preuve ; #076, #077, #081-#085, #088 = bulles de légende rouges incrustées ;
   #042-#047 = collages (sauf recadrage d'une moitié) ; #039, #052, #053 = captures d'écran ; #041 = une personne face à l'objectif."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit_motion"))
from compose import A, MK as _MK_STOCK


def MK(i):
    """plan Mixkit du stock commun, vu par un LIEN DUR dans tgc renovation/stock_tgc/ (aucune copie) : le chemin dit « tgc renovation »,
       donc le gardien des priorités classe son décodage au rang de TGC (05/11 : lu dans client Rayan/stock/, le ffmpeg d'un aperçu
       TGC était pris pour le rang 5 et le gardien gelait l'aperçu derrière son propre décodage)"""
    d = _MK_STOCK(i); loc = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stock_tgc", os.path.basename(d["src"]))
    if not os.path.exists(loc):
        os.makedirs(os.path.dirname(loc), exist_ok=True); os.link(d["src"], loc)
    return dict(d, src=loc)

B = "asset/bruno"
PH = {   # photos (orientation EXIF appliquée par ffmpeg) — AV/AP = même bâtiment, même angle ou presque (vérifié en grand)
    # extension / surélévation / maisons livrées
    "ext_avant": f"{B}/20251025_112346.jpg",            # #023 maison avant : véranda vitrée, patio dallé (un homme à droite : cadrer à gauche)
    "ext_apres": f"{B}/20260302_165415.jpg",            # #030 la même : extension enduite blanche, baie coulissante (même patio, mêmes pins)
    "fac_avant": f"{B}/FB_IMG_1774004339744.jpg",       # #031 maison à étage avant : enduit beige sale, vieille pergola (portrait)
    "fac_apres": f"{B}/FB_IMG_1774004344225.jpg",       # #032 la même : enduit blanc, extension au rez-de-chaussée, terrasse, pergola neuve
    "surelev": f"{B}/20230621_111902.jpg",              # #002 surélévation en cours : murs en parpaings et charpente neuve sur la maison
    "surelev_bois": f"{B}/image0000011 (6).jpg",        # #071 poutres neuves posées sur les murs (agrandissement en cours)
    "maison_blanche": f"{B}/Resized_20251014_140246.jpg",   # #049 maison blanche livrée, terrasse béton (portrait)
    "garage_etage": f"{B}/Resized_20251011_152015.jpg",     # #048 garage avec étage au-dessus, livré (portrait)
    "maison_jaune": f"{B}/Resized_20251125_131752.jpg",     # #050 maison provençale jaune, toit et génoise (portrait)
    "maison_jaune2": f"{B}/Resized_20251125_131842.jpg",    # #051 la même, autre angle (portrait)
    "pool_house": f"{B}/IMG_20240113_220316.jpg",       # #034 pool-house neuf : toit en tuiles, terrasse bois (petite : 791×518)
    "ossature_bois": f"{B}/osature bois fini 3.jpg",    # #078 maison à ossature et bardage bois, finie
    "terrasse_toit": f"{B}/20250610_154243.jpg",        # #017 terrasse bois sur le toit, pergola
    "terrasse_bois": f"{B}/terrasse fini 4.jpg",        # #087 terrasse bois finie dans le jardin
    "terrasse_oliviers": f"{B}/terrasse fini 3.jpg",    # #086 allée en bois entre les oliviers (portrait)
    # toitures (avant / pendant / après)
    "toit_avant": f"{B}/20231023_092855.jpg",           # #005 vieille toiture (tuiles moussues), même angle que #006
    "toit_apres": f"{B}/20231103_140502.jpg",           # #006 la même, tuiles neuves
    "village_avant": f"{B}/20230712_090045.jpg",        # #003 toit d'un village perché : moitié ancienne, moitié refaite
    "village_pendant": f"{B}/20230713_094642.jpg",      # #004 le même le lendemain, presque fini (un doigt en haut à gauche : cadrer à droite)
    "toit_velux": f"{B}/20240319_112432.jpg",           # #010 toiture neuve, faîtage, fenêtre de toit
    "toit_velux2": f"{B}/20240319_112436.jpg",          # #011 la même
    "toit_faitage": f"{B}/20240319_112544.jpg",         # #013 faîtage neuf vu de près
    "toit_deux_velux": f"{B}/20250624_122155.jpg",      # #019 toiture neuve, deux fenêtres de toit
    "toit_fini": f"{B}/20250627_104002.jpg",            # #020 toiture neuve, arbres
    "toit_fini2": f"{B}/20250801_141232.jpg",           # #022 toiture neuve, ciel
    "toit_ville": f"{B}/IMG_20250801_144437 (1).jpg",   # #037 toiture neuve, la ville derrière
    "toit_cheminee": f"{B}/toiture fini plus entourage cheminée et faitage.jpg",   # #089 tuiles anciennes reposées, cheminée
    "couvreur": f"{B}/20250722_152303.jpg",             # #021 un couvreur pose les tuiles sur les liteaux (en action, de loin)
    "liteaux": f"{B}/IMG_20250620_152043.jpg",          # #036 écran sous toiture et liteaux neufs
    "toit_ouvert": f"{B}/20240312_142030.jpg",          # #007 toiture déposée : liteaux et isolant à nu (chantier lourd)
    "charpente_neuve": f"{B}/création charpente neuf fini 3.JPG",       # #060 charpente neuve vue de dessous, murs en pierre
    "charpente_neuve2": f"{B}/création de charpente neuf fini 2.JPG",   # #061 la même
    "charpente_isolee": f"{B}/isolation mince sur charpente neuf vue de bas.JPG",   # #074 charpente neuve isolée, vue de dessous
    "indus_avant": f"{B}/Snapchat-1091920420.jpg",      # #054 toiture industrielle en fibrociment, avant (portrait)
    "indus_pendant": f"{B}/Snapchat-1211795937.jpg",    # #055 la même en cours : bac acier posé à moitié (deux ouvriers de dos)
    "indus_apres": f"{B}/Snapchat-1923858132.jpg",      # #057 la même en bac acier neuf (portrait)
    # façades, échafaudages (chantier en cours, équipe présente)
    "echaf_rue": f"{B}/20220310_085310.jpg",            # #001 échafaudage et goulotte à gravats sur une façade de village
    "echaf_maison": f"{B}/20260219_140637.jpg",         # #025 échafaudage sur une maison (contre-plongée)
    "echaf_haut": f"{B}/IMG_3908.JPG",                  # #040 échafaudage de façade sous le ciel (portrait, petite : 516×917)
    "chantier_maison": f"{B}/20250623_123700.jpg",      # #018 maison jaune en travaux de toiture, échelle
    "facade_blanche": f"{B}/20260221_103754.jpg",       # #027 façade blanche refaite, balcon (une voiture rouge en bas : cadrer haut)
    # intérieurs
    "parquet_pose": f"{B}/pose de parquet de versaille en cour.jpg",    # #079 parquet Versailles en pose (portrait)
    "parquet_fini": f"{B}/pose parquet versaille fini.jpg",             # #080 la même pièce finie (portrait)
    "appart_fini": f"{B}/appartement fini 1.jpg",       # #059 grand séjour fini, boiseries, parquet (silhouette au fond)
    "appart_encours": f"{B}/mur et plafond encrasé fini 1.jpg",         # #075 même appartement, murs et plafond refaits, sol protégé
}
P_ = lambda k: A(PH[k], key=k)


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
PIN_Y, PUCE_Y = 466, 556   # logo d'angle TGC : 300 px de large -> 143 de haut (y 306-449) ; l'étiquette de lieu du moteur (y 378) passait
                           # dessous (export p01 du 05/11 : on ne voyait que « hône ») -> étiquette à 466, puces avant / après à 556


def pin_sous_logo(P):
    """étiquette de lieu (P.b(…, pin=…)) posée sous le logo d'angle TGC, plus haut que celui des autres clients"""
    orig = P.pin
    P.pin = lambda text, t0, t1, x=72, y=PIN_Y: orig(text, t0, t1, x, y)


def pages_lisibles(P):
    """sous-titres d'une voix DITE VITE (enregistrement du 05/11) : la pagination du moteur coupe à 4 mots / 21 signes et laisse des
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

# plans Mixkit retenus (licence « Free » revérifiée au téléchargement ; analyse/mixkit/*.jpg) — les autres plans des pubs sont pris
# directement par MK(id) dans plan.py (stock commun, cadrages repris de BT Services)
S = {
    "abandon": MK(2459), "abandon_in": 1.0, "abandon_c0": (0.45, 0.5, 1.0),       # outils et sacs de gravats laissés : le chantier abandonné
    "calendrier": MK(42629), "calendrier_in": 1.0, "calendrier_c0": (0.6, 0.5, 1.0),  # l'agenda sur tablette : « on cale votre date »
    "materiaux": MK(1457), "materiaux_in": 1.0, "materiaux_c0": (0.25, 0.55, 1.0),  # la pile de briques au 1er plan : les matériaux (39696 : panneaux sombres, illisible)
    "accroche3": MK(1440), "accroche3_in": 1.6, "accroche3_c0": (0.5, 0.45, 1.0),  # (pub 03) l'ouvrier regarde la caméra et met son casque (39684 : atelier flou)
    "quartier": MK(939), "quartier_in": 1.0,                                       # (pub 02) un couple qui s'éloigne à pied, en silhouette
    "petite": MK(42119), "petite_in": 1.0, "petite_c0": (0.6, 0.5, 1.0),          # (pub 02, accroche VIDÉO) on fait les cartons : la maison est trop petite
    "cartons": MK(42137), "cartons_in": 1.0,                                       # (pub 02) le carton de déménagement qu'on scelle (plan vertical)
}
# écartés après essai en 9:16 (analyse/mixkit/*.jpg) : 4523 et 4762 (familles sur un canapé : joyeux et spacieux, pas « à l'étroit »),
# pluie / neige (la fin de la pub 02 est sur le carton de fin), billets en dollars, calendriers écrits en anglais
mk = lambda k, **o: dict(src=S[k], inn=S[k + "_in"], c0=S.get(k + "_c0", (0.5, 0.5, 1.0)), **o)   # plan.py : P.b(i, **mk("abandon"))

# musiques : (version, fichier dans musique/, temps fort du morceau en s (kit/music_fit.py), dB sous la voix) ; le temps fort tombe sur le logo
# mêmes morceaux que BT Services / Maisons de Demain / T&T (Epidemic) ; « Feeling Blue » (Diagonales) hors Epidemic : licence à obtenir
_M = [("penthouseview", "ES_Penthouse View - Rymdklang Soundtracks.wav", 102.70, 11.0),
      ("astepahead", "ES_A Step Ahead - Experia.wav", 108.60, 10.0),
      ("lightingupmyspace", "ES_Lighting Up My Space (Instrumental Version) - Mindme.wav", 61.70, 12.0),
      ("feelingblue", "REF_Feeling Blue (Echo Sax, boucle 3 min) - Caleb Arredondo.wav", 70.051, 11.0)]
MUSIQUES = {"p01": _M, "p02": _M, "p03": _M}
