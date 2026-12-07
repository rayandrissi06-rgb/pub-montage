#!/usr/bin/env python3
"""Pub 22 = IMMOBILIER, script 2 « Éducatif », rushes 0030 (accroche corrigée : « 9 mois », au lieu de « 9 fois » dans 0028) + 0028.
   Dernière prise complète de chaque phrase (écoutes isolées du 18/11). Écarts : « environ 9 mois avant de vendre son bien », « Et pour
   être cette agence-là », « On s'occupe littéralement de tout », « C'est exactement ce système que l'on met en place dans votre agence »,
   « Je vous appelle personnellement pour voir comment mettre en place ce système dans votre agence ». CTA : 2e départ de « Cliquez »
   (211,60 ; le 1er, « …si vous voulez être cl- », est retiré). « En d'autres termes » démarre après un claquement de bouche (196,30)."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_JOUR = "eq=contrast=1.04:saturation=1.03"
mkedl("pub Rayan/ads/ad22", [
    ("0030", 9.06, 14.71, "Agent immobilier, un propriétaire réfléchit environ 9 mois avant de vendre son bien."),
    ("0028", 57.09, 63.56, "Et pendant ce temps, il compare les agences. Et celui qui décroche le mandat, c'est souvent celui qui le contacte en premier."),
    ("0028", 90.53, 92.96, "Et pour être cette agence-là, trois choses comptent."),   # 88,67-90,26 = 1er départ raté (« …cette agen- ») : retiré
    ("0028", 95.84, 100.07, "Un message qui parle de sa situation : son quartier, son projet."),
    ("0028", 102.94, 105.67, "Un ciblage précis sur votre zone."),   # 101,70-102,82 = faux départ « Un ci-bla… » (reprise cachée : Whisper étirait « ciblage » sur 1,77 s ; écoute isolée « Ainsi place… ») -> retiré ; claquement de bouche 102,84-102,92, « Un » à 102,97
    ("0028", 107.74, 111.23, "Un formulaire qui qualifie son projet et qui recueille son accord."),
    ("0028", 115.88, 119.29, "C'est exactement ce système que l'on met en place dans votre agence."),   # 113,84-115,44 = faux départ « C'est exactement ce sys… » (reprise cachée : « système » étiré à 1,83 s ; 2e fenêtre « C'est exactement ce système que l'on met en » ; choix forcé +10,6 / +15,1 au-delà de l'a priori) -> retiré ; silence 115,44-115,90, « C'est » à 115,92
    ("0028", 124.60, 127.93, "On s'occupe littéralement de tout, et vous obtenez trois choses :"),   # parole à 124,60 (avant : clics de bouche à 123,86, 124,08, 124,46)
    ("0028", 161.76, 170.72, "une source régulière de propriétaires dans votre ville, des rendez-vous directement dans votre agenda, et des contacts exclusifs, jamais partagés."),
    ("0028", 196.60, 202.50, "En d'autres termes, votre agence devient visible auprès des propriétaires au moment où ils réfléchissent à vendre, pas après."),
    ("0028", 211.60, 216.81, "Cliquez sur « En savoir plus » si vous voulez devenir le premier agent que les propriétaires de votre ville contactent."),
    ("0028", 222.48, 226.50, "Je vous appelle personnellement pour voir comment mettre en place ce système dans votre agence.", 0.3),
], grades={n: G_JOUR for n in ("0027", "0028", "0029", "0030")})
