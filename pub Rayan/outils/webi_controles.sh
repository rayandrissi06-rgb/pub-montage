#!/bin/zsh
# Pubs webinaire (18/11) : voix rebâtie après resserrage, puis contrôles communs (texte complet, doublements, reprises, fins de mots,
# fins avalées). usage : webi_controles.sh ad18 …   (journal : <pub>/controles.log)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
for a in "$@"; do
  A="pub Rayan/ads/$a"
  "pub Rayan/outils/poli.sh" $P kit/bake_voice.py "$A" < /dev/null > "$A/bake_voice.log" 2>&1 || { echo "ÉCHEC voix $a"; exit 1; }
  "pub Rayan/outils/controles.sh" "$a"
  echo "===== kit/fins_avalees.py $(date +%T)" >> "$A/controles.log"
  "pub Rayan/outils/poli.sh" $P kit/fins_avalees.py "$A" < /dev/null >> "$A/controles.log" 2>&1; echo "(code $?)" >> "$A/controles.log"
  echo "OK contrôles webi $a $(date +%T)"
done
