#!/bin/zsh
# v4 (20/11) : plus de flou ; coupes au vrai bout du mot (voix débruitée : l'écho de la pièce ne compte plus) et au regard, tenue finale
# sur les images où il regarde l'objectif -> voix rebâtie -> contrôle des fins de mots + garde-fou. Journal : v4_voix.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
for a in "$@"; do
  A="pub Rayan/ads/$a"; L="$A/v4_voix.log"; : > "$L"; echo "===== $a $(date +%T)"
  $P "pub Rayan/outils/coupes_regard.py" "$A" --appliquer >> "$L" 2>&1 || { echo "ÉCHEC coupes $a"; continue; }
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null >> "$L" 2>&1 || { echo "ÉCHEC voix $a"; continue; }
  echo "===== fins_de_mots $(date +%T)" >> "$L"
  "$POLI" $P kit/fins_de_mots.py "$A" < /dev/null >> "$L" 2>&1; c=$?; echo "(code fins_de_mots $c)" >> "$L"
  echo "===== garde_coupes $(date +%T)" >> "$L"
  "$POLI" $P kit/garde_coupes.py "$A" < /dev/null >> "$L" 2>&1; g=$?; echo "(code garde $g)" >> "$L"
  echo "OK $a fins_de_mots=$c garde=$g $(date +%T)"
done
echo "FIN $(date +%T)"
