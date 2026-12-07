#!/bin/zsh
# File 3 : après les écoutes de la v07 -> voix v06 et v11 refaites avec le bon seuil de resserrage (hall : -16 / -17)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+5400)); until grep -q "ECOUTES V07 FINIES" webserve/travail/derush/ecoutes_v07.txt 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
for spec in "v06_react_fais_toi_plaisir 0.65 -16" "v11_react_keo_classe_sociale 0.65 -17"; do
  set -- ${=spec}; echo "### $1 voix $(date +%T)"
  zsh webserve/kit_ws/chaine_voix.sh $1 $2 $3 > webserve/videos/$1/build/chaine_voix.log 2>&1
  grep -v "Fetching\|it/s\|^[0-9]*:" webserve/videos/$1/build/chaine_voix.log | sed -n '/resserrage/,$p'
done
echo "### FILE 3 FINIE $(date +%T)"
