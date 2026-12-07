#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 69708 2>/dev/null; do sleep 15; done
echo "===== ad18 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad18 Signe_Ad18_Webinaire_Exposition_v3 --sans-image && echo "OK fabrication ad18 $(date +%T)" || echo "ÉCHEC ad18 $(date +%T)"
work/.venv/bin/python "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/ad18" "pub Rayan/exports/ad18/Signe_Ad18_Webinaire_Exposition_v3_D_sansmusique.mp4"
