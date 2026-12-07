#!/bin/zsh
# v2 (19/11) des pubs immobilier : plus d'écran partagé, cadres large/serré alternés, yeux à hauteur fixe, images figées sur les regards
# en bord de prise, snap zoom sur les coupes. Journal : v2_immo.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for x in "ad21 Signe_Ad21_Immo_Direct_v2" "ad22 Signe_Ad22_Immo_Educatif_v2" "ad23 Signe_Ad23_Immo_Agressif_v2"; do
  a=${x%% *}; n=${x#* }
  echo "===== $a $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $a $n && echo "OK fabrication $a $(date +%T)" || echo "ÉCHEC $a $(date +%T)"
done
echo "FIN v2 immo $(date +%T)"
