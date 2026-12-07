#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
V=webserve/videos/v05b_vlog_upsell_agences
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail KIT_VAD_DB=-24 HYPERFRAMES_TELEMETRY_DISABLED=1
libre() { while pgrep -f "hyperframes rende[r]" >/dev/null || pgrep -f "bake_band.p[y]" >/dev/null || pgrep -f "reprises_fines.p[y]|kit_ws/reprises.p[y]|mots.p[y]|ecoute.p[y]" >/dev/null; do sleep 20; done; }
libre; echo "$(date +%T) reprises"; work/.venv/bin/python webserve/kit_ws/reprises.py $V > $V/build/reprises.log 2>&1
libre; echo "$(date +%T) écoute des mots étirés"; work/.venv/bin/python webserve/kit_ws/ecoute.py voix:webserve/videos/v05b_vlog_upsell_agences 10.85 13.63 voix:webserve/videos/v05b_vlog_upsell_agences 29.32 32.80 voix:webserve/videos/v05b_vlog_upsell_agences 30.12 33.67 voix:webserve/videos/v05b_vlog_upsell_agences 52.05 54.47 voix:webserve/videos/v05b_vlog_upsell_agences 54.88 56.72 voix:webserve/videos/v05b_vlog_upsell_agences 57.55 59.63 voix:webserve/videos/v05b_vlog_upsell_agences 70.88 73.53 voix:webserve/videos/v05b_vlog_upsell_agences 75.65 77.77 voix:webserve/videos/v05b_vlog_upsell_agences 88.52 91.03 voix:webserve/videos/v05b_vlog_upsell_agences 91.02 93.53 voix:webserve/videos/v05b_vlog_upsell_agences 100.78 102.83 voix:webserve/videos/v05b_vlog_upsell_agences 122.82 124.53 > $V/build/etires_ecoute.txt 2>&1
libre; echo "$(date +%T) bande"; work/.venv/bin/python webserve/kit_ws/bake_band.py $V > $V/build/bake.log 2>&1
libre; echo "$(date +%T) rendu"; cd $V && mkdir -p renders && cp assets/mix_A_LastMinuteStudy.wav assets/mix.wav && npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o renders/v05b_v1.mp4 > renders/render.log 2>&1
echo "$(date +%T) fini"
