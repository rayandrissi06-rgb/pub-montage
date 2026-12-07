#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=webserve/videos/v05_vlog_appel_client
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24 HYPERFRAMES_TELEMETRY_DISABLED=1
libre() { while pgrep -f "hyperframes rende[r]" >/dev/null || pgrep -f "bake_band.p[y]" >/dev/null || pgrep -f "reprises_fines.p[y]|kit_ws/reprises.p[y]|mots.p[y]|ecoute.p[y]" >/dev/null; do sleep 20; done; }
libre; echo "$(date +%T) bande"; work/.venv/bin/python webserve/kit_ws/bake_band.py $V --only $(cat $V/build/todo.txt) > $V/build/bake_v2b.log 2>&1
libre; echo "$(date +%T) reprises"; rm -f $V/build/reprises.txt; work/.venv/bin/python webserve/kit_ws/reprises.py $V > $V/build/reprises.log 2>&1
libre; echo "$(date +%T) rendu"; cd $V && cp assets/mix_A_LastMinuteStudy.wav assets/mix.wav && npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v05_v2.mp4 > renders/render_v2.log 2>&1
echo "$(date +%T) fini"
