#!/bin/zsh
# 06/11 : pub 03 refaite (accroche : visage de l'ouvrier ; « réactivité » : le téléphone en main) après les reprises 01 et 02
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while pgrep -f "refaire_01_02.sh|kit_motion/outils/file_rendus.sh" >/dev/null; do sleep 10; done
zsh "client Rayan/kit_motion/outils/file_rendus.sh" "client Rayan/BT services/pubs/p03_direct_selectif|BT_Services_P03_Direct_Selectif"
