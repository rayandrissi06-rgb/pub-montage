#!/usr/bin/env python3
"""Pub 16 = script 2 du 06/11 (« test sinier .pdf », p. 1 bas) : le témoignage. Rayan dit « Benjamin » (le script disait Antoine ;
   une seule prise dit « Antoine », abandonnée par lui). Rush 0011, dernière prise complète de chaque phrase ; preuve = plan d'écran 0017
   (la liste des demandes de construction, Rayan la lit : « …et comme ça il y en a plus d'une trentaine »). Le devis 0019 (rénovation)
   n'est PAS montré ici : ce ne sont pas les projets de Benjamin (construction). Écoutes isolées : « Bon, je vais quand même vous
   montrer quelques projets » 93,6 = 1re prise (la 2e repart du début à 96,0) ; « …grandir votre entreprise » se coupe vers 119,3
   avant le faux départ « il vous manque peut-être simplement un système » ; « ses mois » (choix forcé : [sɛ mwa], pas « mes »)."""
import sys; sys.path.insert(0, "kit"); sys.path.insert(0, "pub Rayan/ads/ad15")
from mkedl import mkedl
G_BUREAU = "colorchannelmixer=rr=1.02:gg=0.982,eq=contrast=1.04"   # 07/11 : filtre retiré, colorimétrie normale (demande de l'utilisateur)
G_ECRAN = "eq=contrast=1.03,unsharp=5:5:0.4:5:5:0.0"
GRADES = {n: G_BUREAU for n in ("0010", "0011", "0012", "0013", "0014", "0015", "0016")} | {"0017": G_ECRAN, "0018": G_ECRAN, "0019": G_ECRAN}
mkedl("pub Rayan/ads/ad16", [
    ("0011", 25.88, 31.27, "Je parlais récemment avec Benjamin, donc un de mes clients, partenaire, que j'accompagne dans la construction de maisons du coup dans les Bouches-du-Rhône."),
    ("0011", 33.73, 35.83, "Et il m'a dit quelque chose de très intéressant."),
    ("0011", 50.65, 56.78, "Il m'a dit : Ryan, depuis que mon business ne dépend plus du bouche-à-oreille, je dors beaucoup mieux la nuit, j'ai moins d'anxiété,"),
    ("0011", 60.68, 64.91, "moins de stress et surtout ses mois sur toute l'année sont beaucoup plus prévisibles."),
    ("0011", 78.11, 83.72, "Et franchement, c'est à ce moment-là que je me suis rendu compte que le service que je proposais, que je vendais, était bien plus profond que ce que je pensais."),
    ("0011", 96.03, 99.16, "Bon je vais quand même vous montrer quelques projets qu'on a pu générer du coup pour Benjamin."),
    ("0017", 0.94, 15.41, "Donc voilà. Aperçu de tarif pour une maison, construire une maison, surélévation, construire une maison, construire une maison, 100 m² de rez-de-chaussée, une maison de 6 mètres par 6, 100 m² de maison, extension, projet de maison, appartement, et comme ça il y en a plus d'une trentaine."),
    ("0011", 107.16, 111.70, "Et du coup, si vous, aujourd'hui, vous vous sentez comme Benjamin, que vous ne voulez pas simplement survivre,"),
    ("0011", 116.60, 119.22, "mais que vous cherchez réellement à faire grandir votre entreprise,"),
    ("0011", 124.59, 128.17, "il vous manque peut-être simplement un vrai système pour atteindre vos objectifs."),
    ("0011", 143.49, 149.50, "Remplissez le formulaire juste en dessous et je vous appellerai personnellement pour vous expliquer comment on fonctionne et comment est-ce qu'on pourrait vous apporter des chantiers.", 0.3),
], grades=GRADES)
