#!/usr/bin/env python3
"""Pub 21 = IMMOBILIER, script 1 « Direct » (pub Rayan/script/immobilier - Scripts_Meta_Ads_Immobilier_V4.pdf), rush 0027 (bureau de jour,
   polo blanc, micro à la main, tourné le 14/11). Dernière prise complète de chaque phrase (écoutes isolées du 18/11 : outils/ecoute_immo.log).
   Écarts au script dits au tournage : « comme vous le savez », « Chez Signé, c'est exactement ce qu'on fait », « Le but, c'est que vous
   recevez des rendez-vous… », « En d'autres termes, plus de numéros froids… », « Le but est que vous vous concentrez… c'est-à-dire
   convaincre et signer avec le propriétaire », « Ah oui, et chaque contact est exclusif », « Je vous appellerai personnellement »."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_JOUR = "eq=contrast=1.04:saturation=1.03"            # colorimétrie normale (mur blanc déjà neutre : 250/249/249)
mkedl("pub Rayan/ads/ad21", [
    ("0027", 18.95, 23.75, "Agent immobilier, comme vous le savez, appeler un propriétaire sans son accord, c'est désormais interdit."),
    ("0027", 25.93, 28.92, "Alors comment continuer à rentrer des mandats ?"),
    ("0027", 36.45, 41.27, "Chez Signé, c'est exactement ce qu'on fait. On crée pour vous un système d'acquisition sur mesure."),   # 19/11 : 35,78 = claquement de bouche puis 0,65 s de blanc (« il se reprend, il y a un blanc ») -> départ sur « Chez » (36,50)
    ("0027", 78.32, 84.88, "Concrètement, on vous amène des propriétaires qui pensent à vendre, qui voient votre agence et qui vous demandent eux-mêmes d'être rappelés."),
    ("0027", 123.02, 129.96, "Le but, c'est que vous recevez des rendez-vous directement dans votre agenda avec des propriétaires dont le projet est déjà qualifié."),
    ("0027", 137.25, 141.18, "En d'autres termes, plus de numéros froids, plus de temps perdu."),
    ("0027", 144.32, 149.19, "Le but est que vous vous concentrez sur ce que vous faites de mieux, c'est-à-dire convaincre et signer avec le propriétaire."),
    ("0027", 152.75, 156.97, "Ah oui, et chaque contact est exclusif, il n'est partagé avec aucun de vos concurrents."),
    ("0027", 163.40, 168.31, "Cliquez sur « En savoir plus » si vous voulez rentrer plus de mandats avec des propriétaires qui vous attendent."),
    ("0027", 172.80, 177.75, "Je vous appellerai personnellement pour voir comment on peut mettre en place ce système dans votre agence.", 0.3),
], grades={n: G_JOUR for n in ("0027", "0028", "0029", "0030")})
