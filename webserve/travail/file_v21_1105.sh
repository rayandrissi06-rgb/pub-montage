#!/bin/zsh
# 05/11 : réaction 21 — contrôles tranchés, plan testé à sec. Après la v16.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V16 FAB FINIE" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v21_react_entourage
zsh webserve/kit_ws/fabriquer.sh v21_react_entourage v1 Webserve_V21_ReactEntourage > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v21_react_entourage/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v21_react_entourage : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V21 FAB FINIE" >> $L
