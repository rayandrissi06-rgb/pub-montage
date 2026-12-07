#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python; POLI="pub Rayan/outils/poli.sh"
last() { $P -c "import json; print(len(json.load(open('pub Rayan/ads/$1/edl.json'))['shots']) - 1)"; }
# pub 15 (image déjà faite) : fin tenue figée, voix, plans, dernier plan
$P "pub Rayan/outils/fin_tenue.py" "pub Rayan/ads/ad15" 0.7 --gel
"$POLI" $P kit/bake_voice.py "pub Rayan/ads/ad15" < /dev/null > /dev/null 2>&1 && echo "OK voix ad15"
$P "pub Rayan/ads/ad15/plans.py" "pub Rayan/ads/ad15" && "$POLI" $P kit/bake_video.py "pub Rayan/ads/ad15" --only $(last ad15) < /dev/null 2>&1 | tail -1
# pubs 17 et 15 B : voix (leur image se fait dans file_images.sh avec la fin déjà rallongée)
for a in ad17 ad15b; do "$POLI" $P kit/bake_voice.py "pub Rayan/ads/$a" < /dev/null > /dev/null 2>&1 && echo "OK voix $a"; done
# pub 16 : attendre que son image soit faite, puis fin tenue figée, voix, plans, dernier plan
until grep -q "image ad16" "pub Rayan/outils/file_images.log"; do sleep 10; done
$P "pub Rayan/outils/fin_tenue.py" "pub Rayan/ads/ad16" 0.7 --gel
"$POLI" $P kit/bake_voice.py "pub Rayan/ads/ad16" < /dev/null > /dev/null 2>&1 && echo "OK voix ad16"
$P "pub Rayan/ads/ad16/plans.py" "pub Rayan/ads/ad16" && "$POLI" $P kit/bake_video.py "pub Rayan/ads/ad16" --only $(last ad16) < /dev/null 2>&1 | tail -1
echo "FIN file_fin $(date +%T)"
