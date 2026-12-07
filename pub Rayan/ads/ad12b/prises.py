#!/usr/bin/env python3
"""Pub 12 B = variante 6 au plus près du script (28/10) : preuves dans l'ordre du script — New Home NOUVELLE prise du 21/10 (0236),
   Infiniment Bleu (0082, « Ah oui, et aussi » gardé : il vient en 2e), T&T (0085 « Chez T&T Construction… »). La pub 12 (v2) reste."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_TERRASSE = "curves=all='0/0 0.17/0.03 0.33/0.24 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.38,colorbalance=rs=0.04:bs=-0.03:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.6"
mkedl("pub Rayan/ads/ad12b", [
    ("0236", 135.57, 139.83, "Vous dirigez une entreprise du BTP qui fait déjà au minimum 500 000 euros de chiffre d'affaires par an ?"),
    ("0236", 143.54, 146.22, "Alors vous savez très bien que le bouche-à-oreille a un plafond."),
    ("0236", 167.17, 171.82, "C'est bien, il vous a amené jusqu'ici, mais il ne vous fera pas passer au niveau supérieur."),
    ("0236", 222.12, 228.84, "Chez Signé, on installe directement dans votre entreprise un système pour que vous receviez chaque mois des demandes pour des projets qualifiés."),
    ("0236", 234.19, 237.46, "Et puis pas besoin de croire sur parole, il suffit juste de regarder où est-ce qu'on est actuellement."),
    ("0236", 277.00, 280.29, "Plus d'un million d'euros de projets de rénovation haut de gamme en quelques semaines."),
    ("0236", 282.44, 286.99, "C'est ce qu'on a apporté à New Home, une entreprise de rénovation et construction haut de gamme sur la Côte d'Azur."),
    ("0082", 311.25, 318.09, "Ah oui, et aussi, Infiniment Bleu, qui a reçu 30 demandes de devis en seulement un mois de campagne et a signé son premier chantier en moins de deux semaines."),
    ("0085", 133.90, 143.34, "Chez T&T Construction, on a apporté 5 demandes de construction de maison neuve et 8 demandes de rénovation complète en moins d'un mois de campagne pour seulement 400 euros de budget publicitaire investi."),
    ("0236", 332.68, 336.41, "Cliquez sur En savoir plus et on regarde ensemble ce que cela donnerait pour votre entreprise.", 0.3),
], grades={"0236": G_TERRASSE, "0237": G_TERRASSE, "0239": G_TERRASSE})
