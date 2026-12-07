#!/bin/zsh
# 05/11 : écoutes isolées des coupes douteuses des tablettes 17 / 22 (voix montée, 2 fenêtres chacune) — après les écoutes des réactions.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
until grep -q "^FINI" webserve/travail/derush/ecoutes_reacts_1105.txt 2>/dev/null; do sleep 30; done
A=voix:webserve/videos/v22_entourage_cheat_code; B=voix:webserve/videos/v17_bien_rapide_pas_cher
work/.venv/bin/python webserve/kit_ws/ecoute.py $A 30.20 32.10 $A 31.10 32.10 $A 97.40 99.70 $A 98.50 99.70 $A 101.60 103.90 $A 102.75 103.90 \
  $A 113.60 116.00 $A 114.60 116.00 $A 119.80 122.20 $A 120.85 122.20 $A 122.00 124.30 $A 122.95 124.30 \
  $A 32.00 35.60 $A 33.55 35.60 $A 68.60 72.20 $A 70.15 72.20 \
  $B 2.70 5.00 $B 3.85 5.00 $B 18.80 21.20 $B 19.88 21.20 < /dev/null > webserve/travail/derush/ecoutes_tab2_1105.txt 2>&1
echo FINI >> webserve/travail/derush/ecoutes_tab2_1105.txt
