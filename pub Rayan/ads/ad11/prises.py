#!/usr/bin/env python3
"""Pub 11 = variante 5 du script du 27/10 (« Aux entreprises du BTP qui font 500 000 € de CA minimum par an »).
   Tournée le 21/10 sur la terrasse du chantier (rush 0236, polo noir). Les preuves ne sont pas retournées (Rayan au tournage :
   « la preuve je la redis pas, c'est la même à chaque fois ») : prises des anciens rushes (T&T et Infiniment Bleu au porche 0082,
   New Home dehors 0093). Bornes = début et fin RÉELS de la parole (kit/takes.py). Lancer depuis la racine du projet."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_TERRASSE = "curves=all='0/0 0.17/0.03 0.33/0.24 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.38,colorbalance=rs=0.04:bs=-0.03:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.6"
mkedl("pub Rayan/ads/ad11", [
    ("0236", 29.87, 33.90, "Aux entreprises du BTP qui font minimum 500 000 euros de chiffre d'affaires annuel."),
    ("0236", 93.03, 97.97, "Combien de chantiers qualifiés pourriez-vous signer en plus chaque mois si vous aviez un flux de demandes régulier ?"),
    ("0236", 103.41, 107.33, "À ce niveau, dépendre du bouche-à-oreille, c'est subir les creux entre deux gros chantiers."),
    ("0236", 111.16, 115.54, "Chez Signé, on installe directement dans votre entreprise un système pour que cela change complètement."),
    ("0236", 119.80, 123.12, "Et vous n'avez pas à me croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement."),
    ("0082", 258.79, 269.67, "Par exemple, chez T&T Construction, on a apporté 5 demandes de construction de maison neuve, 8 demandes de rénovation complète, et tout ça en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi."),
    ("0082", 311.25, 318.09, "Ah oui, et aussi, Infiniment Bleu, qui a reçu 30 demandes de devis en seulement un mois de campagne et a signé son premier chantier en moins de deux semaines."),
    ("0093", 72.21, 75.16, "Et chez New Home, plus d'un million d'euros de projets générés."),
    ("0236", 332.68, 336.41, "Cliquez sur En savoir plus et on regarde ensemble ce que cela donnerait pour votre entreprise.", 0.3),
], grades={"0236": G_TERRASSE, "0237": G_TERRASSE, "0239": G_TERRASSE})
