#!/bin/zsh
# Après la v27 : écoutes isolées des écarts de sous-titres des vidéos tablette 17 / 22 (vote à 2 contre 1), puis chaîne voix de la v12.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+100000)); until grep -q "V27 FINI" $L 2>/dev/null; do (( SECONDS > end )) && { echo "tablettes : ABANDON" >> $L; exit 1; }; sleep 30; done
A=voix:webserve/videos/v22_entourage_cheat_code; B=voix:webserve/videos/v17_bien_rapide_pas_cher
work/.venv/bin/python webserve/kit_ws/ecoute.py $A 25.3 28.2 $A 26.4 28.2 $A 29.3 33.2 $A 30.8 33.2 $A 46.3 51.8 $A 48.3 51.8 \
  $A 76.8 80.2 $A 92.8 97.8 $A 94.0 97.8 $A 117.3 120.8 $B 15.8 20.2 $B 17.3 20.2 0067 116.5 119.0 0067 153.5 155.6 0060 59.8 62.9 \
  < /dev/null > webserve/travail/derush/ecoutes_tab_1102.txt 2>&1
echo "ÉCOUTES TABLETTES FINIES" >> $L
mkdir -p webserve/videos/v12_organiser_mon_temps/build
zsh webserve/kit_ws/chaine_voix.sh v12_organiser_mon_temps 0.65 -33 > webserve/videos/v12_organiser_mon_temps/build/chaine_voix.log 2>&1 < /dev/null
echo "V12 VOIX FINIE ($(tail -1 webserve/videos/v12_organiser_mon_temps/build/chaine_voix.log))" >> $L
