#!/bin/zsh
# Après la file voix 3 : chaîne voix de la v22 refaite (raccord « encore plus puissant » + tolérance du resserrage 0,5 s)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+14400)); until grep -q "FILE VOIX 3 FINIE" webserve/travail/file_voix_1102c.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 15; done
V=webserve/videos/v22_entourage_cheat_code
zsh webserve/kit_ws/chaine_voix.sh v22_entourage_cheat_code 0.65 -23 > $V/build/chaine_voix.log 2>&1 < /dev/null
echo "v22 : $(tail -1 $V/build/chaine_voix.log) ; erreurs : $(grep -c -e Traceback -e Error -e ARRÊT $V/build/chaine_voix.log)"
echo "FILE V22 FINIE"
