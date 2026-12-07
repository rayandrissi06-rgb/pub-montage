"""Script 1 — « par où commencer quand tu pars de zéro » : le corps est commun, une vidéo par accroche.
   Temps = transcription (micro brut), bornes RÉELLES de la parole mesurées par kit_jordan/coupes.mesure().
   Chaque morceau est un passage entier, isolé par plusieurs secondes de silence (jamais une phrase coupée)."""
ACCROCHES = {
    # dernière bonne prise de chaque accroche
    "A": (139.52, 146.51, "Si je devais lancer ma première boutique aujourd'hui avec ce que j'ai appris en plus de 8 ans d'expérience en e-commerce, voilà dans quel ordre je commencerais."),
    "B": (205.04, 210.72, "Tu ne sais pas quoi vendre, tu n'as jamais créé de boutique et tu ne connais rien à la publicité. Regarde comment on va organiser ton démarrage."),
    "C": (268.63, 274.39, "Plus de 8 ans d'expérience en e-commerce, ça m'a appris à construire un plan et des process précis. Et tout commence par ces trois étapes."),
    "D": (296.58, 305.86, "J'ai généré plusieurs millions d'euros de chiffre d'affaires en e-commerce et si je devais recommencer aujourd'hui sans produit, sans boutique et sans aucune connaissance, voilà comment je m'y prendrais."),
}
# écartée : « Ce que tu vois là, c'est le plan… » (93,2 s) — elle montre un document (le plan) qu'on n'a pas.
# écartée : « J'ai créé deux marques à succès. Aujourd'hui, si tu veux… » (387,6 s) — inachevée.
CORPS = [
    (420.86, 427.09, "Pour lancer ta boutique, il faut trois choses. Un produit qui répond à une demande, une boutique qui donne envie d'acheter et des clients intéressés."),
    (439.39, 445.30, "Ces étapes, je les ai réunies dans un plan issu de plus de 8 ans d'e-commerce. Quoi faire, dans quel ordre et quoi vérifier ?"),
    (462.35, 468.79, "Parce que trouver un bon produit, c'est facile à dire, mais quand tu débutes, comment tu le reconnais et comment tu sais si tu fais le bon choix ?"),
    (490.56, 497.57, "L'objectif, c'est que tu puisses enfin construire ta boutique et comprendre tes décisions au lieu de rester bloqué sur par où commencer, quoi faire."),
    (534.58, 542.28, "Si tu veux avancer sur ton projet, réserve un appel via le lien. On regarde la situation, tes blocages et les premières étapes à poser et on voit si je peux t'accompagner."),
]
