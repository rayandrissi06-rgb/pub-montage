#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
SEUIL=-28 "pub Rayan/outils/webi_voix.sh" ad21 || { echo "ÉCHEC voix ad21"; exit 1; }
"pub Rayan/outils/webi_finir_voix.sh" ad21 && echo "OK finition voix ad21 $(date +%T)" || echo "ÉCHEC finition ad21"
