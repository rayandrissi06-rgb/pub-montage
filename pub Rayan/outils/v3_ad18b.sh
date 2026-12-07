#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 52982 2>/dev/null; do sleep 15; done
echo "===== ad18 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad18 Signe_Ad18_Webinaire_Exposition_v3 --sans-image && echo "OK fabrication ad18 $(date +%T)" || echo "ÉCHEC ad18 $(date +%T)"
