#!/usr/bin/env python3
"""Pub 18 = webinaire, script 1 « L'exposition » (pub Rayan/script/webinaire - scripts 1-3.md), rush 0033 (villa de nuit, 17/11).
   Dernière prise complète de chaque phrase (takes.py + écoutes isolées du 18/11, journal pub Rayan/outils/takes_0033.log).
   Écarts au script, décidés AU TOURNAGE : « 3 chantiers signés par mois » (l'équipe a jugé « 8 » mensonger), « heure française »
   retiré (« ça n'a rien à dire heure française »), « ou de toiture » pas dit, « ne m'adresseront même plus la parole »,
   « tu pourras leur poser les questions », « Une seule session, pas de deuxième chance » = reprise de « … pas deux »."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_NUIT = "eq=contrast=1.05:saturation=1.03"          # colorimétrie normale (règle du 07/11) : aucune teinte, aucune vignette
mkedl("pub Rayan/ads/ad18", [
    ("0033", 44.26, 53.36, "Si tu es dans le BTP, ça te concerne. Moi, c'est Rayan, je dirige l'agence Signé. Et après ce samedi, beaucoup de gens de mon secteur ne m'adresseront même plus la parole."),
    ("0033", 68.02, 71.18, "Je vais te dire ce que personne dans mon métier ne veut que tu saches."),
    ("0033", 90.74, 97.00, "Aujourd'hui, un artisan, un patron de boîte de construction ou de rénovation reçoit des appels toutes les semaines."),
    ("0033", 100.92, 103.59, "« On vous garantit des chantiers. » « On vous envoie des leads. »"),
    ("0033", 113.67, 115.60, "Et qu'est-ce qui se passe ? Tu paies."),
    ("0033", 135.97, 141.85, "Les leads sont partagés avec 4 ou 5 concurrents, personne ne décroche et tu es engagé 12 mois."),
    ("0033", 151.06, 154.51, "Et pendant ce temps, ces agences gardent leur méthode secrète."),
    ("0033", 156.86, 160.01, "Parce que si tu la comprenais, tu n'aurais plus besoin d'elles."),
    ("0033", 198.98, 202.26, "Samedi à 18h, je fais l'inverse : j'ouvre tout."),
    ("0033", 235.19, 241.69, "Le système complet que je vends à partir de 3 000 euros à mes clients, et qui génère en moyenne 3 chantiers signés par mois."),
    ("0033", 323.46, 330.47, "Comment on fait les publicités, comment on qualifie les demandes, comment on prend les rendez-vous et comment on relance les devis qui traînent."),
    ("0033", 333.20, 335.99, "Étape par étape, en direct, sans rien cacher."),
    ("0033", 350.59, 358.31, "Et je ne te demande pas de me croire sur parole. Des chefs d'entreprise du BTP qui ont ce système et qui l'utilisent seront présents pendant le live."),
    ("0033", 375.35, 380.75, "Ils donneront leurs vrais chiffres, les bons comme les moins bons, et tu pourras leur poser les questions directement."),
    ("0033", 397.48, 402.23, "Et je sais exactement ce que cela va me coûter. Des agences vont m'en vouloir."),
    ("0033", 405.44, 408.85, "On va me dire que je casse le marché. Et puis c'est vrai, je le casse."),
    ("0033", 413.37, 418.34, "Parce qu'un marché qui repose sur l'ignorance de ses clients mérite d'être cassé."),
    ("0033", 442.21, 446.66, "Et écoute bien : c'est gratuit parce que c'est la première fois. Et ça ne se reproduira pas."),
    ("0033", 450.85, 452.96, "Une seule session, pas de deuxième chance."),
    ("0033", 455.70, 459.39, "Je prends 10 entreprises du BTP, pas une de plus."),
    ("0033", 462.53, 465.49, "Et il faut être une boîte bien établie, avec de bons avis."),
    # « Clique sur le lien, remplis la candidature » : « candidature » avalé (seule prise) ET la coupe avant « remplis » tranche le son
    # (garde-fou BLOQUANT, 18/11) -> phrase retirée en entier ; l'appel à l'action passe par le bouton animé « CANDIDATER ».   # « remplis la candid… » avalé (0,3 s pour 4 syllabes, seule prise) : coupé avant « remplis »
    ("0033", 477.43, 482.10, "Je valide les profils ce week-end. Si tu lis ça, il reste peut-être encore une place.", 0.3),
], grades={"0033": G_NUIT, "0034": G_NUIT, "0035": G_NUIT})
