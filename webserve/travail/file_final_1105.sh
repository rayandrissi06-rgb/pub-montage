#!/bin/zsh
# 05/11 : après la file de fin (v12, v26) -> réactions 21 et 16 : voix, reprises_fines + verdicts, fins, doublons D'ABORD ; fabrication seulement si tout est tranché.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_RUSH=webserve/rush KIT_WORK=webserve/travail
L=webserve/travail/file_fabrication_1102.log
until grep -q "FILE FIN FINIE" $L 2>/dev/null; do sleep 30; done
for spec in "v21_react_entourage Webserve_V21_ReactEntourage" "v16_react_gratitude Webserve_V16_ReactGratitude"; do set -- ${=spec}; V=webserve/videos/$1
  work/.venv/bin/python kit/bake_voice.py $V < /dev/null > /dev/null 2>&1
  work/.venv/bin/python kit/reprises_fines.py $V/assets/voice.wav < /dev/null > $V/build/prep_reprises.log 2>&1
  if work/.venv/bin/python kit/fins_de_mots.py $V < /dev/null > $V/build/prep_fins.log 2>&1 && work/.venv/bin/python kit/doublons.py $V < /dev/null > $V/build/prep_doublons.log 2>&1 && python3 webserve/kit_ws/reprises_verifiees.py $V > $V/build/prep_rv.log 2>&1; then
    zsh webserve/kit_ws/fabriquer.sh $1 v1 $2 > $V/build/fabrication_v1.log 2>&1 < /dev/null
    ls webserve/exports/$1/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/band_[0-9]*.mp4
    echo "$1 (final) : $(tail -1 $V/build/fabrication_v1.log)" >> $L
  else
    echo "$1 : À TRANCHER (voir build/prep_*.log)" >> $L
  fi
done
echo "TOUT FINI" >> $L
