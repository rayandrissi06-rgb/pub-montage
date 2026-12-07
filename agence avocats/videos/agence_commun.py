"""Pubs de l'agence d'avocats, scripts 8 à 20 (les 7 premiers ont été montés par un autre monteur) — session du 2026-11-03,
   27:14-63:57. Chaque pub = une liste de morceaux (temps du micro brut = temps de travail/tr/session_large.json, bornes réelles
   mesurées bout par bout : outils/bouts.py) ; dernière bonne prise de chaque phrase ; phrases toujours entières.
   Texte = ce qu'elle DIT (écarts au script gardés : « les leads », « nous prenons que », « votre agenda vide coûte … que vous ne pensez »)."""
PUBS = {
    # 8 — « Avocat, combien d'appels manquez-vous pendant vos rendez-vous ? » (27:21)
    "s08": [(1641.15, 1643.73, "Avocat, combien d'appels manquez-vous pendant vos rendez-vous ?"),
            (1644.55, 1655.85, "18h47. Votre téléphone sonne pendant que vous êtes en rendez-vous. Vous ne décrochez pas, vous vous dites que vous rappellerez demain matin. Mais à 18h52, cette personne a déjà appelé un autre cabinet, qui a répondu."),
            # « Voilà comment un dossier se disparaît » (1656,67) redit aussitôt : 2e prise
            (1659.32, 1660.47, "Voilà comment un dossier disparaît."),
            (1664.18, 1674.30, "Dans notre système, ça n'arrive pas : chaque prospect est contacté rapidement, chaque demande est qualifiée, le besoin et le budget sont vérifiés, et vous ne recevez que les dossiers qui valent votre temps."),
            (1728.10, 1731.48, "Maître Daniel ne rate plus ses appels, parce qu'il n'a plus à les gérer lui-même."),   # 6e et dernière prise
            (1738.95, 1743.64, "Le volume de dossiers est garanti chaque mois. Cliquez ci-dessous pour voir si vous êtes éligible."),
            # faux départ caché « Nous n'accompagne que… » (1744,10, effacé par Whisper) : 2e départ
            (1745.64, 1747.63, "Nous n'accompagnons que 5 avocats par trimestre.")],
    # 9 — « Avocat indépendant, voici exactement comment nous vous apportons des dossiers. » (38:30, après 6 accroches ratées)
    "s09": [(2310.59, 2313.93, "Avocat indépendant, voici exactement comment nous vous apportons des dossiers."),
            (2314.83, 2317.66, "Vous voulez savoir ce qui se passe, concrètement, une fois que vous êtes avec nous ?"),
            (2318.59, 2322.61, "Étape 1 : nous générons des prospects ciblés sur votre spécialité et votre zone."),
            (2325.54, 2327.68, "Étape 2 : nous les contactons directement."),
            (2358.54, 2361.51, "Étape 3 : nous qualifions chaque demande, en posant les bonnes questions."),   # 4e et dernière prise
            (2362.58, 2365.72, "Étape 4 : nous vérifions le besoin réel et le budget disponible."),
            (2368.89, 2373.03, "Étape 5 : nous vous transmettons uniquement les dossiers qui passent tous ces filtres."),   # après « Ah merde, étape 5 »
            (2375.97, 2378.29, "Vous n'intervenez qu'à la fin, pour faire ce que vous faites le mieux."),
            # « Et nous… / nous nous engageons » : trois « nous » de suite s'entendent comme un bégaiement -> « Et nous » retiré
            (2379.28, 2389.13, "Nous nous engageons sur un nombre défini de dossiers chaque mois, avec une garantie. C'est ce que vit Maître Daniel aujourd'hui. Donc cliquez ci-dessous pour voir si vous êtes éligible. 5 avocats par trimestre.")],
    # 10 — « Avocat, sur 100 personnes qui recherchent un avocat, combien signeront vraiment ? » (40:06)
    "s10": [(2406.87, 2410.85, "Avocat, sur 100 personnes qui recherchent un avocat, combien signeront vraiment ?"),
            (2412.01, 2415.93, "Sur 100 personnes qui cherchent un avocat, combien ont vraiment un projet concret ?"),
            (2419.69, 2421.56, "Combien ont le budget pour payer des honoraires ?"),   # 2e prise (la 1re est avalée)
            (2422.26, 2426.33, "Très peu. Et pourtant, la plupart des avocats passent leur temps à répondre à tout le monde."),
            (2430.08, 2438.42, "Notre travail, c'est de faire le tri avant tout. Nous générons les prospects, nous les contactons, nous qualifions leurs demandes, nous vérifions le besoin et le budget,"),
            # « Puis… nous nous transmettons / Puis… nous vous transmettons / Nous… ne vous… » (cachés par Whisper) : 4e départ
            (2443.69, 2446.56, "puis nous ne vous transmettons que ceux qui sont réellement prêts à avancer."),
            (2447.31, 2458.64, "Maître Daniel a repris des soirées entières depuis qu'il ne répond plus aux curieux. Le volume de dossiers qualifiés est garanti chaque mois. Cliquez ci-dessous pour voir si vous êtes éligible. Seulement 5 places par trimestre.")],
    # 11 — « Avocat indépendant, il ne reste plus que 5 places ce trimestre. » : reconstituée — « Avocat indépendant » de la 1re prise
    # (41:40, qui avale ensuite « ce trimestre » : réécoute isolée « …cinq places. ») ; la 2e hésite « il ne reste qu'à… plus que » ;
    # celle de 42:00 bute « Avocat indépendant ? Il nous reste… » puis redit la phrase entière, nette, d'où l'on part jusqu'au bout
    # fin EXACTE dans le creux de 0,10 s avant « Il ne reste » (2501,80) : le prolongement à -62 dB (silence de 0,12 s) l'embarquait
    "s11": [(2500.78, 2501.75, "Avocat indépendant,", {"exact": True, "pre": 0.06, "post": 0.0}),
            # « Cliquez ci-dessus » selon Whisper : même voyelle (formants) que le « ci-dessous » reconnu du script 8 -> « ci-dessous »
            # prise d'un seul tenant coupée à ses pauses : Whisper plaçait les « Et » dans les blancs (tighten refusait)
            (2523.88, 2530.03, "il ne reste plus que 5 places ce trimestre. Ce trimestre, nous ouvrons 5 places. Pas 6, pas 10 : 5."),
            (2530.77, 2541.18, "Et ce n'est pas un argument marketing, c'est la limite pour que chaque avocat reçoive un système vraiment calibré sur sa spécialité, sa zone et ses dossiers idéaux. Maître Daniel a pris l'une de ces places."),
            (2542.57, 2552.07, "Aujourd'hui, notre équipe gère pour lui la génération des prospects, le contact, la qualification, la vérification du besoin et du budget, la transmission des dossiers."),
            (2553.72, 2562.76, "Et tout est garanti. Quand les 5 places sont prises, la liste se ferme jusqu'au trimestre suivant. Cliquez ci-dessous pour voir si vous êtes éligible avant qu'il soit trop tard."),
            (2564.18, 2565.21, "Notre équipe vous contacte.")],   # « notre équipe… » (2563,27) redit aussitôt : 2e départ
    # 12 — « Avocat, voici ce que les agences classiques ne vous diront jamais. » (44:33)
    "s12": [(2673.74, 2676.67, "Avocat, voici ce que les agences classiques ne vous diront jamais."),
            (2679.16, 2692.01, "Ce que les agences classiques ne vous diront pas : elles vendent les leads, et ce qui se passe après, ce n'est plus leur problème. Vous recevez une liste de noms, vous appelez, certains ne répondent pas, d'autres n'ont aucun budget, d'autres ne savent même pas ce qu'ils veulent."),
            (2696.61, 2721.46, "Notre approche est à l'opposé : nous prenons en charge tout le parcours, de la génération à la qualification, en passant par la vérification du besoin et du budget, et nous nous engageons sur un nombre défini de dossiers qualifiés, pas de simples contacts. Si ce n'est pas atteint, notre garantie s'applique. Maître Daniel a connu l'autre modèle, avant de venir nous voir. Cliquez ci-dessous pour voir si vous êtes éligible. 5 avocats par trimestre.")],
    # 13 — « Avocat, arrêtez de répondre à tout le monde. » (45:40) ; elle bute sur « facturé » et reprend à 46:48 sur « Et il rentrait »
    "s13": [(2741.17, 2755.13, "Avocat, arrêtez de répondre à tout le monde. Le jour où Maître Daniel a arrêté de répondre à tout le monde a été le début d'un vrai changement. Avant, il décrochait à chaque demande, il perdait des heures en premiers rendez-vous sans suite,"),
            (2809.33, 2837.97, "et il rentrait épuisé sans avoir facturé grand-chose. Aujourd'hui, notre équipe filtre tout : elle génère les prospects, les contacte, qualifie les demandes, vérifie le besoin et le budget. Il ne rencontre que les clients qui ont un vrai projet et les moyens de payer. Son temps est enfin consacré à ce qui rapporte et ce qui compte. Un nombre défini de dossiers, chaque mois, garanti. Cliquez ci-dessous pour voir si vous êtes éligible. Nous prenons que 5 avocats par trimestre.")],
    # 14 — « Avocat indépendant, votre agenda vide coûte bien plus que vous ne pensez. » (47:40)
    "s14": [(2861.07, 2864.75, "Avocat indépendant, votre agenda vide coûte bien plus que vous ne pensez."),
            # « Il y a un coup… » (2865,66) redit aussitôt : 2e départ
            (2866.79, 2886.35, "Il y a un coût que personne ne calcule : celui du silence. Les mois où votre agenda est vide, ce n'est pas seulement du chiffre d'affaires en moins, c'est de l'angoisse en plus, des décisions prises dans l'urgence, des dossiers acceptés qu'il aurait fallu refuser. Maître Daniel a vécu ça. Puis il a choisi de transformer l'incertitude en système."),
            (2891.85, 2909.92, "Génération des prospects, prise de contact, qualification, vérification du besoin et du budget, transmission : tout est pris en charge par notre équipe, avec un engagement sur le nombre de dossiers et une garantie. Vous retrouverez le luxe de choisir. Cliquez ci-dessous pour voir si vous êtes éligible. 5 places par trimestre.")],
    # 15 — « Avocat, votre valeur n'est pas dans la prospection. » (49:10) ; « Votre cabinet fonctionne… pareil » (2962,0) redit
    # aussitôt : 2e prise ; elle bute ensuite sur « Nous avons construit un système » (49:31-50:05) et reprend à 50:12
    "s15": [(2949.97, 2960.66, "Avocat, votre valeur n'est pas dans la prospection. Un pilote de ligne ne vend pas lui-même les billets. Il ne contrôle pas non plus les valises, ni l'embarquement. Il pilote, parce que c'est là que sa valeur est la plus haute."),
            (2964.34, 2969.66, "Votre cabinet fonctionne pareil : votre valeur, c'est le conseil et la défense, pas la prospection."),
            (3012.82, 3035.66, "Nous avons construit un système pour que vous restiez au poste de pilotage. Nous générons les prospects, nous les contactons, nous qualifions, nous vérifions le besoin et les budgets. Et nous vous transmettons les dossiers prêts à être traités. Garanti par un volume défini chaque mois. Maître Daniel a repris les commandes. Cliquez ci-dessous pour voir si vous êtes éligible. Seulement 5 avocats par trimestre.")],
    # 16 — « Avocat indépendant, et si vous receviez 27 nouveaux dossiers qualifiés le mois prochain ? » (52:22 ; [X] = 27, choisi
    # sur le plateau) ; faux départs cachés « Notre é… notre équipe » (3165,8) et « Et comme vous… / Et comme nous… nous en… » (3177,8)
    "s16": [(3143.23, 3160.86, "Avocat indépendant, et si vous receviez 27 nouveaux dossiers qualifiés le mois prochain ? Tous avec un besoin réel, un projet concret et un budget vérifié. Pas des curieux, pas des dossiers flous : des dossiers qualifiés. C'est ce que notre système apporte à des avocats indépendants comme Maître Daniel."),
            (3167.12, 3176.94, "Notre équipe s'occupe de tout : génération des prospects, prise de contact, qualification, vérification du besoin et du budget, transmission. Vous vous concentrez sur votre métier.", {"debut_exact": True}),
            (3180.17, 3188.87, "Et comme nous nous engageons sur un nombre défini de dossiers chaque mois, vous savez à quoi vous attendre. Cliquez ci-dessous pour voir si vous êtes éligible. 5 places par trimestre, pas plus.", {"debut_exact": True})],
    # 17 — « Avocat, une garantie sans piège, ça existe. » (54:02, 2e prise entière) ; faux départ caché « Nous accompagnons… » (3284,6)
    "s17": [(3242.61, 3260.89, "Avocat, une garantie sans piège, ça existe. Quand on propose une garantie, la première question est toujours la même : où est le piège ? Il n'y en a pas, il y a juste une logique. Nous nous engageons sur un nombre défini de nouveaux dossiers qualifiés chaque mois, et si les résultats prévus ne sont pas atteints, notre garantie s'applique."),
            (3264.66, 3284.16, "C'est donc nous qui portons le risque, pas vous. Si nous prenons cet engagement, c'est parce que notre système a fait ses preuves, avec des avocats comme Maître Daniel. Génération, contact, qualification, vérification du besoin et du budget : tout est maîtrisé. Cliquez ci-dessous pour voir si vous êtes éligible."),
            (3285.58, 3287.60, "Nous accompagnons que 5 avocats par trimestre.", {"debut_exact": True})],
    # 18 — « Avocat indépendant, votre vendredi 17h ressemble à quoi ? » (56:07, 3e prise)
    "s18": [(3367.63, 3387.91, "Avocat indépendant, votre vendredi 17h ressemble à quoi ? Vendredi, 17h. Pour la plupart des avocats indépendants, c'est le moment où l'on se demande si la semaine suivante sera aussi chargée, ou si elle sera creuse. Maître Daniel, lui, a un autre vendredi : il sait que les dossiers qualifiés arriveront, parce que notre équipe travaille pour lui en continu."),
            (3392.72, 3411.86, "Elle génère les prospects, les contacte, qualifie les demandes, vérifie le besoin et le budget, et ne lui transmet que ce qui est prêt. Un week-end sans arrière-pensée, c'est aussi ça, la valeur d'un système. Tout est garanti, avec un volume défini chaque mois. Donc cliquez ci-dessous pour voir si vous êtes éligible. 5 places par trimestre.")],
    # 19 — « Avocat, nous refusons plus de cabinets que nous n'en acceptons. » (58:55) ; « On refuse plus d'avocats… » retiré sur le
    # plateau (« c'est répétitif »)
    "s19": [(3535.88, 3554.19, "Avocat, nous refusons plus de cabinets que nous n'en acceptons. Pourquoi ? Parce qu'un système comme le nôtre ne fonctionne que s'il est calibré avec soin : votre spécialité, votre zone, votre type de client, vos honoraires. Alors nous limitons l'accompagnement à 5 avocats indépendants par trimestre."),
            (3557.89, 3575.98, "Maître Daniel a été sélectionné, et reçoit aujourd'hui des dossiers qualifiés chaque mois : génération des prospects, contact, qualification, vérification du besoin et du budget, transmission, avec un engagement sur le volume et une garantie. Voyons si vous êtes éligible : cliquez ci-dessous, et notre équipe vous contacte.")],
    # 20 (retargeting) — accroche de 61:49 ; corps refait à 63:13 (la prise de 61:49 bute à la fin) ; reprise cachée
    # « Y a-t-il encore une place ? pour vous… » (3826,5) : 2e départ
    "s20": [(3710.04, 3714.03, "Avocat, vous avez déjà vu cette annonce plusieurs fois. Voici pourquoi."),
            (3794.21, 3811.33, "Vous vous posez sûrement trois questions. Est-ce que ça marche vraiment ? Maître Daniel se l'est demandé aussi, et reçoit aujourd'hui des dossiers qualifiés chaque mois. Est-ce que c'est risqué ? Non, parce que nous nous engageons sur un nombre défini de dossiers, avec une garantie. Et est-ce que ça va me prendre du temps ?"),
            (3815.85, 3825.94, "Non, parce que notre équipe s'occupe de tout : génération des prospects, contact, qualification, vérification du besoin et du budget. Il ne reste plus qu'une question."),
            (3829.24, 3836.75, "Y a-t-il encore une place pour vous ce trimestre ? Nous n'en ouvrons que 5. Donc cliquez ci-dessous pour voir si vous êtes éligible, et notre équipe vous contactera.")],
}
