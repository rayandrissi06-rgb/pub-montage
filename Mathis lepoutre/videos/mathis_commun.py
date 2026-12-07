"""Pubs de Mathis Lepoutre (couvreurs) — session du 2026-11-03 (43 min). Chaque pub = une liste de morceaux (temps du MICRO BRUT =
   temps de travail/tr/session_large.json ; bornes réelles mesurées bout par bout : outils/bouts.py -> travail/derush/bouts.txt) ;
   consigne de Mathis : garder le 2e passage / la dernière prise ; phrases toujours entières. Texte = ce qu'il DIT.
   Morceau de témoignage : {"src": "lenny" | "steve"} -> temps dans la vidéo du client (travail/temoins/<nom>.wav, même horloge que
   « ressource/ADS Podcast Studio/… »), image = la vidéo du client.
   La PREUVE (Lenny, Steve, Ménard) est la même dans les trois pubs : elle suit « voici ce que ça rapporte »."""

# preuve : Lenny 1re lecture (la seule qui dit « 72 650 € » ; les suivantes : « plus de 72 000 », « 72 000 ») ; Steve et Ménard :
# dernière lecture (40:26) ; témoignages : phrases entières
PREUVE = [
    (1088.79, 1094.83, "Lenny, patron de Pruvost Couverture à Marseille : 72 650 euros de chantiers signés en un mois."),
    # bornes au son réel (profil de travail/audio/lenny.wav : silence 1,92-2,44, fin de « chantiers » à 8,00 ; Whisper : 2,16-7,88)
    (2.44, 8.02, "Ça fait trois semaines que je travaille avec Mathis. Vous voyez bien, on est encore sur un toit. Il nous a rapporté déjà pas mal de chantiers.",
     {"src": "lenny", "pre": 0.06, "post": 0.08}),
    (2447.40, 2453.23, "Steve, de chez Toitures 84, a généré 31 000 euros de chantiers en 19 jours avec notre système."),
    # bornes au son réel (fond de la voiture -42 dB) vérifiées par écoute isolée (2026-11-04) : le « S » de « Sur » dès ~12,0 (partie de
    # 12,16 la transcription entend « c'est ») ; « clients » finit à 14,86 (sa fin « -ents » après un creux à 14,5 : une coupe à 14,58
    # la mangeait) ; un seul « pour », à 15,60 (pause de 0,75 s ramenée à ~0,2 s) ; pause de 0,95 s avant « entretien » ramenée à ~0,2 s
    (12.02, 14.88, "Sur ces un mois, il m'a ramené 24 clients", {"src": "steve", "pre": 0.04, "post": 0.04}),
    (15.60, 19.00, "pour la couverture, pour la réfection de toiture, changement, réparation,", {"src": "steve", "pre": 0.02, "post": 0.04}),
    (19.94, 21.30, "entretien.", {"src": "steve", "pre": 0.04, "post": 0.06}),
    (2455.25, 2459.45, "Ménard Couverture : plus de 38 000 euros de chantiers signés dès le premier mois."),
]

