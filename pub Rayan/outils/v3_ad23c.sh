#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 64902 2>/dev/null; do sleep 15; done
echo "===== ad23 $(date +%T)"
"pub Rayan/outils/fabriquer.sh" ad23 Signe_Ad23_Immo_Agressif_v3 --sans-image && echo "OK fabrication ad23 $(date +%T)" || echo "ÉCHEC ad23 $(date +%T)"
work/.venv/bin/python "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/ad23" "pub Rayan/exports/ad23/Signe_Ad23_Immo_Agressif_v3_A_exile.mp4"
