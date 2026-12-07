#!/bin/zsh
# v2 (19/11) des pubs webinaire (mêmes corrections que l'immobilier). Attend la file immobilier. Journal : v2_webi.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 6348 2>/dev/null; do sleep 15; done
for x in "ad18 Signe_Ad18_Webinaire_Exposition_v2" "ad19 Signe_Ad19_Webinaire_LaSeuleFois_v2" "ad20 Signe_Ad20_Webinaire_PiegeArnaque_v2"; do
  a=${x%% *}; n=${x#* }
  echo "===== $a $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $a $n && echo "OK fabrication $a $(date +%T)" || echo "ÉCHEC $a $(date +%T)"
done
echo "FIN v2 webi $(date +%T)"
