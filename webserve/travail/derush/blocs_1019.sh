#!/bin/zsh
# Dérush bloc par bloc (large-v3, chaque bloc transcrit seul) des rushes du 19/10 : scripts 6 à 11
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush KIT_VAD_DB=-24
D=webserve/travail/derush
for spec in "0044 36 154" "0047 210 305" "0049 0 134" "0051 60 175" "0046 0 256" "0050 20 508"; do
  set -- ${=spec}
  work/.venv/bin/python webserve/kit_ws/blocs_prise.py $1 $2 $3 > $D/blocs_$1.txt 2> $D/blocs_$1.err < /dev/null
  echo "$1 fini ($(grep -c . $D/blocs_$1.txt) lignes)"
done
echo "DERUSH TERMINÉ"
