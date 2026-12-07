#!/bin/zsh
# File autonome (02/11), suite : chaîne voix des vidéos 27 et 29, après la file voix 2.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+10800)); until grep -q "FILE VOIX 2 FINIE" webserve/travail/file_voix_1102b.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
for spec in "v27_investis_cerveau -21.5" "v29_vingtaine -21.5"; do
  set -- ${=spec}; V=webserve/videos/$1
  [ -f $V/ATTENTE ] && { echo "$1 en attente"; continue; }
  mkdir -p $V/build; zsh webserve/kit_ws/chaine_voix.sh $1 0.65 $2 > $V/build/chaine_voix.log 2>&1 < /dev/null
  echo "$1 : $(tail -1 $V/build/chaine_voix.log) ; erreurs : $(grep -c -e Traceback -e Error $V/build/chaine_voix.log)"
done
echo "FILE VOIX 3 FINIE"
