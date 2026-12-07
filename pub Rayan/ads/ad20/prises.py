#!/usr/bin/env python3
"""Pub 20 = webinaire, script 3 « Le piège à arnaque » (pub Rayan/script/webinaire - scripts 1-3.md), rush 0035 (villa de nuit, 17/11).
   Dernière prise complète de chaque phrase (écoutes isolées du 18/11 : pub Rayan/outils/ecoute_0035.log).
   Écarts décidés AU TOURNAGE : « Toi qui as une entreprise dans le BTP, si on t'a déjà vendu des PROSPECTS… », « va énerver beaucoup
   de monde », « tu paies chaque mois, parfois des milliers d'euros », « soit des personnes qui ont demandé six devis, soit ils ne
   répondent jamais », « 10 places seulement », la phrase « Je montre tout en direct » (script : « je montre tout. En direct. »)."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_NUIT = "eq=contrast=1.05:saturation=1.03"          # colorimétrie normale (règle du 07/11) : aucune teinte, aucune vignette
mkedl("pub Rayan/ads/ad20", [
    ("0035", 4.96, 11.16, "Toi qui as une entreprise dans le BTP, si on t'a déjà vendu des prospects qui ne décrochent jamais, écoute bien."),
    ("0035", 16.61, 21.75, "Je suis Rayan, je dirige l'agence Signé, et ce que je vais faire ce samedi va énerver beaucoup de monde."),
    ("0035", 42.13, 44.05, "Dans le bâtiment, tu travailles dur."),
    ("0035", 50.45, 55.24, "Tu es sur les chantiers toute la semaine, et le soir, tu n'as pas le temps de comprendre le marketing."),
    ("0035", 63.08, 68.95, "Alors quand quelqu'un t'appelle en te promettant 20 chantiers par mois, tu y crois, parce que tu as besoin d'y croire."),
    ("0035", 85.11, 89.39, "Résultat : tu signes, tu paies chaque mois, parfois des milliers d'euros."),
    ("0035", 107.60, 113.41, "Les leads arrivent, mais ce sont soit des personnes qui ont demandé six devis, soit ils ne répondent jamais."),
    ("0035", 127.78, 130.89, "Et quand tu te plains, on te dit que ça demande du temps."),
    ("0035", 133.52, 137.61, "Et beaucoup d'artisans que je connais ont perdu des milliers d'euros comme ça."),
    ("0035", 152.49, 157.79, "Alors samedi à 18h, je fais ce que mon secteur redoute : je montre tout en direct."),
    ("0035", 179.65, 184.42, "Comment on génère un vrai chantier signé. Ce que ça coûte réellement, chiffres à l'appui."),
    ("0035", 201.15, 206.73, "Et surtout, les trois questions à poser avant de signer avec n'importe quelle agence, y compris la mienne."),
    ("0035", 216.68, 222.48, "Tu repartiras en sachant exactement ce qui marche, avec ou sans moi. C'est le but."),
    ("0035", 228.24, 234.13, "Je me fais des ennemis, je le sais, mais je préfère ça plutôt que de voir des artisans se faire encore avoir."),
    ("0035", 251.27, 256.94, "Et pour que tu me croies, mes clients seront là. Ils pourront me confirmer ou me contredire devant toi."),
    ("0035", 260.64, 264.46, "C'est gratuit parce que c'est la première fois. Ça ne se reproduira pas."),
    ("0035", 277.50, 281.19, "10 places seulement, pour les entreprises du BTP déjà bien installées."),
    ("0035", 283.64, 286.08, "Candidature en bas, tu as jusqu'à vendredi.", 0.3),
], grades={"0033": G_NUIT, "0034": G_NUIT, "0035": G_NUIT})
