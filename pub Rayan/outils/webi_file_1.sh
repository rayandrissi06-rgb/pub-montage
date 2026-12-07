#!/bin/zsh
# File du 18/11 (webinaire) : voix 20 finie, puis fabrication des pubs 18 et 19 (une après l'autre). Journal : webi_file_1.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
O="pub Rayan/outils"
"$O/webi_finir_voix.sh" ad20
"$O/fabriquer.sh" ad18 Signe_Ad18_Webinaire_Exposition_v1
"$O/fabriquer.sh" ad19 Signe_Ad19_Webinaire_LaSeuleFois_v1
echo "FIN file 1 $(date +%T)"
