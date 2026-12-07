#!/bin/zsh
# Dérush FIN des rushes du 19/10 : seuil adapté au fond de chaque rush (mi-chemin fond / voix), creux >= 0,12 s = nouveau bout,
# chaque bout transcrit SEUL (large-v3) -> une reprise apparaît comme deux bouts qui commencent pareil.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush GAP=0.12
D=webserve/travail/derush
for spec in "0044 40 152 -16" "0051 60 175 -17" "0049 22 134 -13" "0047 264 305 -13" "0046 0 256 -14.5" "0050 75 508 -14.7"; do
  set -- ${=spec}
  KIT_VAD_DB=$4 work/.venv/bin/python webserve/kit_ws/blocs_prise.py $1 $2 $3 > $D/bouts_$1.txt 2> $D/bouts_$1.err < /dev/null
  echo "$1 fini ($(grep -c . $D/bouts_$1.txt) bouts)"
done
echo "BOUTS TERMINÉ"
