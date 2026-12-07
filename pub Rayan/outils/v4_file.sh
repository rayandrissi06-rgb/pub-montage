#!/bin/zsh
# v4 (20/11) : fabrication complète (plans -> image -> garde-fou -> plan.py -> lint -> rendu -> export -> planche) des pubs dont la voix
# v4 est faite et contrôlée (v4_voix.sh). Journal : v4_file.log
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
for x in "$@"; do
  case $x in
    ad18) n=Signe_Ad18_Webinaire_Exposition_v4;; ad19) n=Signe_Ad19_Webinaire_LaSeuleFois_v4;; ad20) n=Signe_Ad20_Webinaire_PiegeArnaque_v4;;
    ad21) n=Signe_Ad21_Immo_Direct_v4;; ad22) n=Signe_Ad22_Immo_Educatif_v4;; ad23) n=Signe_Ad23_Immo_Agressif_v4;;
  esac
  echo "===== $x $(date +%T)"
  "pub Rayan/outils/fabriquer.sh" $x $n && echo "OK fabrication $x $(date +%T)" || echo "ÉCHEC $x $(date +%T)"
done
echo "FIN v4 $(date +%T)"
