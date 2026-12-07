#!/usr/bin/env python3
"""Pub 19 = webinaire, script 2 « La seule fois » (pub Rayan/script/webinaire - scripts 1-3.md), rush 0034 (villa de nuit, 17/11).
   Dernière prise complète de chaque phrase (écoutes isolées du 18/11 : pub Rayan/outils/ecoute_0034.log).
   Écarts décidés AU TOURNAGE : « pas un DIRECT qui s'arrête… » (l'équipe : « masterclass, ça ne veut rien dire »), « trois chantiers
   par mois » (pas 8), « Mais je vais le faire quand même », « des entreprises de rénovation et de construction neuve » (toiture pas
   dite), « pas de rediffusion » (= pas de replay)."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_NUIT = "eq=contrast=1.05:saturation=1.03"          # colorimétrie normale (règle du 07/11) : aucune teinte, aucune vignette
mkedl("pub Rayan/ads/ad19", [
    ("0034", 4.12, 6.77, "Artisans, patrons du BTP, écoutez-moi."),
    ("0034", 8.10, 10.53, "Moi, c'est Rayan, dirigeant de l'agence Signé."),
    ("0034", 17.51, 21.21, "Ce que je fais samedi, je ne le ferai qu'une seule fois. Et ça va m'attirer des ennemis."),
    ("0034", 29.50, 33.93, "Mon système de génération de chantiers pour le BTP, je le vends à partir de 3 000 euros."),
    ("0034", 40.70, 44.56, "Et samedi à 18h, je le donne gratuitement, en entier."),
    ("0034", 70.95, 75.30, "Pas un extrait, pas un direct qui s'arrête au moment où ça devient intéressant."),
    ("0034", 114.86, 119.79, "Le système complet : la pub, le tunnel, le tri des demandes, le suivi et le devis."),
    ("0034", 122.83, 126.51, "Tout ce qui fait qu'une entreprise peut signer trois chantiers par mois."),
    ("0034", 131.86, 135.29, "Et je n'ai jamais vu quelqu'un faire ça dans le monde francophone."),
    ("0034", 146.99, 151.08, "Et je sais pourquoi : parce que ça met toute la profession face à ses pratiques."),
    ("0034", 154.36, 158.04, "Quand tu montres comment ça marche vraiment, tu ne peux plus vendre du rêve."),
    ("0034", 161.68, 166.69, "Donc oui, je m'attire des ennemis. J'ai pesé le pour et le contre. Mais je vais le faire quand même."),
    ("0034", 173.61, 177.59, "Mes clients seront présents, des entreprises de rénovation et de construction neuve."),
    ("0034", 182.79, 186.00, "Ils diront ce que le système leur a vraiment apporté."),
    ("0034", 193.44, 197.64, "Et je limite à 10 entreprises. Pas 11, pas 50 : 10."),
    ("0034", 242.65, 248.04, "Pourquoi ? Parce que je veux répondre à chacun en direct et regarder leur situation une par une."),
    ("0034", 259.75, 263.18, "C'est gratuit aujourd'hui, c'est la première fois, et c'est la dernière."),
    ("0034", 266.24, 268.48, "Pas de deuxième session, pas de rediffusion."),
    ("0034", 278.98, 284.45, "Donc si tu as une entreprise dans le BTP bien établie, avec de bons avis, candidate dès maintenant."),
    ("0034", 287.57, 289.95, "Dès que j'ai mes 10 profils, c'est fermé.", 0.3),
], grades={"0033": G_NUIT, "0034": G_NUIT, "0035": G_NUIT})
