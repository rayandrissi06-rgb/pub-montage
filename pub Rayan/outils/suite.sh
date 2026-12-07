#!/bin/zsh
# Après contrôles tranchés : fins de mots corrigées (--appliquer), doublements relancés. usage : suite.sh ad15 …  (log : <pub>/suite.log)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
for a in "$@"; do
  A="pub Rayan/ads/$a"; L="$A/suite.log"; : > "$L"
  echo "===== fins_de_mots --appliquer $(date +%T)" >> "$L"
  "pub Rayan/outils/poli.sh" $P kit/fins_de_mots.py "$A" --appliquer < /dev/null >> "$L" 2>&1; echo "(code $?)" >> "$L"
  echo "===== doublons $(date +%T)" >> "$L"
  "pub Rayan/outils/poli.sh" $P kit/doublons.py "$A" < /dev/null >> "$L" 2>&1; echo "(code $?)" >> "$L"
  echo "OK suite $a $(date +%T)"
done
