"""Script 3 — les objections du salarié -> l'histoire d'un client commercial passé à plus de 5 000 €/mois en 5 mois.
   Chaque accroche est une objection dite à la 1re personne ; le corps commence par « Est-ce que tu crois que c'était plus évident pour lui ? »."""
ACCROCHES = {
    "A": (1018.91, 1022.69, "Je travaille toute la semaine, je n'y connais rien, l'e-commerce c'est pas pour moi."),
    "B": (1043.07, 1047.14, "Je n'ai jamais créé de site. Je ne saurais même pas quoi vendre. Je pars de trop loin."),
    "C": (1055.62, 1060.01, "J'aimerais me lancer mais avec mon boulot et tout ce que j'ai à gérer, je ne vois pas comment je peux faire."),
    "D": (1091.65, 1095.86, "Mais ceux qui réussissent en e-commerce, ils connaissent déjà tout ça. Moi, je n'ai aucune expérience."),
}
# écartées : 1032,9 s (« J'ai… Je refais le hook ») ; 1078,1 s (début de la phrase D, reprise juste après)
CORPS = [
    (1117.72, 1119.54, "Est-ce que tu crois que c'était plus évident pour lui ?"),
    (1149.34, 1158.40, "Il était commercial avec ses clients et ses déplacements à gérer. Il n'avait jamais créé de site. Son doute, comment se lancer sans rien y connaître, ni savoir par où commencer ?"),
    (1300.91, 1312.20, "Ensemble, on a commencé par faire une recherche produit qui répond à de nombreux critères, puis on a monté sa boutique. En 5 mois, il est passé de commercial à avoir une boutique rentable à plus de 5000 euros par mois net."),   # 3e prise
    (1379.06, 1388.27, "Ce qui l'a débloqué, c'est d'avoir un plan précis et d'être accompagné à chaque étape. Il a appris à tester et corriger en s'appuyant sur mon plan construit en plus de 8 ans d'expérience en e-commerce."),   # prise après le « Putain ! »
    (1404.14, 1412.60, "Si tu te reconnais dans son point de départ, réserve un appel, on regarde ta situation, ce qui te bloque et la première étape pour avancer et on voit si je peux t'accompagner."),
]
