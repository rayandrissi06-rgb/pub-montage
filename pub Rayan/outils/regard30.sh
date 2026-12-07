#!/bin/zsh
# Regard image par image (30 i/s) sur la bande caméra de chaque pub -> <pub>/regard30.json (20/11 : coupes au regard)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for a in "$@"; do
  A="pub Rayan/ads/$a"; echo "== $a $(date +%T)"
  nice -n 15 work/outils/regard/venv/bin/python work/outils/regard/regard_mp.py "$A/assets/cam.mp4" --fps 30 --json "$A/regard30.json" > /dev/null 2>&1 || echo "ÉCHEC $a"
done; echo "FIN $(date +%T)"
