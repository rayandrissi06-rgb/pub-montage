#!/bin/zsh
# 05/11 : chaîne voix de la v12 refaite (3 redites retirées) après les écoutes des tablettes 17 / 22.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
until grep -q "^FINI" webserve/travail/derush/ecoutes_tab2_1105.txt 2>/dev/null; do sleep 30; done
zsh webserve/kit_ws/chaine_voix.sh v12_organiser_mon_temps 0.65 -33 > webserve/videos/v12_organiser_mon_temps/build/chaine_voix_2.log 2>&1 < /dev/null
echo "V12 VOIX 2 FINIE" >> webserve/travail/file_fabrication_1102.log
