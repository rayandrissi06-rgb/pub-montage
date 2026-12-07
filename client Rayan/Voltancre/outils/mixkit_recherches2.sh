#!/bin/zsh
# 2e passe (06/11 20:45) : recherche libre Mixkit (discover/<mots>) — les tags « electric-car », « charging »… n'existent pas
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
S="client Rayan/tgc renovation/outils/mixkit_poli.sh"; O="client Rayan/Voltancre/analyse/mixkit"
zsh "$S" "$O/d_recharge" discover/electric-car discover/electric-vehicle discover/charging-station discover/car-charging discover/charging-car discover/ev
zsh "$S" "$O/d_electricien" discover/electrician discover/electrical-panel discover/fuse-box discover/circuit-breaker discover/electric-cable discover/wiring discover/socket discover/plug
zsh "$S" "$O/d_soucis" discover/power-outage discover/blackout discover/invoice discover/bill discover/sparks discover/short-circuit
zsh "$S" "$O/d_lieux" discover/alps discover/mont-blanc discover/geneva discover/lake-geneva discover/annecy discover/residential-building discover/parking-garage discover/underground-parking
echo TOUT_FINI
