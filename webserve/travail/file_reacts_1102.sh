#!/bin/zsh
# Vidéos à réaction 16 / 21 / 26 (reels reçus le 04/11) : dérush bout par bout des réactions (Whisper large, une étape à la fois),
# après la v15 v2. Seuils = mi-chemin fond / voix : 0023-0024 (fond -50/-60) -34 ; 0066 / 0071 (clim) -22.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
L=webserve/travail/file_fabrication_1102.log
end=$((SECONDS+120000)); until grep -q "V15B FINI" $L 2>/dev/null; do (( SECONDS > end )) && { echo "reacts : ABANDON" >> $L; exit 1; }; sleep 30; done
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush GAP=0.12
D=webserve/travail/derush
KIT_VAD_DB=-34 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0023 0 127 > $D/bouts_0023.txt 2> $D/bouts_0023.err < /dev/null
KIT_VAD_DB=-34 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0024 0 13 > $D/bouts_0024.txt 2> $D/bouts_0024.err < /dev/null
KIT_VAD_DB=-22 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0066 0 157 > $D/bouts_0066.txt 2> $D/bouts_0066.err < /dev/null
KIT_VAD_DB=-22 work/.venv/bin/python webserve/kit_ws/blocs_prise.py 0071 0 108 > $D/bouts_0071.txt 2> $D/bouts_0071.err < /dev/null
echo "BOUTS REACTS FINIS" >> $L
