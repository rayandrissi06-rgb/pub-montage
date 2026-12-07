#!/bin/zsh
# 10/11 3h : 16 v6 (aparté de Reis 0,32 s après « …et maintenant, » au lieu de 0,12) puis contrôle du masquage des 4 vidéos refaites
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
echo "######## v16_react_gratitude $(date +%H:%M)"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
work/.venv/bin/python webserve/videos/v16_react_gratitude/plan.py </dev/null 2>&1 | grep -E "plans modifi|Error" ; nice -n 10 work/.venv/bin/python webserve/kit_ws/bake_react.py webserve/videos/v16_react_gratitude 2>&1 | grep -E "^->"
zsh webserve/kit_ws/fabriquer.sh v16_react_gratitude v6 Webserve_V16_ReactGratitude v5
echo "######## masquage $(date +%H:%M)"
work/.venv/bin/python kit/masquage_mix.py webserve/videos/v16_react_gratitude webserve/videos/v15_productivite_semaine webserve/videos/v20_retourne_a_l_interim webserve/videos/v21_react_entourage 2>&1 | grep -v -E "Warning|Fetching" | grep -E "^==|Winning|->"
echo FINI $(date +%H:%M)
