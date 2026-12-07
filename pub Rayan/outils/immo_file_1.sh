#!/bin/zsh
# File immobilier 1 (18/11) : fabrication des pubs 21 et 23. Journal : immo_file_1.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
"pub Rayan/outils/fabriquer.sh" ad21 Signe_Ad21_Immo_Direct_v1
"pub Rayan/outils/fabriquer.sh" ad23 Signe_Ad23_Immo_Agressif_v1
echo "FIN immo file 1 $(date +%T)"
