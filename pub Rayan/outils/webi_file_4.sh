#!/bin/zsh
# File 4 du 18/11 : contrôle de masquage (la musique couvre-t-elle des mots ?) sur les 4 bandes-son des pubs 19, 20, 18, après les fabrications.
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
while kill -0 60380 2>/dev/null || kill -0 63187 2>/dev/null; do sleep 15; done
for a in ad19 ad20 ad18; do
  echo "===== masquage $a $(date +%T)"
  "pub Rayan/outils/poli.sh" work/.venv/bin/python kit/masquage_mix.py "pub Rayan/ads/$a" < /dev/null 2>&1 | grep -v -E "Fetching|machine libre"
done
echo "FIN file 4 $(date +%T)"
