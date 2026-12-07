#!/bin/zsh
# Images des v2 (étalonnage normal + noms floutés) : bake_video des quatre pubs, une à la fois, via poli.sh.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for a in ad16 ad17 ad15 ad15b; do
  "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/bake_video.py "pub Rayan/ads/$a" < /dev/null > "pub Rayan/ads/$a/build_video_v2.log" 2>&1 && echo "OK image $a $(date +%T)" || echo "ÉCHEC image $a $(date +%T)"
done
