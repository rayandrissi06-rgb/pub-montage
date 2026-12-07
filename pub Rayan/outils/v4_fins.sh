#!/bin/zsh
# v4 (20/11) : après v4_voix.sh, fins de mots rendues (--appliquer : rallonge jusqu'au silence débruité + 50 ms), voix rebâtie, puis
# vérification (fins_de_mots + garde-fou). Journal : v4_fins.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
for a in "$@"; do
  A="pub Rayan/ads/$a"; L="$A/v4_fins.log"; : > "$L"; echo "===== $a $(date +%T)"
  "$POLI" $P kit/fins_de_mots.py "$A" --appliquer < /dev/null >> "$L" 2>&1; echo "(code appliquer $?)" >> "$L"
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null >> "$L" 2>&1 || { echo "ÉCHEC voix $a"; continue; }
  echo "===== vérification $(date +%T)" >> "$L"
  "$POLI" $P kit/fins_de_mots.py "$A" < /dev/null >> "$L" 2>&1; c=$?
  "$POLI" $P kit/garde_coupes.py "$A" < /dev/null >> "$L" 2>&1; g=$?
  echo "OK $a fins_de_mots=$c garde=$g $(date +%T)" | tee -a "$L"
done
echo "FIN $(date +%T)"
