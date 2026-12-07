#!/usr/bin/env python3
"""Pub 15 = script 1 du 06/11 (« test sinier .pdf », p. 1 haut) : accroche 342 000 € + « Quand j'ai fondé Signé… » + « Signé rouvre
   ses portes » + conditions + formulaire. Tournage du 06/11 au bureau (polo noir, micro tenu à la main).
   Accroche : 0016 (dernière prise, une seule traite : « …en seulement une semaine… ») ; la pub 15 B prend 0014 (« deux semaines », mot
   pour mot le script). Corps : rush 0010, dernière prise complète de chaque phrase (le rush s'ouvre sur « BODY ADS 1, pas la proof » :
   annonce de clap, exclue ; « Merci » à la fin, exclu). Preuves : plans d'écran 0019 (devis 342 766,05 €) et 0017 (liste des demandes),
   posés en plans de coupe par plans.py. Lancer depuis la racine du projet."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_BUREAU = "curves=all='0/0 0.12/0.06 0.30/0.25 0.50/0.49 0.80/0.83 1/1',eq=saturation=1.2:contrast=1.03,colorbalance=rs=0.03:bs=-0.025:rm=0.02:gm=-0.005:bm=-0.02:bh=-0.01,vignette=PI/6.5"
G_ECRAN = "eq=contrast=1.08:saturation=1.12:brightness=0.01,unsharp=5:5:0.5:5:5:0.0"
GRADES = {n: G_BUREAU for n in ("0010", "0011", "0012", "0013", "0014", "0015", "0016")} | {"0017": G_ECRAN, "0018": G_ECRAN, "0019": G_ECRAN}
AD = sys.argv[1] if len(sys.argv) > 1 else "pub Rayan/ads/ad15"
ACCROCHE = {
    "pub Rayan/ads/ad15": [("0016", 0.83, 11.41, "342 000 euros de projets apportés en seulement une semaine chez Signé, c'est le standard qu'on se fixe. Et voici exactement comment est-ce qu'on peut garantir ce genre de résultat.")],
    "pub Rayan/ads/ad15b": [("0014", 3.42, 7.45, "342 000 euros apportés après seulement deux semaines chez Signé,"),
                            ("0014", 7.98, 9.70, "c'est le standard qu'on se fixe."),
                            ("0014", 10.05, 13.59, "Et voici exactement comment est-ce qu'on peut garantir ce genre de résultat.")],
}[AD]
mkedl(AD, ACCROCHE + [
    ("0010", 19.16, 22.99, "Quand j'ai fondé Signé, mon objectif c'était de ramener des prospects à mes clients."),
    ("0010", 25.41, 28.28, "Mais au bout de quelques mois, je me suis rendu compte que c'était pas suffisant."),
    ("0010", 47.88, 52.79, "Il fallait ramener de vraies consultations et surtout de gros projets comme on l'a fait pour tous nos partenaires."),
    ("0010", 72.58, 77.07, "Alors mes amis du BTP, je vous annonce que Signé rouvre ses portes pour accompagner de nouveaux membres."),
    ("0010", 93.51, 97.90, "Mais attention, c'est uniquement si vous cherchez à réaliser des projets de minimum 100 000 euros,"),
    ("0010", 110.41, 117.00, "que vous avez les équipes nécessaires pour réaliser et pour mener à bien ce genre de projet et que vous avez un minimum d'expertise commerciale."),
    ("0010", 138.05, 146.31, "Donc si vous êtes dans ce cas, cliquez simplement sur le bouton En savoir plus, remplissez le formulaire et je vous appellerai personnellement pour voir si à vous aussi on peut vous apporter de très beaux projets.", 0.3),
], grades=GRADES)
