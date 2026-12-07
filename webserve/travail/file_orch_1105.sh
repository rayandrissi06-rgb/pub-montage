#!/bin/zsh
# 05/11 : écoutes des coupes de la v12 -> fabrication v22 -> voix des réactions (une étape lourde à la fois).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
work/.venv/bin/python webserve/kit_ws/ecoute.py  voix:webserve/videos/v12_organiser_mon_temps 18.20 20.80 voix:webserve/videos/v12_organiser_mon_temps 19.52 20.80 voix:webserve/videos/v12_organiser_mon_temps 28.57 31.17 voix:webserve/videos/v12_organiser_mon_temps 29.89 31.17 voix:webserve/videos/v12_organiser_mon_temps 41.53 44.13 voix:webserve/videos/v12_organiser_mon_temps 42.85 44.13 voix:webserve/videos/v12_organiser_mon_temps 51.17 53.77 voix:webserve/videos/v12_organiser_mon_temps 52.49 53.77 voix:webserve/videos/v12_organiser_mon_temps 57.33 59.93 voix:webserve/videos/v12_organiser_mon_temps 58.65 59.93 voix:webserve/videos/v12_organiser_mon_temps 63.43 66.03 voix:webserve/videos/v12_organiser_mon_temps 64.75 66.03 voix:webserve/videos/v12_organiser_mon_temps 76.57 79.17 voix:webserve/videos/v12_organiser_mon_temps 77.89 79.17 voix:webserve/videos/v12_organiser_mon_temps 90.73 93.33 voix:webserve/videos/v12_organiser_mon_temps 92.05 93.33 voix:webserve/videos/v12_organiser_mon_temps 93.80 96.40 voix:webserve/videos/v12_organiser_mon_temps 95.12 96.40 voix:webserve/videos/v12_organiser_mon_temps 117.70 120.30 voix:webserve/videos/v12_organiser_mon_temps 119.02 120.30 voix:webserve/videos/v12_organiser_mon_temps 126.37 128.97 voix:webserve/videos/v12_organiser_mon_temps 127.69 128.97 < /dev/null > webserve/travail/derush/ecoutes_v12b_1105.txt 2>&1
echo FINI >> webserve/travail/derush/ecoutes_v12b_1105.txt
V=webserve/videos/v22_entourage_cheat_code
zsh webserve/kit_ws/fabriquer_tab.sh v22_entourage_cheat_code v1 Webserve_V22_EntourageCheatCode > $V/build/fabrication_v1.log 2>&1 < /dev/null
echo "v22_entourage_cheat_code (tablette, 3e passage) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
for spec in "v16_react_gratitude -34" "v21_react_entourage -22" "v26_react_odoo -22"; do set -- ${=spec}
  zsh webserve/kit_ws/chaine_voix.sh $1 0.65 $2 > webserve/videos/$1/build/chaine_voix.log 2>&1 < /dev/null
  echo "$1 : voix (2e) $(tail -1 webserve/videos/$1/build/chaine_voix.log)" >> $L
done
echo "ORCH FINI" >> $L
