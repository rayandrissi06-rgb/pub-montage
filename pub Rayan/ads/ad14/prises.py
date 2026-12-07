#!/usr/bin/env python3
"""Pub 14 = le script « chantier de Benjamin » du 27/10 (vlog sur le chantier d'un client qui veut rester discret), avec l'accroche
   selfie tournée juste après (rush 0239 : « Alors encore une fois je trouve ça vraiment fou… ce genre de chantier »).
   Rush 0237 : seule la copie basse définition (.LRF 720×1280) a été reçue (l'original .MP4 manque, même sur le Drive) : à
   remplacer par l'original s'il arrive (mêmes temps, il suffit de refaire l'image).
   Au tournage, Rayan a tenu à ne PAS dire que c'est Signé qui a décroché CE chantier (« pour pas mentir ») : rien à l'écran ne
   doit l'affirmer. Lancer depuis la racine du projet."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_TERRASSE = "curves=all='0/0 0.17/0.03 0.33/0.24 0.50/0.52 0.74/0.82 0.93/0.98 1/1',eq=saturation=1.38,colorbalance=rs=0.04:bs=-0.03:rm=0.025:bm=-0.025:bh=-0.02,vignette=PI/5.6"
mkedl("pub Rayan/ads/ad14", [
    ("0239", 0.43, 11.54, "Alors encore une fois, je trouve ça vraiment fou qu'aujourd'hui il y ait encore des entrepreneurs du bâtiment qui me disent que la pub, ça marche pas, ça leur rapportera jamais de projet, alors qu'aujourd'hui avec la publicité, on peut apporter ce genre de chantier."),
    ("0237", 23.55, 26.68, "Alors je suis actuellement sur le chantier de Benjamin, l'un de nos partenaires."),
    ("0237", 47.50, 50.62, "Alors Benjamin préfère rester discret et ne souhaite pas forcément apparaître en vidéo,"),
    ("0237", 85.43, 89.84, "mais du coup il m'a invité à venir voir un des chantiers qu'il réalise actuellement sur la Côte d'Azur."),
    ("0237", 97.17, 102.46, "Alors ce type de chantier peut représenter plus de 100 000 euros de chiffre d'affaires, et il en réalise du coup plusieurs par mois."),
    ("0237", 112.25, 116.83, "Alors je vais pas dévoiler ici du coup tous les détails de notre système qui permet de générer du coup ce genre de chantier,"),
    ("0237", 121.06, 126.63, "mais tout ce que je peux vous dire, c'est que son premier rendez-vous sur ce type de chantier nous a coûté seulement 32 euros en publicité."),
    ("0237", 167.10, 172.05, "Et le plus intéressant de tout ça, c'est qu'en seulement quelques jours après le lancement des campagnes, donc en moins d'une semaine,"),
    ("0237", 178.20, 181.00, "Benjamin, on lui avait décroché sa première visite sur le terrain."),
    ("0237", 212.07, 216.81, "Donc imaginez ce que ça peut représenter quand ce type d'opportunité se répète plusieurs fois par mois."),
    ("0237", 335.76, 343.49, "Donc si vous voulez découvrir exactement quel système on a mis en place chez Benjamin pour lui permettre d'avoir des prospects qualifiés et de décrocher des projets comme celui-ci,"),
    ("0237", 352.61, 356.11, "Remplissez le formulaire ci-dessous et on vous explique comment ça fonctionne.", 0.3),
], grades={"0236": G_TERRASSE, "0237": G_TERRASSE, "0239": G_TERRASSE})
