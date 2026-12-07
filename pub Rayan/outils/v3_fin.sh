#!/bin/zsh
# Derniers rendus v3 (réglage final des voiles : strict aux coupes et en fin de pub) : 20 et 22. Attend la pub 19 (v3_ad19b).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 60480 2>/dev/null; do sleep 15; done
for x in "ad20 Signe_Ad20_Webinaire_PiegeArnaque_v3" "ad22 Signe_Ad22_Immo_Educatif_v3"; do
  set -- ${=x}; echo "===== $1 $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $1 $2 --sans-image && echo "OK fabrication $1 $(date +%T)" || echo "ÉCHEC $1 $(date +%T)"
done
echo "FIN $(date +%T)"