PUBS = {
    # 1 — « Couvreur, soyons honnêtes » : 2e passage (20:07-24:13) ; « 3 places seulement, audit gratuit » n'est dit qu'au 1er passage
    "p1": [
        # 4e départ de l'accroche (les trois d'avant butent), d'un seul tenant jusqu'à « ne signent jamais »
        # fin EXACTE après « jamais » (1282,46) : le prolongement à -62 dB embarquait le « et… » abandonné (1283,16)
        (1265.49, 1282.50, "Couvreur, soyons honnêtes : les tempêtes passent, les devis s'accumulent, mais le cash n'arrive pas toujours. Vous le savez mieux que personne : après un épisode de vent ou de grêle, le téléphone sonne, les demandes affluent et vous passez des heures à chiffrer. Puis la moitié des devis ne signent jamais,",
         {"exact": True, "pre": 0.06, "post": 0.04}),
        # reprise cachée « et les mois creux… reviennent » (1283,12-1284,55, effacée par Whisper) : 2e départ après 0,32 s de silence
        # fin exacte après « même » (1286,46) : faux départ « Le… » à 1286,94
        (1284.89, 1286.50, "et les mois creux reviennent quand même.", {"exact": True, "pre": 0.06, "post": 0.0}),
        # fin exacte après la traîne de « derrière » (1331,62) : un souffle suivait (1332,0)
        (1327.76, 1331.62, "Le problème, ce n'est pas votre savoir-faire, c'est qu'il manque un système derrière.", {"exact": True, "pre": 0.06, "post": 0.0}),
        (1334.50, 1340.40, "Nous ne vous envoyons pas des prospects. On met en place un système qui transforme la demande locale en chiffre d'affaires réel."),
        (1372.57, 1376.42, "Publicité, appel, relance, organisation."),                              # 4e et dernière prise
        (1381.10, 1387.13, "On gère tout pour que votre calendrier se remplisse de visites qualifiées. Et quand c'est bien fait, voici ce que ça rapporte."),
        "PREUVE",
        # « Je ne vends pas de rêve… débutant, » puis il bute (« je ne peux pas vous garantir de transformer mes visites ») et reprend
        # à 1427,54 : fin exacte dans le silence de 0,17 s après « débutant » (1421,92-1422,10)
        (1409.78, 1421.92, "Soyons clairs : je ne cherche pas des profils qui démarrent de zéro. Je cherche de belles entreprises de toiture, déjà bien installées, avec un bon service et une bonne expertise commerciale. Je ne vends pas de rêve. Si vous êtes encore au stade de débutant,",
         {"exact": True, "pre": 0.06, "post": 0.04}),
        (1427.54, 1435.00, "je ne peux pas vous garantir de transformer mes visites en chantiers signés, et encore moins de garantir la qualité d'un chantier que je ne réalise pas."),
        (1449.41, 1453.47, "Si vous pensez être ce profil, remplissez le formulaire ci-dessous et on en discute."),   # 2e prise
        (293.56, 295.50, "3 places seulement, audit gratuit.", {"exact": True, "pre": 0.06, "post": 0.04}),   # 1er passage (4:53) : seule fois où il le dit pour cette pub ; souffle à 296,0 laissé dehors
    ],
    # 2 — « Votre carnet de devis est plein ? » : dernière reprise, faite après les réels (35:24-37:50), « bien faite » selon Mathis
    "p2": [
        (2132.60, 2136.13, "Votre carnet de devis est plein ? Alors pourquoi votre trésorerie ne l'est pas ?"),   # 2e prise
        (2139.10, 2149.02, "Beaucoup de couvreurs vivent la même chose : des devis envoyés partout, des clients qui disent « on vous rappelle », et un chiffre d'affaires qui fait le yo-yo selon la météo et le bouche-à-oreille."),
        (2151.43, 2153.19, "Ce n'est pas un problème de compétences."),
        # « c'est un problème de système. Sans méthode pour capter la demande locale… » : 4 départs ratés (2153-2183), le 5e va au bout
        (2186.04, 2195.20, "C'est un problème de système. Sans méthode pour capter la demande locale, la relancer et la convertir, on subit son activité au lieu de la piloter."),
        (2196.55, 2208.84, "C'est exactement ce qu'on met en place : la publicité, les relances, la prise de rendez-vous, l'organisation. Vous n'avez plus à courir après les demandes : elles arrivent déjà qualifiées dans votre calendrier."),
        (2215.40, 2217.10, "Ce que ça donne quand c'est bien fait."),
        "PREUVE",
        (2219.33, 2229.51, "Je veux être honnête avec vous : je ne travaille pas avec tout le monde. Je cherche des entreprises de toiture déjà solides, avec une vraie expertise commerciale et un service capable d'absorber la demande."),
        (2248.80, 2256.10, "Je ne vends pas du rêve. Si vous débutez, je ne pourrai pas vous garantir de signer les visites que je génère, ni la qualité des chantiers."),   # 3e prise
        (2257.07, 2262.50, "Si c'est votre profil, remplissez le formulaire ci-dessous. 3 places disponibles, audit gratuit."),
    ],
    # 3 — « Cette pub n'est pas pour les couvreurs qui débutent » : un seul passage (12:55-18:00), dernières bonnes prises
    "p3": [
        (810.35, 825.19, "Cette pub n'est pas pour les couvreurs qui débutent. Elle est pour ceux qui ont déjà une vraie entreprise. Si vous avez des équipes, un savoir-faire reconnu et un service qui tient la route, mais que votre activité dépend encore des tempêtes, du bouche-à-oreille et de la chance, lisez la suite."),
        (854.58, 856.97, "Je ne vous enverrai pas une liste de prospects à trier."),                 # 3e prise
        (935.28, 943.56, "Je vous installe un système complet qui transforme la demande locale en chiffre d'affaires réel : publicité, relance, appel, organisation."),
        (959.02, 962.35, "On s'occupe de tout, vous vous concentrez sur ce que vous faites de mieux."),
        (974.06, 976.52, "Quand le système tourne, voici ce que ça rapporte."),                     # dernière prise
        "PREUVE",
        # « Avant d'aller plus loin, » (991,27) redit aussitôt : 2e départ
        (994.52, 1003.42, "Avant d'aller plus loin, une précision : je cherche de belles entreprises de toiture, déjà bien installées, avec une bonne expertise commerciale. Je ne promets pas de miracle."),
        (1011.86, 1019.35, "Si vous êtes encore au stade de la création, je ne peux pas vous garantir que vous transformerez mes visites en chantiers, ni que le travail sera bien fait."),
        (1038.10, 1041.89, "Si vous vous reconnaissez, remplissez le formulaire ci-dessous et on en discute."),   # dernière prise
        (1075.88, 1079.08, "3 places disponibles par mois. Audit gratuit."),                           # après « On libère 3 places unies » raté
    ],
}
