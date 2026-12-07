#!/bin/zsh
# recherches Mixkit de TGC JF Toiture (toiture : fuite, pluie, mousse, couvreur, nettoyage), l'une après l'autre, jamais en même
# temps qu'une autre session (outils de tgc renovation/mixkit_poli.sh) ; un tag inconnu est sauté
cd "/Users/timeomarcopoulos/Documents/Buisness/Buisness en cours/Rayan/pub montage"
S="client Rayan/tgc renovation/outils/mixkit_poli.sh"; O="client Rayan/tgc jf toiture/analyse/mixkit"
zsh "$S" "$O/toit" roof roofs tiles roofing roofer chimney
zsh "$S" "$O/pluie" rain storm water-drops leak puddle
zsh "$S" "$O/nettoyage" cleaning pressure-washer moss gutter
zsh "$S" "$O/famille" family parents kids happy-family
zsh "$S" "$O/telephone" phone call smartphone-call
echo TOUT_FINI
