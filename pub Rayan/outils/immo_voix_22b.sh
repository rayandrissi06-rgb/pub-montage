#!/bin/zsh
# Pub 22 (18/11) : reprise cachée « Un ci-bla… » retirée de la prise 5 -> chaîne voix refaite (seuil -28), puis finition de la voix.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
SEUIL=-28 "pub Rayan/outils/webi_voix.sh" ad22 || { echo "ÉCHEC chaîne voix ad22"; exit 1; }
"pub Rayan/outils/webi_finir_voix.sh" ad22 && echo "OK finition voix ad22 $(date +%T)" || echo "ÉCHEC finition voix ad22 $(date +%T)"
