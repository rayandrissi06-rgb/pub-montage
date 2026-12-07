#!/bin/zsh
# 09/11 23h45 : même réglage Winning (duck 12, aigus -6 > 900 Hz) pour les 3 réactions qui l'ont -> bandes-son
# (react : musique muette avant le temps fort, seul le corps change)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
for spec in "v16_react_gratitude v16_v3 Webserve_V16_ReactGratitude v4 v3" "v21_react_entourage v21_v2 Webserve_V21_ReactEntourage v3 v2" "v26_react_odoo v26_v2 Webserve_V26_ReactOdoo v3 v2"; do
  set -- ${=spec}; V=webserve/videos/$1; X=webserve/exports/$1
  echo "######## $1 $(date +%H:%M)"
  rm -f $V/assets/mix_[A-D]_*.wav
  work/.venv/bin/python $V/plan.py </dev/null 2>&1 | grep -c "bande-son"
  work/.venv/bin/python webserve/kit_ws/export_ws.py $V renders/$2.mp4 ${3}_$4 </dev/null 2>&1 | grep -E "LUFS|refus|ÉCHEC|Error" | cut -c1-150
  if ls $X/*_${4}_*.mp4 >/dev/null 2>&1; then rm -f $X/*_${5}_*.mp4; fi
  ls $X | tr '\n' ' '; echo
done
work/.venv/bin/python kit/masquage_mix.py webserve/videos/v16_react_gratitude webserve/videos/v21_react_entourage webserve/videos/v26_react_odoo 2>&1 | grep -v -E "Warning|Fetching" | grep -E "^==|Winning|->"
echo FINI $(date +%H:%M)
