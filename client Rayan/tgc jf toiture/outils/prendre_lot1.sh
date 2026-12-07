#!/bin/zsh
# lot 1 de plans Mixkit pour JF (06/11) : village du Sud (accroche p02), toits sous la pluie (p04)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
J="client Rayan/tgc jf toiture"
zsh "$J/outils/mixkit_prendre.sh" "client Rayan/tgc renovation/analyse/mixkit/provence.txt" 4201
zsh "$J/outils/mixkit_prendre.sh" "$J/analyse/mixkit/toit.txt" 2738 2209 2716
echo LOT1_FINI
