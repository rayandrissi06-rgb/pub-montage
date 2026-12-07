#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
"pub Rayan/outils/poli.sh" work/.venv/bin/python kit/bake_video.py "pub Rayan/ads/ad19" --only 21 < /dev/null > "pub Rayan/ads/ad19/bake_19b.log" 2>&1 && echo "OK plan 21 refait $(date +%T)" || { echo "ÉCHEC bake"; exit 1; }
"pub Rayan/outils/fabriquer.sh" ad19 Signe_Ad19_Webinaire_LaSeuleFois_v2 --sans-image && echo "OK fabrication ad19 $(date +%T)" || echo "ÉCHEC ad19 $(date +%T)"
