#!/usr/bin/env python3
"""Pub 23 = IMMOBILIER, script 3 « Agressif », rush 0029. Dernière prise complète de chaque phrase (écoutes isolées du 18/11).
   Écarts dits au tournage : « vous ne faites pas rentrer de mandat », « Il faut arrêter ça. Chez Signé, avec notre système, tout
   change », « …à être rappelé, le contact est exclusif et le rendez-vous est posé directement dans votre agenda », « …directement dans
   votre agence immobilière »."""
import sys; sys.path.insert(0, "kit")
from mkedl import mkedl
G_JOUR = "eq=contrast=1.04:saturation=1.03"
mkedl("pub Rayan/ads/ad23", [
    ("0029", 8.62, 12.47, "Agent immobilier, vous payez des contacts que vos concurrents reçoivent aussi."),
    ("0029", 18.22, 24.78, "Vous courez après le même propriétaire que quatre autres agences, et vous vous demandez pourquoi vous ne faites pas rentrer de mandats."),
    ("0029", 38.30, 42.51, "Il faut arrêter ça. Chez Signé, avec notre système, tout change."),
    ("0029", 50.64, 57.63, "C'est le propriétaire qui vous demande à être rappelé, le contact est exclusif et le rendez-vous est posé directement dans votre agenda."),
    ("0029", 87.33, 95.37, "Vous ne partagez plus rien avec personne. Vous construisez votre propre source de mandats, qui vous appartient et qui travaille pour votre agence tous les mois."),
    ("0029", 129.14, 135.24, "Cliquez sur « En savoir plus » si vous voulez rentrer des mandats sans courir après les mêmes contacts que tout le monde."),
    ("0029", 136.23, 141.85, "Je vous appelle personnellement pour voir comment implémenter ce système directement dans votre agence immobilière.", 0.3),
], grades={n: G_JOUR for n in ("0027", "0028", "0029", "0030")})
