#!/bin/zsh
# File 2 du 18/11 : fabrication de la pub 20 après la file 1 (18 puis 19). Journal : webi_file_2.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 58596 2>/dev/null; do sleep 15; done
"pub Rayan/outils/fabriquer.sh" ad20 Signe_Ad20_Webinaire_PiegeArnaque_v1
echo "FIN file 2 $(date +%T)"
