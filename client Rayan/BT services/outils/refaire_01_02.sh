#!/bin/zsh
# 06/11 : calendrier 2847 sans le passage flou du feutre (entrée 0,2 / 0,0) -> refaire les pubs 01 et 02 après la file en cours
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while pgrep -f "kit_motion/outils/file_rendus.sh" >/dev/null; do sleep 10; done
B="client Rayan/BT services/pubs"
zsh "client Rayan/kit_motion/outils/file_rendus.sh" "$B/p01_delais_tenus|BT_Services_P01_Delais_Tenus" "$B/p02_zero_arret|BT_Services_P02_Zero_Arret"
