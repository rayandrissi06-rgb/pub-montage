#!/bin/zsh
# 05/11 : après la v12 -> écoute du « ça… ça ne te fait plus rien » (v26, rush 0071) -> fabrication de la réaction 16.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V12 FAB 2 FINIE" $L 2>/dev/null; do sleep 30; done
work/.venv/bin/python webserve/kit_ws/ecoute.py 0071 93.70 95.40 0071 94.00 95.40 0071 94.30 95.40 0071 94.60 95.40 < /dev/null > webserve/travail/derush/ecoute_v26_1105.txt 2>&1
echo FINI >> webserve/travail/derush/ecoute_v26_1105.txt
V=webserve/videos/v16_react_gratitude
zsh webserve/kit_ws/fabriquer.sh v16_react_gratitude v1 Webserve_V16_ReactGratitude > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v16_react_gratitude/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v16_react_gratitude : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V16 FAB FINIE" >> $L
