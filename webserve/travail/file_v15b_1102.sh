#!/bin/zsh
# v15 v2 : plan IMG_0912 recadré dans l'image de l'appel (la barre de commandes de Meet se voyait). Après la voix de la v12.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+110000)); until grep -q "V12 VOIX FINIE" $L 2>/dev/null; do (( SECONDS > end )) && { echo "v15 v2 : ABANDON" >> $L; exit 1; }; sleep 30; done
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
while (( $(libre) < 3 )); do sleep 60; done
V=webserve/videos/v15_productivite_semaine
zsh webserve/kit_ws/fabriquer.sh v15_productivite_semaine v2 Webserve_V15_Productivite v1 > $V/build/fabrication_v2.log 2>&1 < /dev/null
ls webserve/exports/v15_productivite_semaine/*_v2_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v15_productivite_semaine v2 : $(tail -1 $V/build/fabrication_v2.log) ; $(libre) Go libres" >> $L
echo "V15B FINI" >> $L
