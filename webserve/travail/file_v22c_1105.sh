#!/bin/zsh
# 05/11 : v22 refaite (plan.py corrigé : ancre « ça devient »), après la v17.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V17 FAB FINIE" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v22_entourage_cheat_code
zsh webserve/kit_ws/fabriquer_tab.sh v22_entourage_cheat_code v1 Webserve_V22_EntourageCheatCode > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v22_entourage_cheat_code/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/cam/cam_[0-9]*.mp4
echo "v22_entourage_cheat_code (tablette, 3e passage) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V22 FAB FINIE" >> $L
