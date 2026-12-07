#!/bin/zsh
# recherches Mixkit de Voltancre (bornes de recharge, électricité, Haute-Savoie, gestionnaires d'immeubles), l'une après l'autre,
# par l'enveloppe polie de TGC (jamais deux recherches Mixkit en même temps) ; un tag inconnu est sauté
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
S="client Rayan/tgc renovation/outils/mixkit_poli.sh"; O="client Rayan/Voltancre/analyse/mixkit"
zsh "$S" "$O/recharge" electric-car electric-vehicle charging charger ev-charger tesla
zsh "$S" "$O/electricite" electricity electrician electrical cable cables plug wires sparks circuit power
zsh "$S" "$O/voiture" car garage parking driving parking-lot
zsh "$S" "$O/region" mountains alps lake snow village geneva
zsh "$S" "$O/immeubles" apartment-building building office business meeting residential
zsh "$S" "$O/soucis" worried stress bills invoice calculator phone-call
echo TOUT_FINI
