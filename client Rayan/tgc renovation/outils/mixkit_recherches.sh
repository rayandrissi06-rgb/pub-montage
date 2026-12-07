#!/bin/zsh
# toutes les recherches Mixkit de TGC, l'une après l'autre (thèmes = tags Mixkit ; un tag inconnu est sauté)
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
S="client Rayan/tgc renovation/outils/mixkit_poli.sh"; O="client Rayan/tgc renovation/analyse/mixkit"
zsh "$S" "$O/maison" house home real-estate roof
zsh "$S" "$O/demenager" moving family couple
zsh "$S" "$O/chantier" construction worker tools
zsh "$S" "$O/provence" aerial village drone
zsh "$S" "$O/attente" calendar phone stress
zsh "$S" "$O/papiers" documents architect money
echo TOUT_FINI
