#!/bin/zsh
# 05/11 : après la v21 -> v12 (reprises tranchées) -> v26 (contrôles d'abord ; ne fabrique que si tout est tranché).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
L=webserve/travail/file_fabrication_1102.log
until grep -q "V21 FAB FINIE" $L 2>/dev/null; do sleep 30; done
V=webserve/videos/v12_organiser_mon_temps
zsh webserve/kit_ws/fabriquer_tab.sh v12_organiser_mon_temps v1 Webserve_V12_OrganiserMonTemps > $V/build/fabrication_v1.log 2>&1 < /dev/null
echo "v12_organiser_mon_temps (tablette, 3e passage) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
V=webserve/videos/v26_react_odoo
work/.venv/bin/python kit/fins_de_mots.py $V --appliquer < /dev/null > $V/build/prep_fins.log 2>&1
work/.venv/bin/python kit/bake_voice.py $V < /dev/null > /dev/null 2>&1
work/.venv/bin/python kit/reprises_fines.py $V/assets/voice.wav < /dev/null > $V/build/prep_reprises.log 2>&1
if work/.venv/bin/python kit/fins_de_mots.py $V < /dev/null > $V/build/prep_fins2.log 2>&1 && work/.venv/bin/python kit/doublons.py $V < /dev/null > $V/build/prep_doublons.log 2>&1 && python3 webserve/kit_ws/reprises_verifiees.py $V > $V/build/prep_rv.log 2>&1; then
  zsh webserve/kit_ws/fabriquer.sh v26_react_odoo v1 Webserve_V26_ReactOdoo > $V/build/fabrication_v1.log 2>&1 < /dev/null
  echo "v26_react_odoo : $(tail -1 $V/build/fabrication_v1.log)" >> $L
else
  echo "v26_react_odoo : À TRANCHER (voir build/prep_*.log)" >> $L
fi
echo "FILE FIN FINIE" >> $L
