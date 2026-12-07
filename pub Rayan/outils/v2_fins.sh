#!/bin/zsh
# Fins figées des pubs 19 et 23 (19/11 : il baisse les yeux pendant la tenue finale) : dernier plan refait, puis rendu + export.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for x in "ad19 31 Signe_Ad19_Webinaire_LaSeuleFois_v2" "ad23 17 Signe_Ad23_Immo_Agressif_v2"; do
  set -- ${=x}; A="pub Rayan/ads/$1"
  echo "===== $1 $(date +%T)"
  "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/bake_video.py "$A" --only $2 < /dev/null > "$A/bake_fin.log" 2>&1 || { echo "ÉCHEC bake $1"; continue; }
  "pub Rayan/outils/fabriquer.sh" $1 $3 --sans-image && echo "OK fabrication $1 $(date +%T)" || echo "ÉCHEC $1 $(date +%T)"
done
echo "FIN fins $(date +%T)"
