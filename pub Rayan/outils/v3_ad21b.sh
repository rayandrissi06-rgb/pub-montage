#!/bin/zsh
# Pub 21 : blanc de 0,36 s avant « Cliquez » ramené à ~0,25 s, puis fabrication complète. Attend la pub 22 (v3_ad22b).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 48907 2>/dev/null; do sleep 15; done
A="pub Rayan/ads/ad21"; P=work/.venv/bin/python
echo "===== ad21 blanc $(date +%T)"
$P "pub Rayan/outils/blancs_raccords.py" "$A" --appliquer || { echo "ÉCHEC retouche"; exit 1; }
"pub Rayan/outils/poli.sh" $P kit/bake_voice.py "$A" < /dev/null > "$A/bake_voice.log" 2>&1 || { echo "ÉCHEC voix"; exit 1; }
"pub Rayan/outils/poli.sh" $P kit/fins_de_mots.py "$A" < /dev/null 2>&1 | grep -v -E "Fetching|machine libre"
$P "pub Rayan/outils/blancs_raccords.py" "$A" | grep -E "S9|->"
"pub Rayan/outils/fabriquer.sh" ad21 Signe_Ad21_Immo_Direct_v3 && echo "OK fabrication ad21 $(date +%T)" || echo "ÉCHEC ad21 $(date +%T)"
