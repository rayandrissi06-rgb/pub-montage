#!/bin/zsh
# 05/11 : v12 (tablette) — coupes tranchées à l'écoute, plan testé à sec. Après la file orch (v22 + voix des réactions).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "ORCH FINI" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v12_organiser_mon_temps
zsh webserve/kit_ws/fabriquer_tab.sh v12_organiser_mon_temps v1 Webserve_V12_OrganiserMonTemps > $V/build/fabrication_v1.log 2>&1 < /dev/null
echo "v12_organiser_mon_temps (tablette, 2e passage) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V12 FAB 2 FINIE" >> $L
