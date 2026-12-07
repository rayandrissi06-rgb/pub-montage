#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=webserve/videos/v05b_vlog_upsell_agences
libre() { while pgrep -f "hyperframes rende[r]" >/dev/null || pgrep -f "bake_band.p[y]" >/dev/null || pgrep -f "reprises_fines.p[y]|kit_ws/reprises.p[y]|mots.p[y]|ecoute.p[y]" >/dev/null; do sleep 20; done; }
libre; echo "$(date +%T) reprises_fines"; work/.venv/bin/python kit/reprises_fines.py $V/assets/voice.wav $V/build/texte_attendu.txt > $V/build/reprises_fines.log 2>&1
libre; echo "$(date +%T) reprises"; work/.venv/bin/python webserve/kit_ws/reprises.py $V > $V/build/reprises.log 2>&1
echo "$(date +%T) fini"
