#!/bin/zsh
# File immobilier 2 (18/11) : attend la file 1 (pub 23), puis refait la pub 21 (image déjà prête) après le correctif du garde-fou
# (fenêtre entièrement à zéro numérique). Journal : immo_file_2.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 81168 2>/dev/null; do sleep 15; done
echo "===== ad21 (reprise) $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad21 Signe_Ad21_Immo_Direct_v1 --sans-image && echo "OK fabrication ad21 $(date +%T)" || echo "ÉCHEC ad21 $(date +%T)"
echo "FIN immo file 2 $(date +%T)"
