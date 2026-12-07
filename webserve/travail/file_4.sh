#!/bin/zsh
# File 4 : après la file 3 -> raccords montés v09/v10 -> chaînes voix v09, v10, v08 (seuils de resserrage par rush ; v08 : aucun)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
end=$((SECONDS+7200)); until grep -q "FILE 3 FINIE" webserve/travail/file_3.log 2>/dev/null || [ $SECONDS -gt $end ]; do sleep 10; done
(cd webserve && R="../webseve valeur tablette/kit_tab/raccord.py"; P=../work/.venv/bin/python
 echo "# v09 de l'eau | c'est tout ce qu'il me faut"; $P "$R" 0049 43.0 45.79 54.0 51.65
 echo "# v10 c'est normal | parce qu'après tout"; $P "$R" 0050 307.35 309.32 313.2 311.15 311.05 311.25
 echo "# v10 un peu de sous | parfois même pas"; $P "$R" 0050 91.5 94.85 109.30 107.55
 echo "# v10 au bord de mer | sans que rien"; $P "$R" 0050 334.0 337.80 348.20 346.20
 echo "# v10 demi-heure | en message privé"; $P "$R" 0050 491.0 495.10 504.25 503.20) </dev/null 2>&1 | grep -v "Fetching\|it/s"
for spec in "v09_argent_heureux 0.65 -13" "v10_esclave_liberte 0.65 -15" "v08_croyances_argent 0.65 -60"; do
  set -- ${=spec}; echo "### $1 voix $(date +%T)"
  zsh webserve/kit_ws/chaine_voix.sh $1 $2 $3 > webserve/videos/$1/build/chaine_voix.log 2>&1
  grep -v "Fetching\|it/s\|^[0-9]*:" webserve/videos/$1/build/chaine_voix.log | sed -n '/resserrage/,$p'
done
echo "### FILE 4 FINIE $(date +%T)"
