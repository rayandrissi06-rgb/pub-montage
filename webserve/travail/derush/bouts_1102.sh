#!/bin/zsh
# Dérush FIN des rushes du 02/11 (appartement, de nuit) : seuil = fond + 0,45 × (voix − fond) mesuré par rush, creux >= 0,12 s = nouveau
# bout, chaque bout transcrit SEUL (large-v3) -> une reprise apparaît comme deux bouts qui commencent pareil.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
export KIT_WORK=webserve/travail KIT_RUSH=webserve/rush GAP=0.12
D=webserve/travail/derush
for spec in "0019 0 164 -34" "0020 0 89 -36.5" "0022 0 388 -34" "0063 0 249 -22" "0064 0 107 -20" "0067 0 217 -23" "0068 0 136 -22" \
            "0069 0 62 -24" "0070 0 140 -23.5" "0072 0 75 -21.5" "0073 0 123 -21" "0075 0 228 -21.5" "0060 0 119 -22" "0018 0 411 -31.5" \
            "0023 0 127 -31" "0024 0 15 -31" "0066 0 158 -21.5" "0071 0 108 -18"; do
  set -- ${=spec}
  [ -s $D/bouts_$1.txt ] && grep -q "^== " $D/bouts_$1.txt && continue
  KIT_VAD_DB=$4 work/.venv/bin/python webserve/kit_ws/blocs_prise.py $1 $2 $3 > $D/bouts_$1.txt 2> $D/bouts_$1.err < /dev/null
  echo "$1 fini ($(grep -c . $D/bouts_$1.txt) bouts)"
done
echo "BOUTS TERMINÉ"
