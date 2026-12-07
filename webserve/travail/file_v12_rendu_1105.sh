#!/bin/zsh
# 05/11 : v12 — rendu seul (le 1er a planté : « Target closed », machine chargée) puis export ; tout le reste est prêt.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
L=webserve/travail/file_fabrication_1102.log
until grep -q "TOUT FINI" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v12_organiser_mon_temps; K="webserve/webseve valeur tablette/kit_tab"
zsh "client jordan webserve/outils/attendre_machine.sh"
R=renders/v12_v1.mp4; rm -f "$V/$R"
(cd "$V" && cp assets/mix_A_FeelingBlue.wav assets/mix.wav && HYPERFRAMES_TELEMETRY_DISABLED=1 npx --yes hyperframes@0.6.81 render . -q high -f 30 -w 2 -o "$R" </dev/null > renders/render.log 2>&1)
if [ -f "$V/$R" ]; then
  work/.venv/bin/python "$K/export_tab.py" "$V" "$R" "Webserve_V12_OrganiserMonTemps_v1" </dev/null > $V/build/export_v1.log 2>&1
  echo "v12_organiser_mon_temps (rendu seul) : $(tail -1 $V/build/export_v1.log)" >> $L
else
  echo "v12_organiser_mon_temps : RENDU ÉCHOUÉ encore ($(tail -2 $V/renders/render.log | head -1))" >> $L
fi
echo "V12 RENDU FINI" >> $L
