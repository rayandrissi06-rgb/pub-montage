#!/bin/zsh
# 05/11 : v16 v2 — rendu seul (le précédent : « captureScreenshot timed out », machine chargée), 1 seul processus, puis export (remplace la v1).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
L=webserve/travail/file_fabrication_1102.log; V=webserve/videos/v16_react_gratitude; X=webserve/exports/v16_react_gratitude
zsh "client jordan webserve/outils/attendre_machine.sh"
R=renders/v16_v2.mp4; rm -f "$V/$R"
(cd "$V" && cp assets/mix_A_Winning.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "$R" </dev/null > renders/render.log 2>&1)
if [ -f "$V/$R" ]; then
  work/.venv/bin/python webserve/kit_ws/export_ws.py "$V" "$R" "Webserve_V16_ReactGratitude_v2" </dev/null > $V/build/export_v2.log 2>&1
  ls $X/*_v2_*.mp4 >/dev/null 2>&1 && rm -f $X/*_v1_*.mp4 && rm -f $V/build/band_[0-9]*.mp4
  echo "v16_react_gratitude v2 (rendu seul) : $(ls $X | tr '\n' ' ')" >> $L
else
  echo "v16_react_gratitude v2 : RENDU ÉCHOUÉ encore ($(grep -m1 -E 'failed|Error' $V/renders/render.log | cut -c1-120))" >> $L
fi
echo "V16C FINI" >> $L
