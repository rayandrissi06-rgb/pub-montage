#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 51358 2>/dev/null; do sleep 15; done
echo "===== ad23 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad23 Signe_Ad23_Immo_Agressif_v3 --sans-image && echo "OK fabrication ad23 $(date +%T)" || echo "ÉCHEC ad23 $(date +%T)"
