#!/bin/zsh
# Dérush fin du rush 0018 (script 12, format tablette) après le calage des tablettes. Une étape Whisper à la fois.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+28800)); until grep -q "CALAGE FINI" webserve/travail/sync/calage_1102.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 20; done
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush GAP=0.12
KIT_VAD_DB=-31.5 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0018 0 411 > webserve/travail/derush/bouts_0018.txt 2> webserve/travail/derush/bouts_0018.err < /dev/null
echo "BOUTS 0018 FINIS" >> webserve/travail/derush/bouts_1102.log
