#!/bin/zsh
# v3 (19/11) : plus aucune image figée, voile flou sur chaque regard hors caméra (MediaPipe), voix de la 21 sans le claquement
# + blanc avant « Chez Signé ». Journal : v3_file.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for x in "ad22 Signe_Ad22_Immo_Educatif_v3 --sans-image" "ad21 Signe_Ad21_Immo_Direct_v3" "ad23 Signe_Ad23_Immo_Agressif_v3" \
         "ad18 Signe_Ad18_Webinaire_Exposition_v3" "ad19 Signe_Ad19_Webinaire_LaSeuleFois_v3" "ad20 Signe_Ad20_Webinaire_PiegeArnaque_v3"; do
  set -- ${=x}
  echo "===== $1 $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $1 $2 $3 && echo "OK fabrication $1 $(date +%T)" || echo "ÉCHEC $1 $(date +%T)"
done
echo "FIN v3 $(date +%T)"
