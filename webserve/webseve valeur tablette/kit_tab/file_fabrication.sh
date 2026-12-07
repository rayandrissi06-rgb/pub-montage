#!/bin/zsh
# File de fabrication : attend la fin des préparations de voix (chaine_voix.sh), puis fabrique une à une les vidéos qui ont un fichier
# videos/<vidéo>/A_FABRIQUER (« version préfixe [ancienne] ») — y compris celles ajoutées pendant que la file tourne.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while pgrep -f "chaine_voix.sh" >/dev/null; do sleep 30; done
while true; do
  F=$(ls "webseve valeur tablette"/videos/*/A_FABRIQUER 2>/dev/null | head -1); [ -z "$F" ] && break
  D=${F:h:t}; ARGS=$(cat "$F"); rm -f "$F"
  zsh "webseve valeur tablette/kit_tab/attendre.sh"; zsh "webseve valeur tablette/kit_tab/fabriquer.sh" $D ${=ARGS}
done
echo "== file de fabrication vide"
