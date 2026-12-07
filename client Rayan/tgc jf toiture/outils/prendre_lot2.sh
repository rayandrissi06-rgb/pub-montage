#!/bin/zsh
# lot 2 de plans Mixkit pour JF (06/11) : la vitre sous la pluie (p04 « elle retient l'humidité »)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
J="client Rayan/tgc jf toiture"
while pgrep -f "outils/prendre_lot1" >/dev/null; do sleep 5; done
zsh "$J/outils/mixkit_prendre.sh" "$J/analyse/mixkit/pluie.txt" 2846
echo LOT2_FINI
