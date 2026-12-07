#!/usr/bin/env python3
"""Pub 17 = script 3 du 06/11 (« test sinier .pdf », p. 2) : « Bonjour, je m'appelle Rayan et j'ai fondé Signé BTP ». Rush 0012 ;
   la phrase « Lui, c'est notre premier case study… » n'a pas été tournée : à sa place, le plan d'écran 0017 (Rayan lit la liste des
   demandes de construction : « …et comme ça il y en a plus d'une trentaine »), puis après « Eh bien non », le plan d'écran 0019 (« Et donc
   ici, voici un autre devis généré grâce à un autre système, cette fois-ci par contre dans le secteur de la rénovation » — choix forcé :
   il dit bien « un autre système », pas « notre système »). Dernière prise complète de chaque phrase (écoutes isolées du 06/11)."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_BUREAU = "colorchannelmixer=rr=1.02:gg=0.982,eq=contrast=1.04"   # 07/11 : filtre retiré, colorimétrie normale (demande de l'utilisateur)
G_ECRAN = "eq=contrast=1.03,unsharp=5:5:0.4:5:5:0.0"
GRADES = {n: G_BUREAU for n in ("0010", "0011", "0012", "0013", "0014", "0015", "0016")} | {"0017": G_ECRAN, "0018": G_ECRAN, "0019": G_ECRAN}
mkedl("pub Rayan/ads/ad17", [
    ("0012", 0.48, 3.17, "Bonjour, je m'appelle Ryan et j'ai fondé Signé BTP."),
    ("0012", 15.71, 19.04, "Laissez-moi vous montrer concrètement ce qu'on fait, et vous allez voir, c'est plutôt intéressant."),
    ("0017", 0.94, 15.41, "Donc voilà. Aperçu de tarif pour une maison, construire une maison, surélévation, construire une maison, construire une maison, 100 m² de rez-de-chaussée, une maison de 6 mètres par 6, 100 m² de maison, extension, projet de maison, appartement, et comme ça il y en a plus d'une trentaine."),
    ("0012", 29.65, 31.15, "Et là, vous allez peut-être me dire :"),
    ("0012", 33.74, 36.91, "« C'est bien Ryan, mais Signé, c'est uniquement pour la construction de maison ? »"),
    ("0012", 40.49, 41.11, "Eh bien non !"),
    ("0019", 0.36, 6.05, "Et donc ici, voici un autre devis généré grâce à un autre système, cette fois-ci par contre dans le secteur de la rénovation."),
    ("0012", 45.73, 46.77, "Et ce n'est pas un hasard."),
    ("0012", 48.87, 51.41, "Le mot Signé vient justement de notre philosophie :"),
    ("0012", 88.64, 92.10, "accompagner nos partenaires bien au-delà de la simple génération de prospects,"),
    ("0012", 94.83, 98.59, "jusqu'à l'obtention de véritables consultations et à la signature de leur devis."),
    ("0012", 109.48, 113.89, "Parce qu'au fond, notre objectif n'est pas de vous ramener 50 contacts qui ne vous rapporteront rien."),
    ("0012", 125.35, 129.64, "Notre objectif, c'est de vous aider à développer un système d'acquisition prédictible,"),
    ("0012", 131.78, 134.04, "capable de vous apporter de vrais projets"),
    ("0012", 135.40, 137.05, "et de nouvelles opportunités commerciales."),
    ("0012", 149.43, 152.26, "Alors, si vous souhaitez comprendre quel type de système nous mettons en place,"),
    ("0012", 160.25, 163.97, "comment nous accompagnons nos partenaires et quels résultats nous pouvons obtenir dans votre secteur,"),
    ("0012", 165.90, 167.53, "remplissez le formulaire juste en dessous."),
    ("0012", 168.63, 170.94, "Je vous appellerai personnellement pour vous expliquer tout cela.", 0.3),
], grades=GRADES)
