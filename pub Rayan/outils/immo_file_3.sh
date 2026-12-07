#!/bin/zsh
# File immobilier 3 (18/11) : fabrication de la pub 22 (voix refaite : 3 reprises cachées retirées). Journal : immo_file_3.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
"pub Rayan/outils/fabriquer.sh" ad22 Signe_Ad22_Immo_Educatif_v1 && echo "OK fabrication ad22 $(date +%T)" || echo "ÉCHEC ad22 $(date +%T)"
echo "FIN immo file 3 $(date +%T)"
