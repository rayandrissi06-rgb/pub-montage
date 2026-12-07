#!/bin/zsh
# Pubs webinaire (18/11) et immobilier (SEUIL=-22) : prises -> voix + mots (Whisper large) -> resserrage des blancs (seuil -25, mi-chemin fond/voix des rushes
# 0033-0035) -> voix rebâtie -> contrôles communs (texte complet, doublements, reprises cachées, fins de mots, fins avalées).
# S'arrête à la première erreur. usage : webi_voix.sh ad18 …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
for a in "$@"; do
  A="pub Rayan/ads/$a"
  $P "$A/prises.py" || { echo "ÉCHEC prises $a"; exit 1; }
  "pub Rayan/outils/chaine_voix.sh" "$a" > "$A/chaine_voix.log" 2>&1 || { echo "ÉCHEC voix/mots $a"; exit 1; }
  KIT_VAD_DB=${SEUIL:--25} $P kit/tighten.py "$A" > "$A/tighten.log" 2>&1 || { echo "ÉCHEC tighten $a"; exit 1; }
  "pub Rayan/outils/poli.sh" $P kit/bake_voice.py "$A" < /dev/null > "$A/bake_voice.log" 2>&1 || { echo "ÉCHEC voix 2 $a"; exit 1; }
  "pub Rayan/outils/controles.sh" "$a" > /dev/null
  echo "===== kit/fins_avalees.py $(date +%T)" >> "$A/controles.log"
  "pub Rayan/outils/poli.sh" $P kit/fins_avalees.py "$A" < /dev/null >> "$A/controles.log" 2>&1; echo "(code $?)" >> "$A/controles.log"
  echo "OK voix + contrôles $a $(date +%T)"
done
