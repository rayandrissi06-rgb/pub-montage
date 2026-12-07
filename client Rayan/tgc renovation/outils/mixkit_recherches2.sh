#!/bin/zsh
# 2e passe (05/11) : ce qui manquait après la 1re (« moving » = mouvement, pas déménagement) : cartons, maison pleine d'enfants, pluie / hiver
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
S="client Rayan/tgc renovation/outils/mixkit_poli.sh"; O="client Rayan/tgc renovation/analyse/mixkit"
zsh "$S" "$O/cartons" boxes packing
zsh "$S" "$O/enfants" kids children
zsh "$S" "$O/hiver" rain winter
echo TOUT_FINI
