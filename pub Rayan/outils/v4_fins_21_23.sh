#!/bin/zsh
# v4b (20/11) : fins des 21 et 23 retouchées (regard vérifié image par image) -> voix, fabrication, contrôle du regard. Attend la 20.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
until grep -q "images nettes\|ÉCHEC" "pub Rayan/outils/v4_ad20b.log" 2>/dev/null; do sleep 10; done
for a in ad21 ad23; do
  A="pub Rayan/ads/$a"
  "$POLI" $P kit/bake_voice.py "$A" < /dev/null > "$A/bake_voice.log" 2>&1 || { echo "ÉCHEC voix $a"; continue; }
  $P "pub Rayan/outils/fin_mot.py" "$A"
  "pub Rayan/outils/v4_file.sh" $a
done
for x in "ad21 Signe_Ad21_Immo_Direct_v4_A_movingup" "ad23 Signe_Ad23_Immo_Agressif_v4_A_exile"; do
  set -- ${=x}; "$POLI" $P "pub Rayan/outils/verif_regard_export.py" "pub Rayan/ads/$1" "pub Rayan/exports/$1/$2.mp4" --refaire < /dev/null 2>&1 | grep -v "machine libre"
done
echo "FIN TOUT $(date +%T)"
