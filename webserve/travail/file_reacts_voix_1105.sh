#!/bin/zsh
# 05/11 : chaînes voix des réactions 16 / 21 / 26, après la nouvelle voix de la v12. Une étape lourde à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
until grep -q "V12 VOIX 2 FINIE" $L 2>/dev/null; do sleep 30; done
for spec in "v16_react_gratitude -34" "v21_react_entourage -22" "v26_react_odoo -22"; do set -- ${=spec}
  zsh webserve/kit_ws/chaine_voix.sh $1 0.65 $2 > webserve/videos/$1/build/chaine_voix.log 2>&1 < /dev/null
  echo "$1 : voix $(tail -1 webserve/videos/$1/build/chaine_voix.log)" >> $L
done
echo "REACTS VOIX FINIES" >> $L
