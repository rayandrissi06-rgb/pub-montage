#!/bin/zsh
# Pubs webinaire (18/11) : finition de la voix d'une pub dont les contrôles sont tranchés : voix rebâtie -> fins de mots appliquées ->
# petits blancs ~0,15 s -> voix -> fins de mots revérifiées (garde-fou) -> fin tenue 0,7 s -> voix. usage : webi_finir_voix.sh ad18 …
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
for a in "$@"; do
  A="pub Rayan/ads/$a"; L="$A/finir_voix.log"; : > "$L"
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null >> "$L" 2>&1 || { echo "ÉCHEC voix $a"; exit 1; }
  echo "===== fins_de_mots --appliquer $(date +%T)" >> "$L"
  "$POLI" $P kit/fins_de_mots.py "$A" --appliquer < /dev/null >> "$L" 2>&1; echo "(code $?)" >> "$L"
  echo "===== serrer_blancs $(date +%T)" >> "$L"
  $P "pub Rayan/outils/serrer_blancs.py" "$A" --appliquer < /dev/null >> "$L" 2>&1; echo "(code $?)" >> "$L"
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null >> "$L" 2>&1 || { echo "ÉCHEC voix 2 $a"; exit 1; }
  echo "===== fins_de_mots (vérification) $(date +%T)" >> "$L"
  "$POLI" $P kit/fins_de_mots.py "$A" < /dev/null >> "$L" 2>&1; c=$?; echo "(code $c)" >> "$L"
  [ $c = 2 ] && { echo "BLOQUANT fins de mots $a (voir $L)"; exit 1; }
  $P "pub Rayan/outils/fin_tenue.py" "$A" 0.7 >> "$L" 2>&1
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null >> "$L" 2>&1 || { echo "ÉCHEC voix 3 $a"; exit 1; }
  echo "OK voix finie $a $(date +%T)"
done
