#!/bin/zsh
# un rush du Drive de Reis (lien partagé) -> webserve/rush/<nom de l'edl> ; taille vérifiée
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage/webserve/rush"
id=$1; sz=$2; nom=$3
[ -f "$nom" ] && [ $(stat -f %z "$nom") -eq $sz ] && { echo "déjà là $nom"; exit 0; }
for essai in 1 2 3; do
  curl -sL --retry 3 -o "telechargement/$nom.part" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t"
  if [ $(stat -f %z "telechargement/$nom.part") -eq $sz ]; then mv "telechargement/$nom.part" "$nom"; echo "OK $(date +%H:%M) $nom"; exit 0; fi
  echo "taille fausse ($essai) $nom"
done
echo "ÉCHEC $nom"; exit 1
