#!/usr/bin/env python3
"""Pub 11 B = variante 5 au plus près du script (demande du 28/10 : « respecte exactement le script », « utilise les nouvelles
   preuves ») : preuves dans l'ordre du script — Infiniment Bleu (0082, sans le « Ah oui, et aussi » : le script commence par le nom),
   New Home NOUVELLE prise du 21/10 (0236 « Plus d'un million… c'est ce qu'on a apporté à New Home »), T&T (0085, seule prise
   « Chez T&T Construction… » en t-shirt noir). La pub 11 (v2) reste telle quelle."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_TERRASSE = "curves=all='0/0 0.17/0.03 0.33/0.24 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.38,colorbalance=rs=0.04:bs=-0.03:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.6"
mkedl("pub Rayan/ads/ad11b", [
    ("0236", 29.87, 33.90, "Aux entreprises du BTP qui font minimum 500 000 euros de chiffre d'affaires annuel."),
    ("0236", 93.03, 97.97, "Combien de chantiers qualifiés pourriez-vous signer en plus chaque mois si vous aviez un flux de demandes régulier ?"),
    ("0236", 103.41, 107.33, "À ce niveau, dépendre du bouche-à-oreille, c'est subir les creux entre deux gros chantiers."),
    ("0236", 111.16, 115.54, "Chez Signé, on installe directement dans votre entreprise un système pour que cela change complètement."),
    ("0236", 119.80, 123.12, "Et vous n'avez pas à me croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement."),
    ("0082", 312.13, 318.09, "Infiniment Bleu, qui a reçu 30 demandes de devis en seulement un mois de campagne et a signé son premier chantier en moins de deux semaines."),
    ("0236", 277.00, 280.29, "Plus d'un million d'euros de projets de rénovation haut de gamme en quelques semaines."),
    ("0236", 282.44, 286.99, "C'est ce qu'on a apporté à New Home, une entreprise de rénovation et construction haut de gamme sur la Côte d'Azur."),
    ("0085", 133.90, 143.34, "Chez T&T Construction, on a apporté 5 demandes de construction de maison neuve et 8 demandes de rénovation complète en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi."),
    ("0236", 332.68, 336.41, "Cliquez sur En savoir plus et on regarde ensemble ce que cela donnerait pour votre entreprise.", 0.3),
], grades={"0236": G_TERRASSE, "0237": G_TERRASSE, "0239": G_TERRASSE})
