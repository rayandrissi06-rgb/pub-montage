#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=webserve/videos/v05b_vlog_upsell_agences
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
echo "$(date +%T) reprises"; work/.venv/bin/python webserve/kit_ws/reprises.py $V > $V/build/reprises.log 2>&1
echo "$(date +%T) reprises_fines"; work/.venv/bin/python kit/reprises_fines.py $V/assets/voice.wav > $V/build/reprises_fines.log 2>&1
echo "$(date +%T) texte attendu"; work/.venv/bin/python kit/texte_attendu.py $V --attendu $V/build/attendu_v2.txt > $V/build/texte_attendu.log 2>&1
echo "$(date +%T) fini"
