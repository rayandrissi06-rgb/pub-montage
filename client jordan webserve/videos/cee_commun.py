"""Pubs CEE / RGE (45-67 min de la session) : une dizaine de pubs complètes au vouvoiement pour une agence d'acquisition qui remplit
   l'agenda d'installateurs RGE (Thomas, Julien, Sofiane ; « plus que 4 places ce mois-ci, cliquez sur En savoir plus »).
   Chaque pub = une liste de morceaux (temps du micro brut, bornes réelles mesurées) ; dernière bonne prise de chaque phrase ;
   phrases toujours entières. Il numérote ses accroches au tournage (« hook 7 », « hook 9 »)."""
PUBS = {
    # 1 — « Votre entreprise pose des solutions éligibles au CEE… » : reconstituée (il refait chaque section à part)
    "c01": [(2854.92, 2860.03, "Votre entreprise pose des solutions éligibles au CEE, mais vos chantiers dépendent encore du bouche à oreille ?"),
            (2873.96, 2879.72, "Thomas, installateur RGE, a mis en place un système d'acquisition. Son premier devis a été signé en 48 heures."),   # 2e prise
            (2881.29, 2888.15, "Julien se réveille avec des rendez-vous déjà qualifiés dans son agenda, adresse et coordonnées comprises. Il n'a plus qu'à faire son devis."),
            (2778.41, 2781.63, "Sofiane vient de nous rejoindre, ses campagnes ne sont pas encore lancées."),   # seule prise entière (la suite « C'est un bien » est coupée)
            (2901.16, 2905.50, "Nous générons les prospects, on les relance, on les qualifie et remplissons votre agenda."),   # 1re prise : la seule entière (la 2e s'arrête sur « votre… », la 3e finit sur un raté et un juron marmonné : « on remplit… rempli, putain ! »)
            (2955.75, 2959.87, "Plus que 4 places ce mois-ci. Si ça t'intéresse, clique sur En savoir plus.")],   # dernière prise
    # 2 — « Un dossier CEE ne se signe pas tout seul… » ; fin refaite à part (« On ouvre 4 places ce mois-ci… », dernière prise)
    # (la prise commence par « Un dossier CEE ne se signe pas tout seul », puis il chuchote « il faut que je le dise mieux, putain »
    #  et recommence à 3007,95 : on part du 2e départ)
    "c02": [(3007.95, 3033.82, "Un dossier CEE ne se signe pas tout seul. Il faut d'abord un client. Thomas, installateur RGE, a signé son premier devis en 48 heures après avoir lancé son système d'acquisition. Julien reçoit chaque matin des rendez-vous qualifiés pour des travaux éligibles aux primes CEE. Sofiane, lui, vient de nous rejoindre, il nous fait confiance et ses campagnes arrivent. Prospects, relance, qualification, agenda, on s'occupe de tout."),
            (3093.97, 3098.12, "On ouvre 4 places ce mois-ci. Clique sur En savoir plus si ça t'intéresse.")],
    # 3 — « 48 heures, c'est le temps qu'a mis Thomas… » (prise entière ; hésitation de 5 s dans « repose … sur », resserrée)
    # pause de 4,6 s en pleine phrase (« repose … sur ») : coupée explicitement (un bruit de bouche faisait garder 1,35 s de silence)
    "c03": [(3219.63, 3235.49, "48 heures, c'est le temps qu'a mis Thomas, installateur RGE, pour signer son premier devis grâce à son nouveau système d'acquisition. Julien, spécialisé en rénovation énergétique, a des rendez-vous qualifiés dans son agenda chaque matin. Sofiane, lui, vient de débuter tout juste avec nous."),
            # « Si votre activité… / si votre activité repose… (pause 3,7 s) / Si votre activité repose sur les primes CEE… » :
            # trois départs, cachés par Whisper (vus au profil fin) -> le 3e seul, d'un seul tenant jusqu'à la fin
            (3243.94, 3253.07, "Si votre activité repose sur les primes CEE, vos chantiers ne devraient pas dépendre du bouche à oreille. Nous prenons 4 entreprises par mois. Clique sur En savoir plus.")],
    # 4 — « Vous maîtrisez les primes CEE… » : le 1er « Seulement 4 places ce mois-ci » (redit aussitôt) est retiré
    "c04": [(3389.40, 3413.42, "Vous maîtrisez les primes CEE, mais qui vous apporte les clients qui vont en profiter ? Julien, en rénovation énergétique, ouvre son agenda chaque matin. Il y retrouve des rendez-vous déjà qualifiés avec adresse et coordonnées. Thomas a signé son premier devis en 48 heures. Sofiane, lui, vient tout juste de nous rejoindre. Nous générons, relançons, qualifions directement les prospects dans votre agenda."),
            (3416.50, 3420.07, "Seulement 4 places ce mois-ci, clique sur En savoir plus si ça t'intéresse.")],
    # 5 — « Dans les CEE, le bouche à oreille vous mène à quelques centaines de milliers d'euros… » : 1re phrase de la 2e prise
    # (la 3e a une pause de 6 s en pleine phrase), puis la 3e prise à partir de « Thomas » (la 2e s'arrête sur un juron)
    "c05": [(3489.86, 3494.72, "Dans les CEE, le bouche à oreille vous mène à quelques centaines de milliers d'euros, pas plus."),
            (3517.38, 3529.74, "Thomas, installateur RGE, a débloqué ça avec un vrai système d'acquisition. Premier devis signé en 48 heures. Julien se déplace uniquement chez des clients déjà qualifiés. Sofiane, lui, vient tout juste de nous faire confiance."),
            # deux reprises cachées par Whisper (vues au profil sonore) : « Nous remplissons votre a… » puis « Nous remplissons votre
            # agenda » ; « Il reste 4 places, cliquez sur ce… » puis « Il reste 4 places. Cliquez sur En savoir plus » -> 2es départs
            (3531.87, 3534.72, "Nous remplissons votre agenda pour que vous choisissiez votre chantier."),
            (3537.94, 3541.45, "Il reste 4 places. Cliquez sur En savoir plus, si ça vous intéresse.")],
    # 6 — « Des leads CEE qui ne décrochent jamais… » (dernière prise entière)
    "c06": [(3691.02, 3714.01, "Des leads CEE qui ne décrochent jamais, déjà revendus à trois autres entreprises ? Arrêtez. Thomas a mis en place un système à lui. 48 heures pour son premier devis signé. Julien, lui, reçoit des rendez-vous qualifiés, pas des contacts sans intérêt. Sofiane démarre tout juste avec nous. On ne vous vend pas des leads, on remplit votre agenda. 4 places ce mois-ci, cliquez sur En savoir plus.")],
    # 7 — « 7h30, vous ouvrez votre agenda… » (« hook 7 »)
    "c07": [(3749.45, 3773.59, "7h30, vous ouvrez votre agenda, 3 rendez-vous CEE déjà qualifiés avec l'adresse du client. C'est le quotidien de Julien en rénovation énergétique. Thomas, installateur RGE, a signé son premier devis en moins de 48 heures. Sofiane vient tout juste de nous rejoindre. Nous générons les prospects, relançons, qualifions et réservons pour vous. Plus que 4 places ce mois-ci, cliquez sur En savoir plus.")],
    # 8 — « Installateur RGE, combien de chantiers CEE pourriez-vous signer… » (2e prise, « je le refais pour avoir une autre prise »)
    "c08": [(3836.74, 3858.68, "Installateur RGE, combien de chantiers CEE pourriez-vous signer par mois avec un flux régulier de demandes qualifiées ? Thomas, premier devis signé en 48 heures. Julien, des rendez-vous qualifiés chaque matin. Sofiane, lancement en cours. Nous construisons ce flux directement dans votre entreprise. Nous n'ouvrons que 4 places ce mois-ci. Cliquez sur En savoir plus.")],
    # 9 — « Si vos chantiers CEE viennent d'une seule source… » (« hook 9 », 3e prise, la seule entière)
    # reprise cachée par Whisper : « Nous générons vos prospects. (1 s) Nous générons vos prospects et vous livrons… » -> 2e départ
    "c09": [(3943.90, 3961.23, "Si vos chantiers CEE viennent d'une seule source, votre entreprise ne vous appartient pas vraiment. Thomas, installateur RGE, a repris la main avec son propre système. Premier devis signé en 48 heures. Julien reçoit des rendez-vous qualifiés dans son agenda. Sofiane, lui, vient tout juste de nous rejoindre."),
            (3964.30, 3970.75, "Nous générons vos prospects et vous livrons des leads qualifiés. 4 places ouvertes ce mois-ci, cliquez sur En savoir plus.")],
    # 10 — « Un de nos clients n'a pas encore de résultat et on vous le dit… »
    "c10": [(4006.80, 4033.99, "Un de nos clients n'a pas encore de résultat et on vous le dit. Sofiane vient de nous rejoindre pour développer son activité CEE. Ses campagnes ne sont pas encore lancées. En revanche, Thomas, installateur RGE, a signé son premier devis en 48 heures et Julien reçoit des rendez-vous qualifiés chaque matin. Prospects, relance, qualification, agenda, on s'occupe de tout. Plus que 4 places ce mois-ci, cliquez sur En savoir plus.")],
}
