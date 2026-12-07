#!/bin/zsh
# Vidéo 27 refaite après la v28 (fin « aujourd'hui » à 29,46 tranchée : bruit de bouche, verdict dans coupes_verifiees.json).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+90000)); until grep -q "V28 FINI" $L 2>/dev/null; do (( SECONDS > end )) && { echo "v27 : ABANDON (v28 jamais finie)" >> $L; exit 1; }; sleep 30; done
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
while (( $(libre) < 3 )); do sleep 60; done
V=webserve/videos/v27_investis_cerveau
zsh webserve/kit_ws/fabriquer.sh v27_investis_cerveau v1 Webserve_V27_InvestisCerveau > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v27_investis_cerveau/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v27_investis_cerveau (2e passage) : $(tail -1 $V/build/fabrication_v1.log) ; $(libre) Go libres" >> $L
echo "V27 FINI" >> $L
