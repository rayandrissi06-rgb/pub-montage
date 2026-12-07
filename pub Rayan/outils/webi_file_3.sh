#!/bin/zsh
# File 3 du 18/11 : pub 18 refabriquée sans refaire l'image (écrans partagés fusionnés, lint) après les files 1 et 2. Journal : webi_file_3.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 58596 2>/dev/null || kill -0 60380 2>/dev/null; do sleep 15; done
"pub Rayan/outils/fabriquer.sh" ad18 Signe_Ad18_Webinaire_Exposition_v1 --sans-image
echo "FIN file 3 $(date +%T)"
