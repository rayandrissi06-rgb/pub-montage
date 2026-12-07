#!/bin/zsh
# 05/11 : réaction 16 — alertes tranchées (hallucinations « merci »). Après la v21.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V21 FINI" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v16_react_gratitude
zsh webserve/kit_ws/fabriquer.sh v16_react_gratitude v1 Webserve_V16_ReactGratitude > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v16_react_gratitude/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
echo "v16_react_gratitude (final) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V16 FINI" >> $L
