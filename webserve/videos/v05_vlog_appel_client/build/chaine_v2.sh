#!/bin/zsh
# chaîne v2 : une étape lourde à la fois (machine 16 Go) — attend qu'aucune autre étape lourde ne tourne avant chaque étape
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=webserve/videos/v05_vlog_appel_client
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24
libre() { while pgrep -f "hyperframes rende[r]" >/dev/null || pgrep -f "bake_band.p[y]" >/dev/null || pgrep -f "reprises_fines.p[y]|kit_ws/reprises.p[y]|mots.p[y]|ecoute.p[y]" >/dev/null; do sleep 20; done; }
libre; echo "$(date +%T) reprises_fines"; work/.venv/bin/python kit/reprises_fines.py $V/assets/voice.wav $V/build/texte_attendu.txt > $V/build/reprises_fines.log 2>&1
libre; echo "$(date +%T) reprises"; rm -f $V/build/reprises.txt; work/.venv/bin/python webserve/kit_ws/reprises.py $V > $V/build/reprises.log 2>&1
libre; echo "$(date +%T) bande"; work/.venv/bin/python webserve/kit_ws/bake_band.py $V --only $(cat $V/build/todo.txt) > $V/build/bake_v2.log 2>&1
echo "$(date +%T) fini"
