#!/bin/zsh
# 05/11 : fabrication de la v12 (tablette) après les voix des réactions.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "REACTS VOIX FINIES" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v12_organiser_mon_temps
zsh webserve/kit_ws/fabriquer_tab.sh v12_organiser_mon_temps v1 Webserve_V12_OrganiserMonTemps > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v12_organiser_mon_temps/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/cam/cam_[0-9]*.mp4
echo "v12_organiser_mon_temps (tablette) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V12 FAB FINIE" >> $L
