#!/bin/zsh
# File unique de fin des v2 (07/11) : une étape lourde à la fois, toutes via poli.sh (priorité à l'autre session, 3 Go exigés).
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"; F="pub Rayan/outils/fabriquer.sh"
A15="pub Rayan/ads/ad15"; A16="pub Rayan/ads/ad16"; A17="pub Rayan/ads/ad17"
echo "== rendu 15 $(date +%T)"; "$F" ad15 Signe_Ad15_RouvreSesPortes_v2 --sans-image
echo "== contrôles 17 $(date +%T)"
"$POLI" $P kit/fins_de_mots.py "$A17" < /dev/null 2>&1 | grep -v "^machine" | tail -6
"$POLI" $P "pub Rayan/outils/ecoute.py" "voix:$A17" 24.9 26.6 "voix:$A17" 25.72 26.6 < /dev/null 2>&1 | grep -v "^machine\|Fetching"
echo "== voix + plans 16 $(date +%T)"
"$POLI" $P kit/bake_voice.py "$A16" < /dev/null > "$A16/bake_voice_0711.log" 2>&1 || echo "ÉCHEC voix 16"
"$POLI" $P kit/bake_video.py "$A16" --only 10,11,12,13,14,15,16,17,18,19 < /dev/null > "$A16/build_video_v2b.log" 2>&1 && echo "image 16 OK" || echo "ÉCHEC image 16"
"$POLI" $P kit/fins_de_mots.py "$A16" < /dev/null 2>&1 | grep -v "^machine" | tail -6
"$POLI" $P "pub Rayan/outils/ecoute.py" 0011 33.55 35.98 0011 34.60 35.98 0011 35.05 35.98 < /dev/null 2>&1 | grep -v "^machine\|Fetching"
echo "== rendu 17 $(date +%T)"; "$F" ad17 Signe_Ad17_BonjourJeSuisRayan_v2 --sans-image
echo "== rendu 16 $(date +%T)"; "$F" ad16 Signe_Ad16_TemoignageBenjamin_v2 --sans-image
echo "FIN file v2 $(date +%T)"
