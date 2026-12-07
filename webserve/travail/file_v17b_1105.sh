#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "v22_entourage_cheat_code (tablette, 2e passage)" $L 2>/dev/null; do sleep 30; done
until ! pgrep -f "chaine_voix.sh v16" >/dev/null; do sleep 30; done
V=webserve/videos/v17_bien_rapide_pas_cher
until grep -q "REACTS VOIX FINIES" $L 2>/dev/null; do sleep 30; done
until grep -q "V12 FAB FINIE" $L 2>/dev/null; do sleep 30; done
zsh webserve/kit_ws/fabriquer_tab.sh v17_bien_rapide_pas_cher v1 Webserve_V17_BienRapidePasCher > $V/build/fabrication_v1.log 2>&1 < /dev/null
ls webserve/exports/v17_bien_rapide_pas_cher/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/cam/cam_[0-9]*.mp4
echo "v17_bien_rapide_pas_cher (tablette, 3e passage) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
echo "V17 FAB FINIE" >> $L
