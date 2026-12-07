#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 72987 2>/dev/null; do sleep 15; done
echo "===== ad19 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad19 Signe_Ad19_Webinaire_LaSeuleFois_v3 --sans-image && echo "OK fabrication ad19 $(date +%T)" || echo "ÉCHEC ad19 $(date +%T)"
work/.venv/bin/python "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/ad19" "pub Rayan/exports/ad19/Signe_Ad19_Webinaire_LaSeuleFois_v3_D_sansmusique.mp4"
