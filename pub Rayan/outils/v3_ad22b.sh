#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 46890 2>/dev/null; do sleep 15; done
echo "===== ad22 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad22 Signe_Ad22_Immo_Educatif_v3 --sans-image && echo "OK fabrication ad22 $(date +%T)" || echo "ÉCHEC ad22 $(date +%T)"
