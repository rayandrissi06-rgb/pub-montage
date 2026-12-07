#!/bin/zsh
# v2 (19/11) : rendus immobilier avec icônes sur pastille (bande caméra déjà faite), puis fabrication complète du webinaire.
# Journal : v2_file.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 6348 2>/dev/null; do sleep 15; done
for x in "ad21 Signe_Ad21_Immo_Direct_v2 --sans-image" "ad22 Signe_Ad22_Immo_Educatif_v2 --sans-image" "ad23 Signe_Ad23_Immo_Agressif_v2 --sans-image" \
         "ad18 Signe_Ad18_Webinaire_Exposition_v2" "ad19 Signe_Ad19_Webinaire_LaSeuleFois_v2" "ad20 Signe_Ad20_Webinaire_PiegeArnaque_v2"; do
  set -- ${=x}
  echo "===== $1 $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $1 $2 $3 && echo "OK fabrication $1 $(date +%T)" || echo "ÉCHEC $1 $(date +%T)"
done
echo "FIN v2 $(date +%T)"
