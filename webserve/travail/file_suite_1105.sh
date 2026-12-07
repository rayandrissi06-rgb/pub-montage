#!/bin/zsh
# 05/11 : après la nouvelle voix de la v12 -> 2e avis sur le reel 21 ; fabrication des tablettes 17 et 22 ; chaînes voix des réactions.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V12 VOIX 2 FINIE" $L 2>/dev/null; do sleep 30; done
work/.venv/bin/python webserve/travail/verif_reel21_1105.py < /dev/null > webserve/travail/derush/reel21_1105.txt 2>&1
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
for spec in "v17_bien_rapide_pas_cher Webserve_V17_BienRapidePasCher" "v22_entourage_cheat_code Webserve_V22_EntourageCheatCode"; do
  set -- ${=spec}; V=webserve/videos/$1
  while (( $(libre) < 3 )); do sleep 60; done
  zsh webserve/kit_ws/fabriquer_tab.sh $1 v1 $2 > $V/build/fabrication_v1.log 2>&1 < /dev/null
  ls webserve/exports/$1/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/cam/cam_[0-9]*.mp4
  echo "$1 (tablette, 2e passage) : $(tail -1 $V/build/fabrication_v1.log) ; $(libre) Go libres" >> $L
done
for spec in "v16_react_gratitude -34" "v21_react_entourage -22" "v26_react_odoo -22"; do set -- ${=spec}
  zsh webserve/kit_ws/chaine_voix.sh $1 0.65 $2 > webserve/videos/$1/build/chaine_voix.log 2>&1 < /dev/null
  echo "$1 : voix $(tail -1 webserve/videos/$1/build/chaine_voix.log)" >> $L
done
echo "REACTS VOIX FINIES" >> $L
