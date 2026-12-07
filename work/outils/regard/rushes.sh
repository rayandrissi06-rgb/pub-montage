#!/bin/zsh
# Regard (MediaPipe) sur les rushes entiers du webinaire et de l'immobilier, 10 i/s -> work/outils/regard/rush_NNNN.json
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for n in 0033 0034 0035 0027 0028 0029; do
  f=$(ls "pub Rayan/Rush/"*/*_${n}_D.MP4 | head -1)
  echo "===== $n $(date +%T)"
  nice -n 10 work/outils/regard/venv/bin/python work/outils/regard/regard_mp.py "$f" --fps 10 --json work/outils/regard/rush_$n.json 2>&1 | grep -E "mesurées|Error|Traceback"
done
echo "FIN $(date +%T)"
