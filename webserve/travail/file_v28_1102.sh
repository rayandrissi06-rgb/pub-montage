#!/bin/zsh
# Vidéo 28 refaite après la file de fabrication (plan IMG_9987 raccourci : le clip de 3,13 s était pris en entier, bake_band refusait).
# Une étape lourde à la fois : on attend « FABRICATION FINIE » ; si l'attente dépasse 24 h on abandonne (on ne lance rien en parallèle).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+86400)); until grep -q "FABRICATION FINIE" $L 2>/dev/null; do (( SECONDS > end )) && { echo "v28 : ABANDON (file jamais finie)" >> $L; exit 1; }; sleep 30; done
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
while (( $(libre) < 3 )); do sleep 60; done
V=webserve/videos/v28_92k_carrefour
zsh webserve/kit_ws/fabriquer.sh v28_92k_carrefour v1 Webserve_V28_92kCarrefour > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v28_92k_carrefour/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v28_92k_carrefour (2e passage) : $(tail -1 $V/build/fabrication_v1.log) ; $(libre) Go libres" >> $L
echo "V28 FINI" >> $L
