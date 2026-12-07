#!/bin/zsh
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
P=work/.venv/bin/python
"pub Rayan/outils/suite.sh" ad15b
for a in ad16 ad17 ad15b; do
  $P "pub Rayan/ads/$a/plans.py" "pub Rayan/ads/$a" || { echo "ÉCHEC plans $a"; continue; }
  "pub Rayan/outils/poli.sh" $P kit/bake_video.py "pub Rayan/ads/$a" < /dev/null > "pub Rayan/ads/$a/build_video.log" 2>&1 && echo "OK image $a $(date +%T)" || echo "ÉCHEC image $a"
done
echo "FIN images $(date +%T)"
