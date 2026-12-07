#!/usr/bin/env python3
"""Pub 13 = variante 7 du script du 27/10 (« Plus d'un million d'euros de projets de rénovation haut de gamme en quelques semaines.
   C'est ce qu'on a apporté à New Home »). Terrasse du chantier (rush 0236, polo noir). Preuves des anciens rushes : T&T (dehors 0093,
   « Le résultat, chez T&T… »), Infiniment Bleu (porche 0082). Méthode et bouton : 0236. Lancer depuis la racine du projet."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_TERRASSE = "curves=all='0/0 0.17/0.03 0.33/0.24 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.38,colorbalance=rs=0.04:bs=-0.03:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.6"
mkedl("pub Rayan/ads/ad13", [
    ("0236", 277.00, 280.29, "Plus d'un million d'euros de projets de rénovation haut de gamme en quelques semaines."),
    ("0236", 282.44, 286.99, "C'est ce qu'on a apporté à New Home, une entreprise de rénovation et construction haut de gamme sur la Côte d'Azur."),
    ("0236", 302.33, 306.16, "Si vous dirigez une entreprise du BTP à minimum 500 000 euros de chiffre d'affaires par an,"),
    ("0236", 310.20, 316.37, "et que vos chantiers dépendent encore du bouche-à-oreille, on installe un système directement dans votre entreprise pour que cela change radicalement."),
    ("0093", 38.67, 48.64, "Le résultat, chez T&T Construction, on a pu générer 8 demandes de rénovation complète et 5 demandes de construction de maison neuve en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi."),
    ("0082", 311.25, 318.09, "Ah oui, et aussi, Infiniment Bleu, qui a reçu 30 demandes de devis en seulement un mois de campagne et a signé son premier chantier en moins de deux semaines."),
    ("0236", 325.91, 330.87, "Ce n'est pas de la chance ni du hasard, c'est une méthode qu'on applique à chaque entreprise du bâtiment qu'on accompagne."),
    ("0236", 332.68, 336.41, "Cliquez sur En savoir plus et on regarde ensemble ce que cela donnerait pour votre entreprise.", 0.3),
], grades={"0236": G_TERRASSE, "0237": G_TERRASSE, "0239": G_TERRASSE})
# 302.33 et non 301.28 : « Si vous dirigez… » (301.28-302.10) est un faux départ, recommencé aussitôt (bouts transcrits seuls, 27/10).
