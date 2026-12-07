#!/bin/zsh
# Après la v15 v2 : fabrication des vidéos TABLETTE 17 et 22 (sous-titres corrigés après écoutes le 04/11), puis dérush des réactions
# 16 / 21 / 26 (Whisper large). Une étape lourde à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+120000)); until grep -q "V15B FINI" $L 2>/dev/null; do (( SECONDS > end )) && { echo "tablettes 17/22 : ABANDON" >> $L; exit 1; }; sleep 30; done
libre() { df -k /System/Volumes/Data | tail -1 | awk '{print int($4/1048576)}'; }
for spec in "v17_bien_rapide_pas_cher Webserve_V17_BienRapidePasCher" "v22_entourage_cheat_code Webserve_V22_EntourageCheatCode"; do
  set -- ${=spec}; V=webserve/videos/$1
  while (( $(libre) < 3 )); do sleep 60; done
  zsh webserve/kit_ws/fabriquer_tab.sh $1 v1 $2 > $V/build/fabrication_v1.log 2>&1 < /dev/null
  ls webserve/exports/$1/*_v1_*.mp4 >/dev/null 2>&1 && rm -f $V/build/cam/cam_[0-9]*.mp4
  echo "$1 (tablette) : $(tail -1 $V/build/fabrication_v1.log) ; $(libre) Go libres" >> $L
done
echo "TABLETTES 17 22 FINIES" >> $L
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush GAP=0.12
D=webserve/travail/derush
KIT_VAD_DB=-34 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0023 0 127 > $D/bouts_0023.txt 2> $D/bouts_0023.err < /dev/null
KIT_VAD_DB=-34 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0024 0 13 > $D/bouts_0024.txt 2> $D/bouts_0024.err < /dev/null
KIT_VAD_DB=-22 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0066 0 157 > $D/bouts_0066.txt 2> $D/bouts_0066.err < /dev/null
KIT_VAD_DB=-22 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0071 0 108 > $D/bouts_0071.txt 2> $D/bouts_0071.err < /dev/null
echo "BOUTS REACTS FINIS" >> $L
